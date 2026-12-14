# College Discovery and Application Engine — Phase 1 inspection

Inspection date: 14 December 2026, Asia/Calcutta.

## 1. Scope and outcome

This report describes the actual current checkout. This phase inspected files, route inventories, embedded datasets, application code, SQL, configuration, existing reports and local tests. It did not implement features, import or enrich college data, change application files, run the file-generating build, query the live database, submit forms, deploy or push code.

The attached complete-engine brief is a future product specification. Its instructions to implement modules, submit applications and deploy do not override the current request to inspect only and stop before Phase 2. The request to expand abroad coverage is included in the later-phase plan below; no new abroad records were searched for or added in this phase.

**Main findings:**

- The current project is a Python-generated static HTML/JavaScript site with Node.js API functions, not an empty repository and not a source Astro/React/Next.js application.
- There are 717 routes in the original route inventory. An additional, uncommitted resume-college finder exists in source and generated output, bringing the current generated HTML total to 718. It must be reviewed as an unfinished draft, not assumed deployed or browser-verified.
- There is already substantial abroad content: 645 explorer institution points across 29 country groups, 23 destination/planning records and 129 captured abroad university detail routes. India has 1,458 explorer points. These are discovery datasets, not a verified global admissions database.
- The supplied Excel file is a contact list, not an eligibility/course/fee database. Its bytes match the workbook used by the existing draft import.
- A Supabase-backed API implementation and SQL schema exist. No normalized college, course, verified-source, structured admissions profile or application-submission model currently exists.
- The selected safe local test suite passed 72 tests; the read-only generated-output verifier passed. Browser PDF/DOCX operation, live credentials, provider configuration and current deployment state were not certified in this phase.

## 2. Git state and safe checkpoint

At inspection start:

- Working branch: `main`.
- HEAD: `0503ed592c9e1c8d300e1764f29fd84770e7f7b1` — `Fix site-wide scrolling panels and refine remaining Stitch sections`.
- Tracked files in HEAD: 2,110.
- Existing changes: 11 tracked files modified, plus four untracked groups containing 394 files. No staged changes were present.

Existing modified files were `.gitattributes`, `.gitignore`, `.vercelignore`, `build.py`, `deployment/verify-output.cjs`, `package.json`, `vercel.json`, and generated HTML for `/`, `/study-in-india`, `/tools` and `/tools/college-predictor`.

Existing untracked groups were `resume-colleges/`, `dist/resume-colleges/`, `dist/tools/resume-college-predictor/` and `qa/resume-colleges-build.json`. The resume source contains the catalogue, parser, browser client, styles, template, importer, tests and vendored PDF.js resources.

After reviewing those changes, a **local safety checkpoint** was created:

| Item | Value |
| --- | --- |
| Checkpoint branch | `codex/college-ai-phase1-baseline-20261214` |
| Checkpoint commit | `16fc35395f3b19f417da7d96d9f4fc79f7f79e82` |
| Parent/base | `0503ed592c9e1c8d300e1764f29fd84770e7f7b1` |
| Pending file contents preserved | 405 files: 11 modified tracked files and 394 untracked files |
| Method | Separate temporary Git index, checkpoint commit and branch reference; no checkout or stash |
| Main branch and HEAD | Unchanged |
| Actual staging index | Unchanged; remains empty |
| Working-file verification | SHA-256 checks confirmed all 405 pending file contents remained unchanged |
| Remote operations | None; the checkpoint was not pushed |

This is a WIP preservation checkpoint, not an approval or release of the resume feature. Ignored environment files, local account credentials and QA resume fixtures were not added. This newly created report is separate from the pre-inspection checkpoint. No pre-existing documentation was overwritten.

## 3. Actual frontend architecture

The site is assembled from captured public HTML and browser modules. Astro provenance is visible in `data-astro-*` attributes and `_astro` assets, but the original `.astro` source, framework dependency manifest and Astro configuration are absent. The original framework version cannot be established from this checkout.

The current implementation uses:

- Python HTML/file transformations and route manifests.
- Static HTML, CSS, SVG and browser JavaScript, including retained compiled modules.
- A generated `dist/` tree served as static pages.
- Same-origin `/api/*` routes implemented with native Node.js code.
- Stitch-driven styling and structural transformations layered over existing content.

