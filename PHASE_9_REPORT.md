# Phase 9 — Final QA and handoff

10 December 2026. **Local review build passes; production release is NOT READY. No deployment was performed.** Two packaging regressions were found and fixed. Original backend/application source and authorized staging accounts are still unavailable, so successful live submissions, payment completion and authenticated role ownership cannot be certified.

## Completed phases and evidence boundary

| Phase | Delivery status |
| --- | --- |
| 1 — Audit | Public inventory and missing-source audit documented. Original framework/version, server architecture and database models remain unverified. The user subsequently authorized the captured-site/local workflow. |
| 2 — Design system | Reusable HTML/CSS/JS foundation and Stitch brand tokens implemented locally. |
| 3 — Homepage | Existing sections, approved photography/stories, figures, CTA/form and navigation enhanced locally. |
| 4 — Services | Five main services/pricing plus the existing detailed abroad planner enhanced. Prices/inclusions preserved. |
| 5 — Tools | Seven tools, Happy Path and Dream to Degree enhanced around unchanged original modules/data. Local recovery/export added separately from canonical assessment storage. |
| 6 — Content | Six index pages plus 118 existing Guides/Journal article layouts enhanced. |
| 7 — Portals | Login, shared student/parent dashboard, documents, partner dashboard/programme interfaces enhanced; original auth preserved. Authenticated permissions remain staging work. |
| 8 — Responsive | 717 captured routes covered by shared responsive/semantic layer, SEO and preservation checks. Phase 9 corrects asset routing that prevented earlier enhancements from initializing on some pages. |
| 9 — QA/preparation | Available test suite/build, fresh functional checks, resource/link inventory, regression fixes and deployment handoff completed. Production acceptance gates remain open as listed below. |

This is a dependency-light local review of public rendered pages and unchanged public modules, not a reconstruction of the original backend or an original source-framework production build. Do not replace the live application with this folder as a standalone deployment.

## All updated pages

The build contains **717 routes**: one homepage, six service/planner pages, nine tool/journey pages, 124 content pages, five portal/programme pages and 572 additional public country/university/directory/campaign/information pages. The public sitemap accounts for 710 URLs; existing non-sitemap review routes complete the inventory.

The complete page list is [qa/UPDATED_PAGES.csv](qa/UPDATED_PAGES.csv), with source and built file paths. [responsive/routes.json](responsive/routes.json) is the build manifest. There are also **2,065 linked original-production paths not bundled here**; their availability checks returned 200, but their workflows are not reconstructed locally. Private and other dynamic routes cannot be exhaustively enumerated without original source.

## Regressions found and fixed

1. **Shared asset origin:** the Phase 8 postprocessor treated new root-relative enhancement assets as original-site assets and rewrote them to unithink.in. Those files are not yet published there, so shared CSS/JS—including assessment navigation, validation and recovery UI—could fail to initialize. The postprocessor now preserves the build-origin paths. Per-route assertions explicitly reject wrong production-domain URLs for new shared assets. All 32 bundled resource URLs returned 200 locally, and runtime asset-origin checks pass.
2. **Live-form escape CTA:** the homepage's “Open the live consultation form” link was being localized, sending the reviewer back to localhost. It is now explicitly marked as a production escape link and remains https://unithink.in/#book. A dedicated regression test verifies it; the browser check confirms it.

No tests were disabled or skipped to obtain a successful result. The initial resource results remain in `qa/network-before-fix.json`; final results are in `qa/network-results.json`. The incomplete browser batch that exceeded the automation time limit was discarded and rerun in smaller groups. Earlier Phase 8 runtime claims are superseded where the shared-asset regression affected initialization.

## Functional testing

