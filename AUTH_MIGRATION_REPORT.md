# Account Migration and Production Release

Completed: 14 December 2026.

Live website: https://unithink-education-stitch.vercel.app/login
Deployed application code: 13efc48. Deployment: https://unithink-education-stitch-a3q6z8fye-resume-projects3.vercel.app

## Delivered

- Website account creation and sign-in use Unithink-owned accounts and sessions, replacing Supabase Auth user sign-in.
- Name, email and password create an account. Registration creates no session and returns to sign-in with the password cleared. No OTP or confirmation email is required.
- Explicit password sign-in issues a Secure, HttpOnly, SameSite cookie. Logout revokes the underlying session. Invalid passwords, expired/revoked sessions and legacy provider tokens are rejected.
- Existing IDs and stored password hashes were copied inside the database; no credentials were exported or printed. Supabase remains database, private file storage and gateway hosting infrastructure.
- Gateway platform JWT verification is enabled, in addition to its own password/session checks. Its server credential is never exposed to browsers.

## Database changes and preservation

Applied migrations:

1. unithink_password_accounts — private account/session tables, retained account IDs, 28 ownership-policy identity updates and 19 retained-value account foreign-key migrations. Private operations remain session-gated under RLS.
2. retire_legacy_storage_auth — preserves folder/guardian predicates in five storage policies while requiring the new identity/session; disables the legacy-identity compatibility window.

All three pre-existing identities were preserved. Before/after fingerprints match for existing records across all 17 application tables. This comparison excludes the new synthetic test records; no pre-existing profile, assessment, document metadata, role, guardian link, application or payment record changed. RLS remains enabled on all public/private application tables.

Temporary synthetic partner and guardian grants were tested and removed. Two newly created test accounts were disabled, their sessions revoked, and the uploaded test file deleted. Their clearly labelled, disabled QA account/profile records are retained for audit. No real applications or payments were submitted.

## Verification

- Full python build.py: passed, including preservation checks across 717 original routes.
- Backend suite: 105 passed; release suite: 130 passed; no failed or skipped tests.
- Live: existing migrated password sign-in, real synthetic registration without OTP or automatic login, wrong-password rejection, separate sign-in, profile persistence, direct database cross-account denial, anonymous denial and logout revocation passed.
- Live: private signed upload, content-signature validation, download, cross-account denial and deletion passed, including after legacy access was disabled.
- Positive partner and approved guardian access passed; normal students cannot grant themselves partner access. Temporary permissions were removed.
- Production: six private endpoints returned 200 for the correct account; legacy provider JWT reads returned no private records, and old provider session cookies were rejected with 401.
- Browser production: create account returned to sign-in, password was cleared, sign-in opened the correctly named dashboard, and sign-out returned to login. No OTP or email confirmation step occurred.
- The remaining provider advisor warning concerns leaked-password protection in the retired Supabase Auth service; no new RLS warnings were reported. The new password service does not currently provide a breached-password lookup.

Evidence: qa/password-auth-live-results.json, qa/password-auth-production-results.json and qa/password-auth-review.json.

## Server configuration

Vercel: UNITHINK_AUTH_PROVIDER=password, SUPABASE_URL, SUPABASE_PUBLISHABLE_KEY, SUPABASE_EDGE_API_KEY. Values are not documented or committed. The Edge Function uses its platform-provided private service credential for strictly scoped account/storage operations. No paid identity provider was added.

Legacy provider records remain for audit/rollback, but legacy credentials/tokens no longer authorize website private records or private storage by themselves. Rollback must preserve newly created accounts and records; never delete the new identity store or restore old foreign keys after new accounts exist.

## Remaining limits

Password recovery email is not configured; the UI accurately directs users to support. Privileged roles and guardian links still require explicit owner administration. Account registration uses the requested unverified-email/password model; no email address is trusted for administrative authority. Periodic expiry/audit retention housekeeping remains operational follow-up.

Automated permission review delayed the cutover beyond the requested 15-minute target. The initial unsafe-to-approve gateway configuration was replaced with platform JWT verification enabled; the completed live deployment uses that stricter configuration.