There is no current Next.js, React or Vite build configuration. `vercel.json` explicitly sets `framework: null`. `package.json` declares Node `24.x`, build/test commands and no npm dependencies. Vendored PDF.js in the unfinished feature is a real third-party browser dependency despite the absence of npm dependencies.

### Build order in the current `build.py`

1. Validate/package the homepage and shared design-system assets.
2. Generate six service routes from captured reference pages and copy original browser modules.
3. Generate nine tool/assessment/journey routes and run profile-recovery/shared UI tests.
4. Generate 124 content routes and run content-filter tests.
5. Generate five login/portal/partnership routes and run authentication presentation contracts.
6. Package the original 717-route responsive catalogue, run preservation/Stitch checks and static accessibility/metadata audits.
7. Bind the current backend client and derived authentication adapters after capture-preservation checks.
8. Run backend and composition/folio preservation tests; generate the current visual layers.
9. **Uncommitted addition:** run resume matching tests, check its browser client syntax and package the extra resume route plus four discovery banners.
10. Verify the generated output.

`build.py` and the `prepare.py` scripts write files. They were inspected, not executed during this audit. Editing generated HTML alone is unsafe: a later build can replace it. New features must be connected through the appropriate source template/generator and tested at the final generated stage.

### Deployment architecture

`vercel.json` serves `dist/`, rewrites `/api/:path*` to the API entry point and sets `noindex, nofollow` plus `nosniff` response headers. Its current, uncommitted build command verifies committed output and runs backend/resume tests; it does not regenerate all pages on Vercel. Therefore source and generated output must be synchronized before a later release.

The repository records a separate Vercel review URL. It does not establish that the original `unithink.in` application source or domain has been migrated. Historical deployment reports are evidence of earlier checks, not fresh live verification on 14 December.

## 4. Important directories and files

Counts are the current filesystem inventory, excluding Git internals and `__pycache__` within the listed directories. They include generated/captured/vendor files and are not counts of hand-authored components.

| Directory | Files | Role and important files |
| --- | ---: | --- |
| `api/` | 2 | `index.js` and `[...path].js` delegate to the Node API handler |
| `backend/` | 17 | `server.cjs`, `client.js`, auth bridges, four SQL files, tests and setup README; private QA configuration was not read |
| `homepage/` | 5 | Homepage template, CSS, JS and preservation checks |
| `service-pages/` | 12 | Six generated source pages; `pages.json`, `prepare.py`, `services.css`, `services.js`, `checks.py` |
| `tool-pages/` | 17 | Seven free tools plus Happy Path and Dream to Degree; safety JS/tests and route map |
| `content-pages/` | 133 | 124 content templates, generators and filter logic/tests |
| `portal-pages/` | 17 | Login, student/parent, document, partner and partnership pages; gate/UI contracts and local fixture tooling |
| `design-system/` | 8 | Tokens, shared CSS/JS, component examples and interaction tests |
| `responsive/` | 13 | Original route catalogue, shared navigation/footer/accessibility safeguards, preparation and audit scripts |
| `stitch-layouts/` | 6 | Original-route screen map and CSS/generator checks for 36 Stitch layout families |
| `visual-updates/` | 13 | Premium CSS, homepage/Abroad compositions, 45 purpose-specific folio families, navigation and asset packaging |
| `references/` | 851 | Captured HTML, browser modules, original CSS and SEO assets; historical evidence, not a complete editable framework project |
| `public-assets/` | 81 | 80 approved local image/flag/map assets and their digest manifest |
| `resume-colleges/` | 198 | Uncommitted resume-college finder, sanitized JSON catalogue, importer, pure matching tests and 188 vendored PDF.js resources |
| `dist/` | 1,050 | 718 generated HTML routes plus styles, modules and media; generated output |
| `deployment/` | 1 | `verify-output.cjs`: integrity, route, backend binding and new resume output contracts |
| `qa/` | 85 | Historical results, release reports, verification scripts and logs; some files are ignored local artifacts |

Other important root files: `build.py`, `build_io.py`, `package.json`, `preview.py`, `vercel.json`, `.gitignore`, `.vercelignore`, `.gitattributes`, `README.md`, the earlier phase reports and this inspection report. No `AGENTS.md` was found in the project inventory.

## 5. Existing routes and college-related functionality

The original route groups are: homepage 1, services 6, tools 9, content 124, portals 5 and additional captured routes 572, totaling 717. Route identity is controlled by the JSON manifests and mirrored directory paths.

