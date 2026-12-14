# College AI Phase 4 — Indian College Database and State-wise Discovery

Date: 14 December 2026 (Asia/Calcutta)

## Outcome and scope

Implemented a structured, database-backed India college catalogue within the existing Unithink College AI Engine. The existing `/study-in-india/college-ai/states` route now retrieves official-source records through the real Node API and Supabase database, with all 28 states and 8 union territories selectable. No separate website, new framework or dependency installation was introduced. Existing routes, personal profiles, authentication, documents, payments, resume matching and the India/abroad directory were retained.

The state page displays up to five matches. Ranked mode uses one explicit NIRF category and year and preserves the published national ranks; it does not invent a state ranking. Directory mode sorts verified records alphabetically and is explicitly not a recommendation. Selecting a region with fewer verified matches shows fewer, including zero. No missing college, rank, fee, website, course, approval or placement statistic was generated.

The current reviewed import is **100 NIRF Engineering 2025 top-100 records across 25 regions**, with a canonical registry supporting all 36 regions. This is not a complete Indian college database or a claim that 2025 is the latest ranking. The remaining 11 regions have no verified records in this import and show an honest empty state.

## Data quality and initial enrichment

The authoritative identity, city/state and rank source is section 9.10 of the [official NIRF 2025 report](https://www.nirfindia.org/nirfpdfcdn/2025/pdf/Report/IR2025_Report.pdf). The direct NIRF page/PDF download returned HTTP 403; the official report was readable through the research tool. `college-data/sources/nirf-2025-engineering-excerpt.html` is labelled as a factual table excerpt, not a pretend original downloaded PDF. The importer reproduces all 100 rows and preserves both institutions ranked 67 rather than inventing a rank 68.

Every imported identity/rank has source URL, category, ranking year and source check date. `checked_on=2026-12-14` means the historical source was checked then; it does not change a 2025 ranking into a 2026 result.

Detailed enrichment is limited and explicit:

- IIT Madras: sourced government status; official website; M.Tech 2026 admission information; B.Tech and M.Tech programme/eligibility/exam evidence; a verified PG specialization; historical B.Tech base tuition of ₹100,000 per semester for academic year 2025–26, with exclusions/concession caveats; institution-reported UG four-year placement cohort for 2024–25 with 631 placed from 781 graduates and median annual salary ₹1,778,000, sourced to its NIRF 2026 **submission**, not a 2026 ranking.
- VIT: sourced private status, official website and its historical 2021 NAAC A++ award reported in the 2024–25 annual report. Current accreditation validity/renewal is explicitly unverified.
- Other records: unknown ownership, websites, admission links, courses, fees, eligibility, accreditation and placements remain unknown. Ownership is not guessed from institute names. At present 98 records therefore have unknown ownership and most detailed filters yield a small subset.

Field-level source links and check dates accompany claims. Historical fee periods, placement cohorts and accreditation award years are separate from verification dates. An official admission information page is not labelled as an open application cycle. NIRF rank is explicitly separate from accreditation, UGC recognition, AICTE approval or admission eligibility. No approval claim was imported without regulator evidence; such additional enrichment remains future curation work.

## Database and access model

Applied three additive maintenance steps to the existing Unithink Supabase project:

1. `india_college_discovery_phase4` — tables, indexes, RLS and public read RPCs.
2. `india_college_import_preservation_phase4` — preservation of enrichment/withdrawals and empty metadata lists.
3. `india_unranked_college_import_phase4` — verified records may omit a ranking without fabricating one.

`backend/india-colleges.sql` represents the final fresh-setup schema. `backend/india-colleges-maintenance.sql` contains final replacement import/metadata functions for an existing catalogue. Supabase CLI is not installed; existing connected database tools were used. No new Supabase project or paid service was created.

Tables:

- `india_regions`: canonical ID, display name and state/UT kind.
- `india_colleges`: stable ID, source name, canonical region, city, ownership, optional official website/admission URL, structured course/specialization/fee/eligibility/exam records, accreditation and placement evidence, source map, check date and publication state.
- `india_college_rankings`: institution ID, category, year, numeric rank and source. Multiple historical editions/categories can coexist.

All three tables have RLS enabled. Anonymous/authenticated readers can see only published factual records; write privileges are not granted. The import RPC is privileged-maintenance-only. All new functions are SECURITY INVOKER with an empty search path. Existing private student, enquiry, assessment, document, payment and role tables were not changed.

Public read requests use the publishable anonymous backend transport, independent of stale login cookies, and never query private student records. No database secret is sent to the frontend.

## API and filters

- `GET /api/india-colleges/meta`: 36-region registry, current coverage, verified cities, course/degree choices, specializations, ranking editions and fee years.
- `GET /api/india-colleges`: validated state/UT, Government/Private/unknown ownership, city, UG/PG, course, specialization, maximum tuition, fee basis/year, ranking category/year and ranked/directory mode. Responses are capped at five; optional offset supports later pagination.
- Writes to these routes return 405. Invalid/repeated/unsupported filters return 400. Missing/unavailable services and malformed responses produce honest errors, not static/sample fallback colleges.

SQL applies course, specialization, degree and fee filters to the **same programme object**. A PG search cannot match an unrelated UG fee. Unknown information stays visible without detailed filters; it is excluded when it cannot substantiate an active filter. Fee amounts use rupees and an explicit semester/annual/total tuition basis. No annualization, concession estimate or total-cost guess is made.

The frontend includes loading, empty and retry/error states; cancels superseded requests; uses a timeout; displays provenance and unknown fields; and reuses the existing browser-local shortlist contract. Newly saved catalogue items link back to their filtered state discovery. The existing comparison view still explains when an item is outside its legacy directory projection; no unsupported comparison fields were invented.

## Import maintenance

`college-data/import_nirf.py` validates reviewed Name/City/State/Rank tables and optional sourced enrichment. It rejects unmapped states, duplicate identities, unsupported source domains, credentials in source URLs, missing claim evidence and invalid fee/rank information. It normalizes explicit source aliases such as Pondicherry to Puducherry. It does not guess an ambiguous old spreadsheet location such as Jammu into the canonical registry.

`college-data/import_records.py` validates structured, reviewed records from other official sources, including unranked institutions with `ranking:null`. It emits SQL for privileged review/application; it does not execute a remote import or accept a service key in a browser. Official domain approval alone is not proof of a claim; human source review remains required.

Imports upsert stable IDs and ranking category/year without deleting older editions. Unknown/empty incoming enrichment preserves existing verified fields; unpublished records stay unpublished. Non-empty rich arrays replace their prior reviewed array, so maintainers must provide the complete intended list. Explicit claim removal or republication needs an audited maintenance edit. Name changes require ID/alias review to prevent duplicates across editions.

Complete commands and safeguards are in [college-data/README.md](../college-data/README.md). Regular website builds validate the import offline and do not mutate the remote database or update verification dates automatically.

## Coverage by region

Counts are imported source records, not all colleges in that region. Every region is selectable even when the count is zero.

| Region | Kind | Verified imported records |
| --- | --- | ---: |
| Andaman and Nicobar Islands | Union territory | 0 |
| Andhra Pradesh | State | 4 |
| Arunachal Pradesh | State | 0 |
| Assam | State | 2 |
| Bihar | State | 2 |
| Chandigarh | Union territory | 1 |
| Chhattisgarh | State | 2 |
| Dadra and Nagar Haveli and Daman and Diu | Union territory | 0 |
| Delhi | Union territory | 6 |
| Goa | State | 0 |
| Gujarat | State | 3 |
| Haryana | State | 1 |
| Himachal Pradesh | State | 2 |
| Jammu and Kashmir | Union territory | 2 |
| Jharkhand | State | 3 |
| Karnataka | State | 7 |
| Kerala | State | 3 |
| Ladakh | Union territory | 0 |
| Lakshadweep | Union territory | 0 |
| Madhya Pradesh | State | 3 |
| Maharashtra | State | 6 |
| Manipur | State | 0 |
| Meghalaya | State | 1 |
| Mizoram | State | 0 |
| Nagaland | State | 0 |
| Odisha | State | 5 |
| Puducherry | Union territory | 1 |
| Punjab | State | 7 |
| Rajasthan | State | 5 |
| Sikkim | State | 0 |
| Tamil Nadu | State | 14 |
| Telangana | State | 6 |
| Tripura | State | 0 |
| Uttar Pradesh | State | 7 |
| Uttarakhand | State | 3 |
| West Bengal | State | 4 |

## Added and modified files

Added:

- `college-data/regions.json`
- `college-data/colleges.json`
- `college-data/enrichment.json`
- `college-data/sources/nirf-2025-engineering-excerpt.html`
- `college-data/import_nirf.py`
- `college-data/import_records.py`
- `college-data/checks.py`
- `college-data/README.md`
- `backend/india-colleges.sql`
- `backend/india-colleges-maintenance.sql`
- `backend/india-colleges.cjs`
- `backend/india-colleges.test.cjs`
- `backend/india-colleges.live-test.cjs` (read-only QA helper, deployment-excluded)
- `college-ai/india/page.html`
- `college-ai/india/client.mjs`
- `college-ai/india/styles.css`

Modified existing sources/configuration:

- `backend/server.cjs` — additive public discovery route delegation.
- `college-ai/prepare.py` — state interface, matching overview text, verified India link from Explore, asset packaging; original entry scripts preserved.
- `college-ai/README.md` — Phase 4 maintenance reference.
- `build.py` — new backend tests, import checks and client syntax check before packaging.
- `package.json` — `test:college-data`; existing backend test wildcard includes new tests.
- `vercel.json` — new backend regression suite in existing release verification command.
- `deployment/verify-output.cjs` — import-source digests, 36-region manifest and state UI asset checks.
- `.gitignore`, `.vercelignore` — exclude generated local import SQL; exclude live helper from deployment.

Generated:

- `dist/college-ai/india/{client.mjs,styles.css}`.
- `dist/study-in-india/college-ai/states/index.html`, dashboard overview and Explore route; the route manifest records hashes for all 11 dashboard pages.
- `qa/college-data-build.json`, `qa/college-ai-build.json`, routine existing build manifests and `qa/college-ai-phase4-browser.json`.
- This `COLLEGE_AI_PHASE_4_REPORT.md`.

Local ignored QA artifacts: import SQL and build/test logs. No credentials were printed, committed or added to public assets. Existing pending Phase 1–3 and website changes remain in the working tree; no reset, deletion, Git commit or push was performed.

## Tests and verification

- Combined Node suites: **92 passed, 0 failed**, none skipped/cancelled, including existing authentication/payment/profile/resume/portal/shared-component tests and five new catalogue API/filter tests.
- Offline data/import suite: **6 passed**, including all 36 region definitions, exact source reproduction, tied ranks, explicit missing information, alias mapping, missing provenance rejection, unsafe URL rejection, SQL literal escaping and optional unranked records. An initial test exposed Windows default-encoding differences; explicit UTF-8 reads corrected the test/import handling. No test was disabled.
- Live read-only API tests passed for all 36 region filters, the five-result cap, exact Tamil Nadu ranks 1/9/14/16/20, zero-record regions, Government/Private, UG/PG, city, course, specialization, fee boundary/year/basis, same-programme filtering and alphabetical directory order.
- Rolled-back database tests passed idempotent upsert, preservation of existing enrichment, unpublished-row RLS exclusion, optional unranked insertion without a manufactured rank, and retention of withdrawal status. A transaction-only synthetic unranked draft was rolled back; no fake institution remains in the catalogue. Final count: 100.
- Verified RLS enabled on all three tables, no anonymous INSERT, no authenticated UPDATE and no anonymous import RPC permission. Supabase security advisor reported no new table/function findings; the existing Auth leaked-password-protection warning remains unchanged.
- Browser tests passed live state retrieval, five Tamil Nadu records, sourced detail disclosure, Private filtering, missing-fee exclusion, Ladakh empty state, Assam two-record/fewer-than-five state, reset, and a separate synthetic HTTP 503 error/retry view with zero substituted records.
- No horizontal overflow at CSS widths 360, 390, 430, 768, 1024, 1280, 1440 and 1920. No normal-workflow browser console errors observed.
- `git diff --check` passed for the modified tracked source/configuration files. No existing lint command is defined.
- Full existing build (`python build.py`, the existing `npm run build` implementation): **PASSED, exit 0**. Original 717-route preservation, shared assets/SEO/scripts, backend/profile/catalogue tests, resume/parser tests, composition/folio checks, six data-import checks, dashboard checks and final deployment-output verification passed. The output verifier was rerun successfully. All existing tests remain enabled.
- Final packaged-output browser smoke test confirmed 36 region options, five Tamil Nadu results, field-specific source links, unique element IDs and working shortlist save/remove. The temporary QA shortlist change was removed. No normal-workflow console errors were observed. Local test servers were stopped after verification.

## Remaining data work and phase boundary

The system works against the actual backend, but enrichment is not exhaustive. Add other ranking categories/years and official UGC/AICTE/institution records through reviewed imports; expand course/fee/accreditation/placement coverage without converting unknowns into invented values. Refresh historical facts only after checking updated official evidence. NIRF ranking, programme eligibility and recommendation quality are different concepts.

No automatic admission submission, new AI recommendation algorithm, scraping bypass, deployment, GitHub push or Phase 5 work was performed. Stop after Phase 4.