| Requested check | Final result |
| --- | --- |
| 1. Homepage loads | PASS locally; sections, original figures and consultation CTA render. |
| 2. Navigation works | PASS for checked local links/menu/keyboard interactions; destinations preserved. Live-form escape corrected. |
| 3. Existing routes work | 717/717 final local routes return 200. All 2,065 additional linked production paths checked with HEAD return 200. This verifies availability, not every workflow or private route. |
| 4. Service pages work | Render/layout/CTA/form contracts pass. Real booking delivery remains unverified. |
| 5. Pricing correct | Career Clarity ₹3,500 + GST; Comprehensive Counselling ₹25,000 + GST; India Admission Guidance ₹25,000 + GST; Application & Admission Support ₹48,500 + GST; country-focused support consultation-based. Original inclusions retained. Career Clarity total ₹4,130 preserved. |
| 6. Forms validate | Missing required fields, malformed numeric values and existing pattern/range checks exercised. Valid synthetic forms are blocked honestly on localhost. |
| 7. Correct backend submission | Original fields, actions and scripts pass preservation contracts. **BLOCKED end-to-end:** no production POST, CRM delivery or email was sent; server source/staging unavailable. |
| 8. Payment intact | Original Razorpay client module, create-order/verify-payment paths and form data preserved. Valid local booking is intercepted before any order. **BLOCKED:** sandbox transaction, webhook and receipt reconciliation. |
| 9. Career Assessment | PASS: empty Next rejected; all 18 statements completed with maximum synthetic answers; original balanced-interest result rendered; progress shows 18/18. |
| 10. Career Profile save/resume | PASS locally: seven answers survive Back/Next and reload on an isolated origin. **BLOCKED:** cloud sync, real access codes, guardian email, paid entitlement and full timed run. |
| 11. College Predictor | PASS: rank 1,500 shows original NIT likely/target results; zero rank is invalid. Existing cutoff/data checks retained. |
| 12. Admit Chance Predictor | PASS: original CGPA 8/IELTS 7 defaults produce existing results; CGPA 10.01 rejected. No weights changed. |
| 13. Cost Calculator | PASS: Germany defaults ₹26.0 lakh; negative scholarship is invalid and hides the result. Original duration/data retained. |
| 14. EMI Calculator | PASS: original defaults ₹51,107 monthly; zero loan amount rejected. Existing amortization/boundary evidence retained. |
| 15. Happy Path | PASS: missing answer rejected; six maximum scored answers render original Builder direction; optional context remains optional. |
| 16. Login | Selection routes preserved. **BLOCKED success test:** Clerk reports that the production client configuration only permits unithink.in and rejects localhost. Configuration was not replaced to fake a login. |
| 17. Student/parent permissions | **BLOCKED real-role acceptance.** Four known API paths reject unauthenticated reads with 401; simulated client contracts keep data hidden on denied/missing/error responses. Neither establishes authenticated ownership. |
| 18. Referral portal | Original labelled sample layout and controls tested in isolated fixture; real partner ownership, paused accounts, referral creation and attribution remain staging tests. |
| 19. Images load | 230 image URLs inventoried: 118 return 200 to HTTP checks; 112 are restricted to the HTTP client even on range GET. A browser-rendered Monash image from the restricted host loaded successfully, so these are not declared universally broken. **All-image certification remains open.** |
| 20. CTAs work | Static destinations, fragments and contracts preserved; guide search, gallery, booking validation and key navigation retested. No messages, payments, referrals or report requests transmitted. Full authenticated/external CTA acceptance remains open. |

Synthetic assessment/form values were used only on localhost port 4180, avoiding earlier preview-origin storage. The sample portal server uses the website's original demo branch with conspicuous labels and is excluded from dist. Normal portal output retains original configuration and hidden gates.

## Test suite and build status

- **PASS:** `python build.py` — **2,103 tests**, zero reported test failures/skips. Logs: `phase9-build-final.log`.
- Python suites: 10 homepage, 54 services, 81 tools, 1,116 content, 50 portal and 747 responsive/assets/contrast tests.
- Node suites: eight recovery, seven shared components, seven article matching and 23 auth-contract/document-validation/UI-state tests.
- **PASS:** additional Python AST/Node syntax checks. These are syntax checks, not a substitute named “lint”.
- **UNAVAILABLE:** an existing lint command, package manifest, lockfile and original framework build command were not supplied. No lint success or original production build is claimed.
- **PASS:** final static audit across 717 pages: no missing image alt attributes, unlabelled static fields, heading skips or duplicate IDs; original metadata and structured data retained.
- **PASS:** fresh post-fix responsive matrix — 32 affected core/sample portal layouts × eight widths = **256 checks**, with no horizontal overflow or wrong-origin shared assets. Widths: 360, 390, 430, 768, 1024, 1280, 1440 and 1920px.

The broader Phase 8 public-template sweep remains earlier evidence, not a replacement for these post-fix runtime checks. Browser metrics do not certify every possible overlap, every dynamic assessment state, WCAG conformance or Core Web Vitals. No Lighthouse score was fabricated.

## Console, network and links

The checked tool/booking session returned no console errors. The portal check returned an explicit Clerk production-domain restriction on localhost; it is recorded as an environment-dependent integration blocker, not hidden as a passing login. Private and demo dashboards remain hidden and the delayed-access message offers recovery.

Final resource checks cover 2,340 unique resource/linked-production targets: 2,228 return 200 and 112 image URLs return 403 to the HTTP client. All 48 stylesheet/script resources return 200, including 32 checked against the local build; all 2,065 unbundled production destinations return 200. No 404 remains in this resource set after correcting the origin classification/routing. The original 16 new-build-asset URLs that were incorrectly checked/loaded on production are retained in the before-fix evidence.

The link inventory contains 4,989 unique destinations, zero missing bundled resources and zero unresolved static fragment candidates. External-university/government/social links receive a separate best-effort HEAD scan; its results and limitations are recorded in the final external-link addendum and `qa/external-link-results.json`. A successful HEAD is not a completed workflow; 403/405/timeouts are not proof of a dead URL. Existing upstream destinations were not invented or silently replaced.