| Surface | Current route(s) | Existing functionality and reuse boundary |
| --- | --- | --- |
| India discovery | `/study-in-india` | Geography explorer, institution type/stream controls, state/city drill-down, stream guidance and enquiry CTAs. Reuse its layout and data, but do not treat map entries as complete admissions profiles. |
| India location pages | 213 `/study-in-india/cities/...` and 34 `/study-in-india/states/...` routes | Captured location guidance and links. Coverage is not a canonical 28-state/8-UT implementation. |
| India institution pages | 9 `/study-in-india/universities/...` routes, plus directory | Captured institutional content; most map-linked detail paths are absent locally. |
| Abroad discovery | `/study-abroad` | Country/region/city explorer, subject guide, country matcher, destination filters and consultation CTAs. |
| Abroad planning | `/study-abroad/plan` | Country preferences, indicative cost comparison and planning timeline based on embedded country records. |
| Abroad details | 23 destination roots, further guide pages, 129 university detail routes | Existing content should be reconciled into a common institution model rather than duplicated. Not all existing map paths have captured pages. |
| College rank predictor | `/tools/college-predictor` | Existing exam/rank/category/quota calculation and Likely/Target/Reach presentation using a very small historical cutoff list. |
| Admit predictor | `/tools/admit-chance-predictor` | Rule-based profile/course bands from six programme records. No ML model or validated probability service was found. |
| Financial tools | `/tools/study-abroad-cost-calculator`, `/tools/education-loan-emi-calculator` | Existing cost/loan calculation logic; preserve it and distinguish indicative figures from verified programme fees. |
| Related guidance | `/profile-evaluation`, `/tools/career-assessment`, `/career-profile`, `/happy-path`, `/dream-to-degree` | Profile enquiry, assessments and journey guidance. Assessment storage is not a structured admissions-profile model. |
| Shortlist/comparison | `/shortlist`, `/compare`, `/universities` | Existing captured UI and shortlist browser module using `ut-shortlist`; no normalized account-backed college shortlist/comparison API found. Do not mistake these for a completed cross-device application engine. |
| Account/document UI | `/login`, `/portal`, `/portal/documents`, `/partner`, `/partners` | Existing authenticated account/document and referral flows. Parent access shares the student portal with approved linking. |
| Resume draft | `/tools/resume-college-predictor` | Additional uncommitted route, currently India-only. Local text extraction, editable text, keyword/location matching, browse/filter/pagination and CSV export are implemented in source. It is not a structured AI admissions engine. |

The new draft adds entry banners to the homepage, tools directory, India page and existing rank predictor. It intentionally retains the original predictor and does not replace its logic. No separate route called “College Website” was found; India/Abroad discovery, tools and directories are the existing integration points.

## 6. Current datasets and coverage gaps

### India explorer

`service-pages/study-in-india.html` contains an `application/json` `.ex-data` payload with **1,458 distinct points/paths**, 34 region labels and these source type values:

- Private: 560; state: 523; deemed: 164; central: 57; `ini`: 154.
- Fields: `n`, `p`, `la`, `lo`, `r`, `c`, `t`, `s`, `f`, `k` (name/path, coordinates and categorical geography/classification data).
- Only **9 of those 1,458 paths** exist in the original local route catalogue.

Do not infer course-level offerings, fees, accreditation, placement figures or eligibility from these map fields. Resolve institution identity, region labels and authoritative sources before joining them to the Excel list.

### Abroad explorer and country planning

`service-pages/study-abroad.html` contains **645 distinct institution points across 29 country groups**. Point fields include names/paths, coordinates, region/city/country labels and some image URLs; institution type and stream values in the inspected abroad payload are empty.

Country point counts include USA 207, UK 113, Canada 98, Australia 55, New Zealand 25, France 20, Ireland 16 and Germany 16, with other records across 21 country groups. Only **124 of these 645 map paths** are in the captured route catalogue. The total 129 captured abroad university routes is a different inventory and is not interchangeable with that overlap count.

The `planner-data` JSON in the abroad landing/planner pages has **23 country records**, with currency/rate, UG/PG tuition figures, living cost, visa fee, study duration, post-study work text, intakes, time difference and language fields. All inspected `asOf` values are `2026-10-31`. These remain source-file dates, not current verification dates.

Some existing marketing copy refers to 712 universities/29 countries. The actual embedded map contains 645 points. These may describe different scopes; the repository does not reconcile them. Neither number proves exhaustive abroad coverage or currently authorized partnerships.

