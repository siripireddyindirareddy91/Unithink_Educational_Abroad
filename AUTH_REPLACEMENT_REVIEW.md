# Unithink password authentication replacement

Status: APPROVED AND DEPLOYED on 14 December 2026. The review history below is retained; AUTH_MIGRATION_REPORT.md records the completed migration and live verification.

## Requested behaviour

Create an account using name, email and password. Return to the sign-in form, clear the password, and require an explicit password sign-in. No OTP, confirmation email or automatic session after registration.

## Replacement architecture

The website's identity provider becomes Unithink's own account/session implementation. Supabase Auth `/auth/v1` is not used by this mode. Existing Supabase Postgres and private file storage remain infrastructure; this is not a database migration to another vendor.

- `backend/password-auth.cjs`: same-origin API adapter, opaque session cookies, input validation, registration-to-sign-in responses and no fallback when the own gateway fails. Production requires an explicit provider configuration.
- `supabase/functions/unithink-accounts/index.ts`: server-side account and file gateway. Platform-injected service credentials never reach browsers or Vercel frontend assets. Registration/login verify passwords; all other operations verify the own active session. Storage requires an exact owned record or an approved guardian link.
- `backend/password-auth.sql` and the identical CLI-created versioned migration: private accounts, bcrypt password hashes (cost 12 for new accounts), SHA-256 session-token digests, seven-day sessions, revocation, registration quotas and account lockout after repeated password failures.
- Existing account IDs and password hashes stay inside the same database during migration. Passwords are not exported or reset. Banned/deleted accounts stay disabled. Roles are not inferred from email or editable metadata.
- New registrations write the new account store, not Supabase Auth users. Old provider records remain for controlled rollback; they are not deleted.
- Existing page routes, assessment/recommendation logic, prices and payment-provider verification remain unchanged.

## Exact proposed production database scope

Read-only inspection found three existing identities, 28 ownership policies, and 19 foreign-key references to provider account IDs.

The proposed migration:

1. Adds five private tables under `ut_auth`, with RLS enabled and no client table access.
2. Copies existing IDs and stored password hashes inside the database, retaining private profile/document/application ownership.
3. Replaces the identity lookup in 28 existing public-table ownership policies. Every owner, guardian, partner and status predicate remains in place.
4. Changes 19 account foreign keys to reference the new canonical account store, retaining the same UUID values and deletion behaviour.
5. Updates the existing identity-dependent functions and grants only the enumerated operations on 17 existing private application tables plus explicitly named account-scoped functions. The PostgREST `anon` transport role must present a cryptographically random active session; a role name alone never grants a user's data. The initial broad table/function grant loop has been removed.
6. Keeps rollback definitions in a non-public backup table. A short compatibility window preserves the current deployment during cutover. After live tests, disabling `allow_legacy` removes old provider JWTs as an authority for private records.

RLS remains enabled. Storage object policies are not relaxed: the new server gateway performs independent ownership and guardian checks before using its private storage credential. No account roles or guardian links are assigned automatically.

## Checks completed

- Nine API/cookie/provider contract tests and seven storage/account-gateway tests pass using explicit mocks. They do not prove production database behaviour.
- Existing backend tests pass alongside the new tests.
- Local browser fixture verifies registration changes back to sign-in, clears the password, retains an email value, and stays on login after a failed sign-in. Fixture is clearly labelled and excluded from Vercel; no real account is created.
- Full website build and final release validation are recorded below after completion.

## Historical approval block and risk

Automatic approval review rejected the first attempted production migration: its identity/RLS/foreign-key/grant changes were considered an insufficiently authorized security change that could expose private data or break access. The migration was not applied; a read-only check confirmed the new schema does not exist. It has not been retried through another method.

The revised, narrower migration remains unapplied. Approval is requested for the explicit account and access-rule migration above, then synthetic live registration/login, cross-account denial, role/guardian access, profile/assessment persistence, private upload/download/deletion and revocation tests, followed by Vercel production cutover and GitHub main publication only if these pass.

## Deployment sequence after approval

1. Record a checkpoint and current per-table counts without exporting personal data or credentials. Briefly pause legacy new-account registration to prevent identities being created between account-copy and cutover; existing sessions remain usable during compatibility.
2. Apply the reviewed migration and verify account IDs, counts, ownership predicates and grants.
3. Deploy `unithink-accounts` with `verify_jwt=true`: the platform JWT check remains enabled in addition to the body’s independent password/session authentication. Do not disable the in-function authentication checks.
4. Run synthetic live tests against the new mode before promoting the website. Verify no Supabase Auth calls occur. Never submit real applications or make payments.
5. Set the non-secret Vercel environment variable `UNITHINK_AUTH_PROVIDER=password`, deploy the tested code, and verify the full production flow. Existing database URL/publishable-key settings remain server-side. Configure SUPABASE_EDGE_API_KEY with the project’s machine API JWT for the platform gateway check; this is not a user sign-in token. No new external identity-provider account or paid plan is required.
6. Set `ut_auth.settings.allow_legacy=false` after verification, then confirm legacy JWTs and revoked sessions cannot read private records.
7. Publish the tested branch to GitHub main and record the exact deployment and migration results. Stop and retain the previous deployment if security/data checks fail.

Before new accounts are accepted, rollback can return to the existing deployment while keeping compatibility enabled. After new accounts exist, preserve the new identity store and all associated data: never restore old foreign keys or delete the new store. Fix forward or use a controlled compatibility rollback that does not remove newly created accounts.

## Remaining limitations

No live own-auth registration, database RLS, storage integration or cutover test has run because migration is blocked. Password-recovery email is not configured; the replacement explicitly shows support-based recovery instead of pretending an email was sent. Email ownership is intentionally unverified under the requested no-confirmation flow, so privileged roles must continue to use explicitly approved account IDs. Expired session/audit retention needs operational housekeeping as usage grows. This replacement is not declared production-ready before live security verification.

## Build/release result

python build.py passed, including preservation checks across all 717 original routes. The backend suite passes 105 tests, with zero failures or skipped tests. Node gateway tests parse and execute the TypeScript handler using mocks; actual hosted Edge/SQL integration remains unverified pending migration approval. The generated-output verifier passes, and the release suite passes 130 tests, as recorded in qa/password-auth-review.json. Production replacement deployed successfully; see AUTH_MIGRATION_REPORT.md.