## Components created and features improved

Reusable HTML/CSS patterns live in `design-system/components.css`, `templates.html`, `components.js` and `tokens.css`: header/navigation/dropdown, primary/secondary buttons, cards/grid, section headings, input/select/check/error/help patterns, FAQ, testimonial/quote, pricing/service cards, footer, spinner/loading and success/error alerts. These are not claimed as missing framework component files.

Captured pages keep original markup/controllers and share scoped companion layers in homepage/, service-pages/, tool-pages/, content-pages/, portal-pages/ and responsive/. Improvements include question navigation/progress, numeric feedback, raw recovery copies, article search/filter/TOC, gallery counts/focus return, clear portal states, responsive menus, focus targets and map button semantics. Stitch supplies visual direction; original approved content/photos supply business facts.

## Features preserved

Original route paths, content, logo, published figures/prices/inclusions, real testimonials, approved source imagery, language options, calculation/scoring/prediction modules and datasets, original canonical assessment key/seed/question IDs, form fields/consents, auth configuration, API paths, payment modules, metadata, canonicals, robots and sitemaps are retained and compared. No dummy results, fake login, fabricated integration or promised publication was introduced. No original backend/database logic was edited because it is not present here.

## Files modified and inventory

Phase 9 application/review-tool fixes: `homepage/index.html`, `responsive/prepare.py`, `responsive/checks.py`, and `preview.py` (optional isolated port plus safe main guard). All generated dist pages were rebuilt. No application routes were deleted or renamed.

QA additions: `qa/inventory.py`, `network.py`, `recheck-resources.py`, `external-links.py`, result JSON files, `UPDATED_PAGES.csv`, `readiness.json` and `FILE_MANIFEST.json`. Handoff: this report, `DEPLOYMENT_PREPARATION.md`, `ENVIRONMENT_REVIEW.md` and status addenda in the implementation/component/Phase 8 documents.

The broader implementation files are grouped by the six companion directories and original captures under references/. The full current workspace manifest is `qa/FILE_MANIFEST.json`. Git has no committed baseline and all project files remain untracked, so this is a current file inventory, not an invented historical Git diff.

## Remaining issues and backend dependencies

Production release remains blocked by missing original source/build/hosting configuration; real Clerk staging-domain and role-account acceptance; server/database ownership rules; and actual delivery, upload, report/PDF and payment reconciliation. Exact required environment names/values cannot be verified without source; see `ENVIRONMENT_REVIEW.md`. No secrets were collected or printed.

The original portal checklist key is counselling-stage scoped rather than account scoped. Shared-browser selections can carry across users at the same stage; this remains a release blocker requiring a source-level identity namespace/migration and account-switch test. This UI phase does not change business/auth storage logic to conceal the issue.

Real parent-child relationships, partner ownership, expired sessions/logout, direct private document URLs and cloud recovery remain unverified. Remote asset availability needs full staging-browser review. Full timed Aptitude and all dynamic result states were not rerun. Existing content fact placeholders and source-date accuracy remain editorial work; they were not replaced with invented facts.

## Deployment instructions and decision

See [DEPLOYMENT_PREPARATION.md](DEPLOYMENT_PREPARATION.md) for integration, original-host routing/API requirements, staging acceptance, rollback and release gates. See [ENVIRONMENT_REVIEW.md](ENVIRONMENT_REVIEW.md) for configuration evidence. Machine decision: `qa/readiness.json` = **NOT_READY_FOR_PRODUCTION**.

Use `python build.py` and `python preview.py --port 4180` for local review. Do not use preview.py or the sample fixture as a production server, do not deploy only dist over the existing application, and do not publish until the real source/backend gates pass and the user explicitly authorizes it. The owned preview servers are stopped after QA.


## External-link scan addendum

All 1,490 existing external HTTP(S) destinations were checked with HEAD. Results: 882 returned 200, two returned 202, 339 returned 403, 248 were unavailable to the HTTP client, 13 returned 404, and one each returned 400, 405, 406, 412, 429 and 500. Mailto/tel schemes were inventoried without sending messages or making calls.

Range-GET follow-up of the 15 HEAD-404/405/server-error cases returned one 200, one 206, twelve 404 and one 500. The remaining 13 source-linked cases are listed with their originating pages in `qa/unresolved-external-links.json`; all were present in pre-enhancement source. They were not silently replaced, redirected to unrelated pages or counted as successes. These upstream/source links require publisher/owner review before full link acceptance. Other 403/timeout/rate-limit responses require browser/staging verification; they are not classified as universally dead.

This evidence means “all CTAs and images work” cannot be certified without qualification. Build/resource-origin regressions are fixed, while existing upstream issues and integration gates remain visible. The production decision stays NOT_READY_FOR_PRODUCTION.