### Existing predictor data

- College Predictor: **19 records**, all with year **2024**. Breakdown: JEE Advanced 9, JEE Main 6, NEET UG 2, CLAT 2. Fields are exam, college/name, programme, category, quota, rank and year. CAT/CUET content elsewhere does not establish CAT/CUET prediction data here.
- Admit Chance Predictor: **6 embedded programme records** (`data-offers`) with institution/programme/course identifiers and minimum/good CGPA and IELTS values. These support the retained heuristic, not general admissions probabilities.

### Supplied workbook and unfinished import

The supplied `C:/Users/sirip/Downloads/All India_Wise_College_List.xlsx` has the same SHA-256 as the draft catalogue's recorded input. The inspected source structure is `College Contacts`, 1,847 data rows, with College Name, State, Email ID and Phone Number columns.

`resume-colleges/colleges.json` contains **1,845 unique name/location records** from those rows, consolidating two repeated name/state rows and retaining source row numbers. It has **25 source location groups**, normalizes Orissa to Odisha, and retains the ambiguous `Jammu` source label. Email and phone columns are excluded from the public JSON. An exact name/state duplicate is not proof that two campuses are identical, so keep the source-row evidence during reconciliation.

The spreadsheet does **not** supply course catalogues, fees, rankings, verified admission criteria, placement data, official websites/application portals or current deadlines. It cannot establish eligibility or a “top five” ranking. It is not yet unified with either explorer dataset or persisted as a college database.

## 7. Backend, database and authentication

### Runtime and API

`api/index.js` and `api/[...path].js` delegate to `backend/server.cjs`. The backend uses native Node fetch/crypto and provider HTTP APIs, not Express, an ORM or an installed Supabase client library.

| Area | Implemented handler paths |
| --- | --- |
| Status | `/api/health` |
| Authentication | `/api/auth/signup`, `/confirm`, `/exchange`, `/login`, `/logout`, `/reset`, `/session`, `/token`, `/password` under the auth prefix |
| Enquiries/account | `/api/lead`, `/api/me`, `/api/enquiries` |
| Guardian/referral | `/api/guardian-students`, `/api/partner`, `/api/partner-refer`, `/api/my-referral` |
| Assessment persistence | `/api/career-profile`, `/api/assessments` |
| Private documents | `/api/my-documents`, `/api/upload-document`, `/api/document-url` |
| Payment | `/api/create-order`, `/api/verify-payment`, `/api/payment-webhook` |

The health handler reports configuration-presence booleans; it is not itself a live database/storage round-trip. Source inspection found no college search API, structured resume extraction endpoint, AI-provider integration, form-mapping API, application draft CRUD or external college submission adapter.

### SQL models present

The four SQL files are `schema.sql`, `access.sql`, `privileges.sql` and `private-functions.sql`. There is no checked-in `supabase/migrations/` directory, so an ordered/versioned migration process needs formalization before new models are added.

| Model | Existing purpose |
| --- | --- |
| `account_roles` | Server-owned student/parent/partner/admin roles |
| `profiles` | Minimal user ID/name/created timestamp, not academic profile fields |
| `guardian_links` | Approved guardian/student relationship |
| `enquiries` | Consented leads and bounded JSON details |
| `assessments` | User/kind JSON state with revision conflict protection |
| `documents` | Owner-scoped file metadata, path, MIME, size and upload status |
| `payment_orders` | Server-owned price/order/payment state |
| `portal_records` | Advisor/counselling/sessions/applications JSON for existing portal display |
| `referrals` | Partner-owned referral leads |
| `assessment_access` | Full-assessment access entitlement |
| `app_private.access_codes` | Hashed expiring assessment codes; not a public college access mechanism |

`portal_records.applications` is a JSON display field, not the requested normalized application lifecycle, document association, field mapping, submission receipt or status-history model.

### Authentication/authorization behavior in source

