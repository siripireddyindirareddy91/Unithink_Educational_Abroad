> Authentication update (14 December 2026): production now uses Unithink-owned email/password accounts and revocable sessions. Supabase remains database/storage infrastructure. See [AUTH_MIGRATION_REPORT.md](../AUTH_MIGRATION_REPORT.md) for the current architecture, environment names and tested deployment. The original provider implementation below is retained as historical rollback documentation.

# Unithink backend

Node.js 24 Vercel functions use a dedicated Supabase project (`unithink-education`, Mumbai) on the confirmed $0/month plan. No third-party runtime dependency is required. Existing captured frontend routes, approved photos, assessment banks and calculation engines are retained.

## Implemented

- Real provider-verified email/password authentication; Secure HttpOnly SameSite cookies; refresh, logout and revoked-session checks.
- Email confirmation exchange and signed, expiring recovery challenges. Public email registration/recovery still requires the owner to finish email/redirect settings in Supabase.
- Validated consented enquiries persisted to private Postgres records. Optional Resend notification delivery acknowledges storage separately from email delivery.
- Saved career assessments, Happy Path answers and Career Profile state. Revision checks reject stale overwrites; canonical Career Profile answers and recovery backups are isolated by verified account.
- Private signed uploads/downloads, a 10 MB bucket limit, allowed MIME/extension checks and uploaded-file magic/size verification. Download URLs expire after 60 seconds.
- Student dashboards backed by real records and honest empty states. Parent access requires an explicitly approved guardian link. Partner access requires a server-owned role; clients cannot grant roles.
- Server-owned Razorpay prices, order creation, HMAC verification, captured-status/amount/currency checks, idempotent paid transitions and a signed raw-body webhook. Career Clarity payment grants the assessment entitlement only after verified capture. Payment processing remains unavailable until owner credentials are added.

The `window.Clerk` compatibility adapter is only a transport bridge for retained compiled views. It obtains a real Supabase-verified session and genuine access token; it never creates fake users, sessions or successful sign-in. Original compiled assets are retained, while derived integration assets are under `dist/backend/legacy`.

## Server environment variables

Configured securely on Vercel: `SUPABASE_URL`, `SUPABASE_PUBLISHABLE_KEY`, `APP_URL`, `AUTH_FLOW_SECRET`. No private values are committed or printed.

Owner setup still needed:

- `RAZORPAY_KEY_ID`, `RAZORPAY_KEY_SECRET`, `RAZORPAY_WEBHOOK_SECRET`, and server-only `SUPABASE_SECRET_KEY` for payment persistence/entitlements. Start with test keys. Register `/api/payment-webhook` for `payment.captured` events. Do not put secret keys in frontend code or chat.
- `RESEND_API_KEY`, `MAIL_FROM`, `ENQUIRY_EMAIL` for enquiry notifications. Verify the sending domain with the mail provider first. Until configured, enquiries are saved, not falsely reported as emailed.
- In Supabase Auth URL Configuration, set Site URL to the deployed website and allow its login URL. Configure a production SMTP sender: Supabase's default development sender has recipient/rate limitations. For recovery, use a template link to `{{ .SiteURL }}/login?token_hash={{ .TokenHash }}&type=recovery`.
- After the owner supplies and verifies an administrator email, assign the exact authenticated user ID an `admin` role in `account_roles`. No email/domain is automatically trusted. Role/guardian changes require owner authorization; no privileged QA permissions were assigned without it.
- Approved parent links and referral partners are provisioned by the owner. Real advisor, session and application records must be entered; no sample records are promoted to actual records.

## Build and tests

`python build.py` runs the preserved-site suite, then the backend binding and unit checks. `node --test backend/server.test.cjs` runs security, validation and payment-provider contract tests without making payments. `backend/live-test.cjs` uses isolated synthetic accounts for real identity, database and storage tests; its credential file is ignored by Git and Vercel. The local `dev-server.cjs` and `/__qa` harness are not deployed. Test accounts are never production administrator accounts.

Schema history is applied with Supabase migrations; reviewed source SQL is retained as `schema.sql`, `access.sql`, `privileges.sql`, and `private-functions.sql`. RLS is enabled on every public table. Privileged code is confined to a non-exposed schema, with invoker wrappers and verified caller checks. The security advisor reports only the provider's optional leaked-password-protection setting, which needs owner review in Auth settings.
