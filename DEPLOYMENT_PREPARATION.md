# Deployment preparation — hold for source/staging acceptance

**Original application replacement: NOT READY.** A separate Vercel UI review deployment was explicitly authorized and published on 10 December 2026. See [VERCEL_DEPLOYMENT.md](VERCEL_DEPLOYMENT.md). The live `unithink.in` domain was not moved. This folder is a captured-site UI review, not the original server application. A successful review build does not supply authentication, database, uploads, email, payment verification or every original route.

## 1. Establish the release baseline

Obtain the original repository/export, dependency manifest/lockfile, hosting configuration and environment-variable template through the owner's normal secure channel. The current Git checkout has no committed baseline or remote; create a reviewed backup/commit before integration. Do not commit credentials or student data.

Keep the live application and its database intact. Do not drag-and-drop this dist folder over the production site: 2,065 linked original-production paths and all server workflows are not bundled here. Do not deploy preview.py or portal-pages/fixture-preview.py; they are local QA utilities, not production servers.

## 2. Integrate into the existing source

Port the design tokens, scoped companion CSS/JS, presentation hooks, main skip-focus target and map semantics into the existing framework/layouts. Use its existing component and asset pipeline. Keep its original route definitions, business content, auth handlers, APIs and data models.

Preserve logo, approved photos/stories, language choices, prices/inclusions, assessment banks/IDs/seeds, formulas and prediction datasets. Keep original titles, descriptions, canonical URLs, structured data, robots.txt and sitemap index/files. Do not impose a new trailing-slash or redirect policy from the local static server.

The Phase 9 asset fix is essential: new enhancement CSS/JS must resolve on the serving build origin. Publish them alongside integrated templates; do not point a staging build to not-yet-published unithink.in asset paths. The deliberately live-form escape link must remain on the real production website during local review.

## 3. Configure staging from real evidence

Use the original variable names and provider bindings from source, not invented placeholders. ENVIRONMENT_REVIEW.md records what is known and unknown. Keep server secrets in the existing host's secret manager and out of client bundles, logs and Git.

Use an owner-approved staging Clerk application/domain configuration. The preserved production client configuration explicitly rejects localhost. Do not clear the key, bypass authorization, manufacture sessions or use demo records to make a sign-in test appear successful. Keep the original session/token and server-side permission design.

Connect the original database, upload storage, lead/report delivery and payment sandbox services. No provider credentials or environment settings were changed by this task. Preserve existing CSP and integration controls; resolve required provider-domain configuration through the original setup rather than broadly weakening security.

## 4. Verify production route and API handling

Serve original page paths and original asset paths through the existing host. Keep /api/* requests routed to the real server handlers; a generic SPA fallback must not turn API failures or unknown/private paths into a fake homepage success.

Observed contracts include /api/lead, /api/create-order, /api/verify-payment, /api/career-profile, /api/career-profile-pdf, /api/me, /api/partner, /api/my-documents, /api/my-referral, /api/upload-document and /api/partner-refer. These names come from public clients, not a verified full server specification. Preserve request fields/actions/authorization and discover the remaining contracts in source.

The existing Razorpay client needs original server order creation and payment verification. Keep real webhook/receipt reconciliation on the server. Uploads need the original start/finish ticket flow and storage PUT, with original record ownership. Do not replace any missing handler with fabricated data or success messages.

## 5. Complete mandatory staging acceptance

- Run the original lint, test and production build commands from the real manifest. Re-run this review's `python build.py` as a preservation check, not as a substitute for the source-framework build.
- Verify real sign-in, expiry and logout; student A versus student B; linked versus unlinked parent; partner's own versus another partner's referrals; and direct private-document access.
- Fix the original counselling-stage-only checklist key by namespacing/migrating it using authenticated identity, then test shared-browser account switching. Preserve existing answers and do not silently discard recovery copies.
- Verify real consultation/profile-evaluation/referral receipt and routing, consent/guardian email, report/PDF delivery, saved assessment reconciliation and supported access codes/entitlements.
- Exercise payment sandbox success, cancellation/failure, server verification and receipt reconciliation without charging production funds. Any real transaction remains a user-controlled action.
- Confirm all approved images in the target browser/network environment. HTTP-client restrictions on 112 Wikimedia image URLs do not establish universal breakage; a representative browser image loaded. Review all external-link failures/restrictions before editing original destinations.
- Recheck keyboard/focus, screen-reader behavior, responsive results/modals and production Web Vitals. No Lighthouse or WCAG certification is implied by the static audit.

## 6. Release only after explicit authorization

Document the source commit, successful staging evidence, complete environment configuration and resolved blockers. Obtain the user's explicit deployment authorization. Then use the original hosting process, preserving API routes, callbacks/webhooks, domains and TLS.

Use versioned enhancement assets or invalidate their changed/new paths according to the existing host's process. Keep a rollback to the last known good application version and original assets; avoid destructive database changes as part of this UI release. Verify key routes, auth ownership, forms, payments and assets after deployment, then monitor real errors through the existing tooling.

## Local review commands

```powershell
python build.py
python preview.py --port 4180
# http://127.0.0.1:4180/
```

For original labelled sample layouts only: `python portal-pages/fixture-preview.py` on port 4174. Never publish that fixture or distribute its sample referral links. Original server workflows remain unavailable in local preview and submissions are intentionally blocked.