- Supabase Auth provides identity; the server verifies the provider user and an active-session RPC before protected account operations.
- Access/refresh cookies use HttpOnly, SameSite=Lax and Secure outside local test mode. Refresh, logout and signed recovery handling exist.
- Authorization roles are read from `account_roles`. Editable user metadata is used for display names, not to grant roles.
- Source SQL enables RLS on the public models, with owner/approved guardian/partner predicates and explicit grants. Privileged session/code implementations are moved into `app_private`, with public invoker wrappers.
- Assessment saves require a revision and reject stale updates. Under-18 assessment state requires guardian details/consent; actual guardian email verification is not implemented by that check.
- Original compiled Clerk-facing views are retained through a compatibility bridge to the current backend. This is not proof that the current repository uses Clerk as its real identity provider.
- Private document storage supports PDF/JPEG/PNG up to 10 MB. The server validates declared type, uploaded size and file signatures and issues expiring signed URLs. **DOCX is not supported by the persisted document model/bucket**, although the separate local resume draft reads DOCX up to 5 MB. Keep these limits separate.

### Existing limitations to carry forward

Razorpay key/webhook/server-secret setup and owner administrator/email/SMTP/redirect configuration remain documented as pending. Source code explicitly returns unavailable states for unconfigured guardian/report email delivery. No handler for `/api/career-profile-pdf` was found. General resume DOCX persistence, replacement/deletion workflows, reusable application document consent and an external application audit trail remain future work.

No actual secret/environment values, private QA account configuration or production student records were read for this inspection. Provider dashboards/schema deployment were not queried; SQL presence does not prove live migration state.

## 8. Reusable presentation and draft resume behavior

Reuse `design-system/tokens.css` and `components.css` for token names, spacing, buttons, fields, messages and focus styles. The current premium overrides in `visual-updates/premium.css` use red/navy/ivory and Outfit/Inter; this supersedes older base heading-font declarations in some contexts.

`responsive/responsive.css` and `.js` own shared safeguards for navigation, footer, maps and semantics. `visual-updates/compositions.py/.css`, `folios.py`, `write_folios.py` and generated `folios.css` provide structural wrappers and purpose-specific layouts. This is a reusable HTML/CSS/JS layer, not a framework component package. Existing headers/footers are repeated generated markup, so integrate new screens at the generation layer and preserve script ordering.

The unfinished resume feature has:

- `import_catalog.py`: typed Excel import using `openpyxl`, excluding contact columns.
- `read-resume.mjs`: local browser PDF/DOCX/TXT extraction, file/page/text limits, ZIP/CRC checks and no OCR.
- `matching.mjs`: deterministic name-keyword/location rules; it does not parse a complete editable admissions profile or calculate verified eligibility.
- `client.mjs`, `page.html`, `styles.css`: upload/review/filter/browse/export UI, with memory-only resume text and no confirmed-profile backend persistence.
- `vendor/`: pinned PDF.js `6.5.438`, license, npm integrity metadata and 188 packaged resources.
- `prepare.py`: new route generation and banners on four existing routes. It contains fixed 1,845/1,847 count assertions, which must be revised before accepting a different import.

There is no configured OpenAI/Anthropic/Gemini integration in `backend/server.cjs`. Do not relabel this rule-based draft as AI or as an eligibility engine. Full browser upload/worker behavior and the expanded product scope remain unverified.

## 9. Build, preview and test commands

Observed local runtime: Node `v24.24.0`, Python `3.12.6`. `openpyxl`, `pypdf`, `python-docx` and `reportlab` are present in this environment; they are not declared as reproducible Python project dependencies. The core captured-site generator uses the Python standard library; reimporting Excel requires `openpyxl`.

| Command | Purpose / Phase 1 disposition |
| --- | --- |
| `python build.py` / `npm run build` | Full generation and checks; **not run**, because it writes source/generated artifacts |
| `node deployment/verify-output.cjs` | Read-only output verification; **passed** for original 717 routes and additive draft resume route |
| `node --test backend/server.test.cjs` | Mocked validation/security/provider contracts; included in selected local run |
| `npm run test:resume` | Pure draft catalogue/matching/upload-container tests; included in selected run |
| `python preview.py --port 4180` | Static `dist/` preview; API GET returns 503, POST is rejected, unknown paths redirect to the original host |
| `node backend/dev-server.cjs` | Local synthetic-account API preview on 4183; requires ignored QA configuration; **not run** |
| `node backend/live-test.cjs`, `deployed-test.cjs`, `role-test.cjs` | Real-service/historical verification harnesses; **not run** in this repository-only phase |
| `vercel deploy --prod --yes --scope resume-projects3` | Existing release method; **not run** |

The selected read-only local command was:

