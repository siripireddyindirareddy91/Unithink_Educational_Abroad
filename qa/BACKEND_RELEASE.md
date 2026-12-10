# Backend and design release — 10 December 2026

The homepage photo presentation and Career Clarity layout were refined using the supplied Stitch references and approved existing photographs. All 717 captured public routes retain their content and mapped Stitch layout family. The original private application source was not supplied; the backend below is a new implementation, not a recovered original service.

## Implemented

Real Supabase password authentication and verified sessions, private enquiry persistence, versioned assessment saving/resume, private document uploads and signed downloads, approved guardian access, partner referral submission/tracking, and server-owned Razorpay order/signature/capture verification code. All public database tables use row-level security. No administrator email was assumed; no real user information or demo records were introduced.

The temporary synthetic partner/guardian access was explicitly authorized, tested, and revoked. Denial tests passed again after revocation. QA harnesses and credentials are excluded from deployment. Secrets are ignored by Git.

## Validation

- Full build: PASS, 2,108 preservation/layout checks plus 15 backend unit tests, none skipped.
- Real provider/database/storage: 22 checks passed.
- Approved guardian/partner: 6 positive/authorization checks passed; permissions revoked afterward.
- Deployed route smoke check: 717/717 passed.
- Homepage and Career Clarity visual checks; no horizontal overflow at 1440px and Career Clarity at 390px.
- Live deployed backend results: see backend-deployed-results.json.
- No existing lint configuration was supplied; syntax checks were run. Payment-provider contract tests use mocks; no real charge was made.

## Owner setup and remaining work

Razorpay keys/webhook secret and server-only database secret are deferred. Checkout reports unavailable until configured; it never fabricates success. Administrator email and enquiry notification sender are deferred until the owner provides them. Public signup confirmation/recovery email delivery needs Supabase Site URL, redirect URLs, recovery template, and production SMTP configuration; confirmed-account login is verified.

Assessment answers can be saved. Assessment report email, guardian email delivery and PDF export are not complete. Referral link attribution beyond direct partner submissions needs further implementation. Staff must populate actual advisor/session/application records. Existing external broken/restricted links and remote-image dependencies remain recorded in readiness.json; full certification of all third-party integrations is not claimed.

## Deployment

Live: https://unithink-education-stitch.vercel.app
Vercel deployment: dpl_GdhZmedTUWgpZv4PFvaXPQmHDLSD

Run `python build.py`, then `vercel deploy --prod --yes --scope resume-projects3`. Configure secrets only in Vercel environment settings, redeploy, then run provider test-mode payment checks before accepting money. See ../backend/README.md for variables, Auth setup and schema source. The original unithink.in domain was not moved. Review-site noindex is retained until final launch approval and owner configuration.
