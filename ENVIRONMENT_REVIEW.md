# Environment and integration review

No original package/lockfile, server source, hosting manifest or environment template is present. No environment values were read, printed or changed. Missing/incorrect variable names cannot be determined from compiled public pages alone; no fictitious .env file was created.

| Dependency | Evidence | Deployment acceptance still needed |
| --- | --- | --- |
| Frontend/build | Local Python build and public rendered/module captures; original framework version unknown | Original manifest, lockfile, build command and host adapter |
| Clerk | Public client configuration preserved; console rejects localhost because production configuration permits unithink.in | Owner-approved staging domain/application, original server-side token verification, role/ownership tests |
| Database | API clients reference student/partner/document records; no schema or connection configuration supplied | Actual database engine/schema/models, existing connection and ownership policies |
| Lead/enquiry delivery | Original /api/lead and form/client contracts preserved | Real queue/CRM/email routing, response/error handling and confirmations |
| Career Profile | Original local engine, recovery and /api/career-profile/PDF references retained | Authenticated save/resume, bank compatibility, code entitlement, guardian consent/email and report delivery |
| Document storage | Original /api/my-documents and upload start/finish ticket flow retained | Private storage binding, original signing/expiry and record permissions |
| Referral partner | Original /api/partner, /api/my-referral, /api/partner-refer references retained | Partner ownership, paused accounts, consent, attribution and real lead reconciliation |
| Payments | Original Razorpay module and /api/create-order, /api/verify-payment retained | Owner's sandbox configuration, order/webhook verification and receipts |
| Media/fonts/libraries | Original remote resources retained; 32 bundled resources load locally | CDN/CSP/cache behavior, full approved-image verification in staging |
| Analytics/social | Existing scripts, IDs and links preserved; no messages sent | Original provider configuration and any existing consent/host conditions |

Only public client configuration is embedded in the original pages; it is not proof that the private integrations are connected in this workspace. Exact variable names must come from original source/provider setup. Public client identifiers may be exposed as designed, while private auth, database, storage-signing, email and payment secrets must remain server-side in the existing deployment's secret manager.

The local build was run with Python 3.12.6 and Node v24.22.3. No dependencies were installed. These are observed review-tool versions, not a claim about the original production runtime's requirements.

Four unauthenticated public API GET checks returned 401: /api/me, /api/partner, /api/my-documents and /api/my-referral. This verifies anonymous rejection only. Real role isolation, data ownership and complete original endpoint/environment inventory remain unverified.