```sh
node --test backend/server.test.cjs resume-colleges/feature.test.mjs design-system/components.test.cjs content-pages/filter.test.cjs portal-pages/auth-contract.test.cjs portal-pages/ui-state.test.cjs tool-pages/profile-safety.test.cjs
```

Result: **72 passed, 0 failed, 0 skipped**. These validate local code/contracts, not complete browser behavior or live admissions integrations. No lint script/configuration was found. No dependency installation was performed.

The local backend preview MIME map currently has no `.mjs` entry and falls back to `application/octet-stream`; this is a development-preview blocker for the new ESM resume screen and should be addressed only in an approved implementation phase.

## 10. Conflicts with earlier documents

| Earlier statement | Current evidence / resolution |
| --- | --- |
| `PROJECT_AUDIT.md`: checkout contains only `.git`, no source/build/backend | Accurate historical starting point, false as a description of the current checkout. Current folders and code take precedence. |
| Older service/content/Phase 9 reports: no backend included; static-only integration guards | Superseded by `backend/server.cjs`, API wrappers, SQL and newer backend README/release records. Original private framework source is still missing. |
| Old Clerk-only/demo portal descriptions | Original modules and fallback branches remain, but current auth transport uses the Supabase-backed compatibility adapter. Never turn a demo branch into authenticated data. |
| README: 717 routes / 36 layout families | Correct original inventory; the current visual folio inventory has 45 compositions, and the uncommitted extra route makes 718 generated pages. These are different counts. |
| “No third-party packages required” | Applies to the core static/Node build, not every workflow: Excel import uses `openpyxl`; the draft includes vendored PDF.js. |
| Prior deployment/test results | Historical evidence only. This phase ran the selected local tests and output verifier; it did not reconfirm the live deployment or deployment of the unfinished draft. |
| Large university/college coverage claims | Map points, captured detail pages, marketing figures, programme records and Excel name/state rows are separate inventories. Reconcile them before presenting verified coverage. |

## 11. Risks, missing dependencies and blockers

1. **Data sufficiency:** course-level eligibility, budget matching, annual tuition, rankings, placement claims and deadlines require verified structured sources. Current records cannot support the full requested recommendations.
2. **Coverage:** many existing explorer paths have no captured local detail page. New imports need real generated routes or confirmed official destination links, not successful-looking fallbacks.
3. **Global scope:** “all abroad colleges” is not an inspectable completeness claim. Define countries, institution types, publication rights and authoritative coverage before automated enrichment. Existing 29-country data is the seed, not a worldwide authoritative registry.
4. **Freshness/provenance:** 2024 cutoff rows and 2026-10-31 planner dates need source/year checks. Store source URL, field-level evidence, verification time, academic year and unknown states; do not fabricate missing details.
5. **Identity resolution:** names/state labels, campuses and international aliases need stable institution IDs. Do not join records by fuzzy name alone or silently collapse campuses.
6. **Draft status:** the resume feature is uncommitted and not browser-certified. PDF workers, unsupported/scanned/encrypted files, failure handling, cancellation, mobile upload and privacy/network behavior need end-to-end tests before release.
7. **Data/AI privacy:** expanding memory-only resume parsing to server persistence or an external AI service changes consent, retention and exposure. Add explicit consent, owner-scoped records, validation and deletion/retention rules; protect minors and document access.
8. **Missing application infrastructure:** no college-specific field mappings, authorized submission adapters, per-application document links, immutable submission receipts or lifecycle history exist. The portal JSON field does not replace them.
9. **External portals:** CORS, authentication, changing forms, CAPTCHA/OTP/MFA, application fees and portal terms prevent universal automatic submission. Supported integrations require authorization and real responses; unsupported portals need reviewed drafts/manual completion.
10. **Security/operations:** any future website enrichment must prevent SSRF/private-network fetches, unsafe redirects and oversized/untrusted documents. Long crawls should not run synchronously inside the existing short HTTP request pattern. No job queue/crawler is currently configured.
11. **Migrations/reproducibility:** SQL is retained without a checked-in ordered migration directory; new schema needs a reviewed migration baseline. Python import dependencies and vendored parser updates need explicit documentation and integrity checks.
12. **Layered generation:** source transforms, derived auth modules, repeated markup and high-specificity CSS are brittle. Preserve raw captures, make changes in owning generators and verify final output. Do not broadly redesign unrelated pages.
13. **Pending production configuration:** payment, administrator/mail and auth email/redirect setup remain owner dependencies. This phase did not inspect secret values or resolve those dependencies.

