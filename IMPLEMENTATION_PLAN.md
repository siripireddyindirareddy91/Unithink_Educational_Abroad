# Implementation plan and approval gate

10 December 2026. Phase 1 only. No implementation is authorized in this audit. Exact application files/components to modify cannot be named until the existing source is supplied.

## Prerequisites: finish Phase 1

1. Locate/import the actual existing repository and any separate backend; confirm branch and deployed revision. Do not scaffold a replacement website.
2. Inspect applicable project instructions and existing documentation before edits. Inventory all files excluding generated/vendor content, recording exclusions.
3. Create an owner-approved recoverable backup and baseline commit of actual source/assets/configuration references; retain database backup securely outside Git.
4. Read manifests/lockfiles, route definitions, server code, schema/migrations, CSS/tokens, infrastructure and tests. Record exact versions and file references in these documents.
5. Enumerate every route, dynamic content record, API, form handler, integration and reusable component. Identify seven tool algorithms/datasets and preserve representative expected outputs.
6. Inspect demo flags, authentication/ownership rules, parent consent, referral attribution, payments/webhooks and private uploads. Use sanctioned test accounts/sandbox credentials through secure configuration only.
7. Run documented existing build/lint/test commands and capture baseline failures. Establish a browser/runtime baseline without creating production submissions.
8. Update this audit with verified findings, precise file-level change scope, risks and unresolved dependencies. Obtain approval before Phase 2.

## Recommended subsequent development order (proposal only)

| Phase | Scope and intended file selection | Validation/gate |
| --- | --- | --- |
| 2 | Existing tokens/styles and shared header/footer/form/button components, once identified | Brand, route and keyboard/responsive regression checks |
| 3 | Existing homepage sections | Preserve content, approved assets and callback delivery |
| 4 | Existing service, India/abroad, research and pricing pages | Preserve maps/datasets, prices, GST, booking and payment behavior |
| 5 | Seven existing tools, Happy Path and Dream to Degree | Compare original outputs; test saved answers and version compatibility |
| 6 | Existing parents, guides, journal, team, stories and gallery pages | Preserve URLs/content/metadata and image approvals |
| 7 | Existing login/student-parent/partner portal interfaces | Keep demo labels; verify sessions, role isolation and storage; backend activation requires explicit scope |
| 8 | Responsive/accessibility/performance refinement across existing files | 360/390/430/768/1024/1280/1440/1920px; keyboard, focus, contrast, reduced motion and overflow |
| 9 | Final regression and refinement | Existing test/lint/build commands; tool results, sandbox checkout, form delivery and authorized portal tests |

After source review, prioritize any verified data-loss, authorization or payment defect before cosmetic work. Do not silently turn a demo into production or replace a backend with fake success UI.

## Risks and dependencies

- Missing source is the immediate blocker. Public HTML cannot recover backend code, database state, credentials or original business logic.
- An empty Git repository provides no rollback for the deployed site. Confirm source/deployment parity before modifying files.
- Authentication depends on a publicly stated pending Clerk connection; exact configuration and role architecture remain unknown.
- Saved assessment answers and schema/version transitions can cause data loss if changed without migration/regression evidence.
- Predictor data and calculator assumptions need provenance and baseline fixtures; never invent ranks, fees or eligibility facts.
- Forms, uploads, referrals and payments require server-side contracts and controlled validation; visual success messages cannot establish delivery or settlement.
- SEO/dynamic content and protected routes cannot be exhaustively enumerated without source and content records.
- Approved business content/assets and published prices must remain intact. No new paid APIs or credentials should be introduced without approval.

## Phase 1 delivery status

Five preliminary audit documents created; application code untouched. Full source audit and its build/runtime checks remain blocked. Next: provide the existing checkout/repository location, complete Phase 1 evidence, then review and approve Phase 2. No implementation, deployment or commit was performed.


## User-supplied Stitch reference update — 10 December 2026

The user subsequently authorized a local foundation without original source and supplied Stitch designs for all upcoming phases. Follow [DESIGN_REFERENCE.md](DESIGN_REFERENCE.md) for the persistent screen map and theme. Shared preview files now adopt those tokens; original production code is still unavailable. Do not treat mockups as verified backend behavior or permission to fabricate data. Existing Phase 1 findings remain historical evidence; this update does not make the missing-source audit complete.


## Phase 4 local review implementation

Five requested service pages and the existing linked /study-abroad/plan page now have a shared Stitch/Phase 2 presentation layer. All visible content, fields, original scripts and datasets are compared against captured public pages. See PHASE_4_REPORT.md. Source-framework integration and real backend/payment QA remain outstanding; no live deployment was performed.


## Phase 5 local review implementation

Seven tools plus Happy Path and Dream to Degree now use the shared Stitch/Phase 2 presentation layer, with original business modules/datasets retained. New UI navigation/validation and separate Career Profile raw recovery copies are tested. See PHASE_5_REPORT.md; real auth/code redemption, report delivery and the full timed Aptitude run remain staging dependencies. No live deployment performed.


## Phase 6 local review implementation

Six content index pages and all 118 linked Guides/Journal articles now use the shared design system and Stitch visual direction. Original content, routes, approved assets, testimonials and scripts are preserved and checked. Search/filter controls, reading navigation and gallery accessibility are added locally. See PHASE_6_REPORT.md for tests and existing published fact-placeholder issues. Production source integration and staging backend QA remain outstanding; no deployment performed.


## Phase 7 local review implementation

Five existing login/portal/document/partnership routes now use Stitch/Phase 2 styling, accessible loading/errors and preserved authentication scripts/configuration. See PHASE_7_REPORT.md. Fresh captures contain Clerk configuration, updating the earlier demo-only finding. Normal routes do not fall back to sample data; a separate non-packaged fixture was used for demo UI checks. Four public API GET endpoints reject unauthenticated requests with 401. Original checklist storage is stage-scoped rather than account-scoped, a release blocker requiring source integration. Real cross-account, parent linking and partner ownership staging tests remain outstanding. No deployment performed.


## Phase 8 local responsive review

All 710 published sitemap URLs and existing non-sitemap review routes are now captured (717 known routes). A post-build responsive/accessibility layer preserves source content, metadata, scripts, auth settings and API contracts. All-route mobile checks and 480 major/template checks at eight widths pass; full build passes 2,102 tests. See PHASE_8_REPORT.md. Source integration, authenticated role/ownership QA, account-scoped checklist storage and production Web Vitals remain release work. No deployment performed.


## Phase 9 QA and deployment preparation

Final local QA found and fixed two Phase 8 packaging regressions: shared UI CSS/JS wrongly targeted the original production domain, and a live-form escape link looped to localhost. Regression coverage now checks asset origins and the live escape link. Final review build passes 2,103 tests; 717 final local routes pass; fresh post-fix core/sample layouts pass 256 checks across all eight requested widths. See PHASE_9_REPORT.md and DEPLOYMENT_PREPARATION.md. Production status remains NOT_READY_FOR_PRODUCTION: missing original source/configuration, Clerk localhost domain restriction, authenticated ownership/storage issues and real backend/payment acceptance gates remain. No deployment performed.