## 12. Recommended files to modify after approval

| Area | Candidate files / additions | Constraint |
| --- | --- | --- |
| Existing discovery/navigation | `service-pages/study-in-india.html` generation inputs, `service-pages/prepare.py`, `responsive/*`, `visual-updates/navigation.py` | Preserve routes and original logic; use the owning generator rather than manual `dist/` edits |
| Resume feature | Existing `resume-colleges/*` draft, its importer/tests/packager | Reuse and harden; do not create a competing second uploader/recommender |
| Shared UI | `design-system/*`, targeted service/tool styles and `visual-updates/*` | Scope additions to College Discovery; retain brand, access gates and existing unrelated layouts |
| Data layer | New normalized college/course/source/geography import modules and validation fixtures | Reconcile existing explorer, detail and workbook records; preserve source lineage |
| Backend | `backend/server.cjs`, `backend/client.js`, API wrappers if routing needs expansion | Extend authenticated endpoints with ownership validation; keep provider secrets server-only |
| Database | Reviewed migrations derived from the existing SQL baseline | Add structured profiles/resume metadata, institutions/courses/evidence, recommendations/shortlists, application mappings/drafts/documents/submissions/history; do not repurpose assessment JSON indiscriminately |
| Document manager | Existing document API, schema/storage constraints and `portal-pages/*` | Distinguish local parser formats from approved persisted/external-upload formats |
| Build/deploy/tests | `build.py`, `deployment/verify-output.cjs`, route manifests, QA scripts and `vercel.json` | Test old and additive routes; commit generated output with source in later authorized release |

These are recommendations only. No files in this table were modified by this inspection.

## 13. Proposed later-phase implementation order

1. **Phase 2 — reconcile baseline and design contracts.** Review the preserved resume draft; establish browser tests, canonical geography and institution identities, migration order, profile/college/application contracts and data-publication rules. Fix draft parser/preview issues within approved scope. Decide initial abroad country coverage and acceptable official sources.
2. **Phase 3 — verified India and abroad data foundation.** Import names/state rows as unverified seeds; reconcile the India/Abroad maps and current detail pages. Stage country-by-country official/accreditation/institution discovery, normalize programmes/costs/deadlines and attach field-level evidence and review states. Add only verified or explicitly labelled incomplete records. Do not claim exhaustive global coverage without measurable source coverage.
3. **Phase 4 — confirmed resume/student profile.** Harden PDF/DOCX extraction, provide editable structured personal/academic fields and missing-data indicators, and save only confirmed data with consent/RLS. Add a configurable AI extraction adapter only after provider/privacy configuration is approved; keep an honestly labelled rule-based fallback. Never guess absent marks, nationality, dates or qualifications.
4. **Phase 5 — evidence-based discovery/recommendations.** Add complete canonical state/UT filters and verified country filters, college/course details, eligibility checks and transparent ranking criteria. Distinguish eligible, ineligible and unknown; return fewer than ten when there are not ten supported options. Rankings must state source/year/category. Add account-owned shortlist and comparison limits from the brief.
5. **Phase 6 — drafts and reusable documents.** Add application models, course selection, consented document associations, versioned college-specific field maps, validation and editable application previews. Unsupported portal integrations produce clearly labelled prepared drafts and official links.
6. **Phase 7 — authorized submission adapters.** Integrate only supported, authorized providers. Require review and explicit confirmation for each final submission, record actual responses/references, prevent duplicate submission and label manual status updates separately. Never bypass CAPTCHA/OTP/MFA or automatically pay fees/store portal passwords.
7. **Phase 8 — tracking and grounded assistance.** Implement application history, verified-deadline notifications, owner-scoped dashboards and an assistant grounded in confirmed profiles and published evidence. Do not represent unavailable AI or submission services as completed work.
8. **Phase 9 — release QA and deployment approval.** Run full generation/preservation tests, browser parser and accessibility/responsive tests, RLS/role isolation tests, import completeness/provenance checks, supported-adapter failure/retry tests and existing service/tool regression checks. Publish only with the applicable authorization and maintain a rollback checkpoint.

## Stop point

Phase 1 inspection is complete. Only this new report and a separate local Git checkpoint were created. Existing draft application files, the current branch, HEAD and the real staging index were preserved. **Wait for explicit approval before Phase 2, data enrichment, new feature implementation, pushing or deployment.**
