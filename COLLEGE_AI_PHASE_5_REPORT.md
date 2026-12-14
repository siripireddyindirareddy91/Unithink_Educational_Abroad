# College AI Phase 5 — Personalized College Recommendations

Date: 14 December 2026 (Asia/Calcutta)

## Implemented result

Connected `/study-in-india/college-ai/recommendations` to the confirmed Phase 3 student profile, the actual Phase 4 college database, source-backed course policies and private saved preferences. The existing website and routing architecture are retained. No separate application or dependencies were introduced. No deployment, GitHub push or Phase 6 work was performed.

The engine is deliberately **explainable and rule-based**, not generative AI. No model provider receives a student's profile during recommendation generation. It recommends up to ten distinct colleges, selecting the best supported matching course per college. It does not fabricate extra matches when data is sparse.

**Current production-data limitation:** only IIT Madras has verified course/eligibility detail in the Phase 4 seed. Its present rules are incomplete and do not verify a current admission cycle. The actual tested PG profile therefore receives one **Additional Option / Potentially eligible** research candidate, not a Strong Match or admission guarantee. The other 99 rank-only/insufficiently enriched institutions are not turned into invented personalized matches. Other profiles/preferences legitimately receive zero results.

## Inputs and evidence

The server reads the authenticated owner's saved profile; browser-supplied academic profiles, scores and rules are ignored. The Phase 3 profile shape is validated again before generation.

Analysis covers qualification/completion readiness, available 10th and 12th marks, undergraduate qualification, percentage/CGPA and explicit scale, graduation year, skills, projects, certifications, and explicit course/specialization/state/budget preferences. Academic fields affect eligibility only where a sourced rule defines an applicable predicate. In the present real policy seed, numeric grade cutoffs are not known, so no 10th/12th/UG cutoff or grade-quality bonus is invented. A profile audit explains supplied/missing fields and their limited use.

Relevant qualification and completion year must be supplied. A completion year after the chosen admission year withholds the candidate for insufficient readiness evidence. Incompatible or missing CGPA scales remain unknown; no percentage/CGPA conversion is performed. Unsupported qualification families are unknown rather than automatically rejected, since alternate qualifying degrees may exist.

Course and degree level must match verified programme data. Explicit state and specialization choices restrict matches. Budget comparisons require the same tuition basis and compatible fee/admission year. Known fees above budget are excluded; strict-budget mode also excludes missing/incompatible fee evidence. Fees are not annualized or extrapolated. Skills/projects/certifications are optional app-defined subject-relevance signals, not published admission requirements.

## Eligibility outcomes

| Status | Meaning / presentation |
| --- | --- |
| Eligible based on verified published criteria | Every represented applicable criterion passes, the complete rule set is explicitly verified, no mandatory checks are missing, and the matching admission cycle is verified and not expired. Student declarations themselves are not independently verified. |
| Potentially eligible | Academic/course compatibility is supported, but listed exam, programme, fee or admission-cycle checks remain unresolved. |
| Not eligible based on available criteria | A supported explicit criterion fails. Excluded from recommendations; the reason is available in the evidence-gap disclosure. This is not a final institutional decision. |
| Insufficient information | Missing readiness data, unknown scale/qualification, no useful verified predicates or unsupported fields prevent a defensible match. Excluded, with evidence gaps rather than dummy results. |

The two real policies in `college-data/recommendation-rules.json` have `complete:false`, `current_cycle_verified:false` and no asserted live validity deadline. The UG source page is undated; the PG source describes the 2026 cycle. A requested 2027 cycle is explicitly unresolved. Both policies therefore prevent real Strong/Moderate claims until better evidence is curated. No fake exam results, cutoff, active application status or fully eligible student was created.

## Transparent scoring

Scores are **preference-fit points out of a fixed 100**, never admission probabilities. Missing/unspecified information earns zero and is not rescaled.

| Component | Maximum / rule |
| --- | ---: |
| Verified course + degree level | 25 |
| Explicit verified specialization | 15 |
| Full eligibility / provisional compatibility | 25 / 8 |
| Explicit preferred state | 10 |
| Verified comparable fee within budget | 15 |
| Advisory subject relevance | 10: skills 5, projects 3, certifications 2 |

Strong Match requires at least 80 points and full evidence-backed eligibility. Moderate Match requires at least 55 points and a verified non-expired matching admission cycle. Other supported candidates are Additional Options. A high point total cannot override unknown/expired eligibility or a wrong admission cycle. Rankings, placements, names, contact information and personal/protected identity fields add no points. Unsupported identity predicates are rejected.

Each result shows the point breakdown, reasons, matched course, eligibility status/checks, unresolved requirements, fees/source/year, dated placement cohort/source, official application information where verified, and NIRF category/year/source where available. Placement cohorts retain their programme scope: an institution's UG data is not represented as a PG placement promise. Historical portals are information links, not evidence that applications are open.

## Student workflow

- View details and source evidence.
- Update degree/course/specialization, state, budget basis/year, strictness and target admission year, then save and regenerate.
- Shortlist public college information through the existing browser-local shortlist module. No private profile, score or recommendation reason is stored in localStorage.
- Compare up to ten current supported recommendations in an accessible scrolling table with location, course, eligibility, missing checks, fees, placement cohort, ranking, portal information and score.
- Select at most ten distinct colleges for **application planning**, save privately and reload them. No college application is submitted, reserved or fabricated.

Previously saved choices outside the regenerated supported result set are flagged for review and not displayed as current matches. Preference/profile revisions and owner binding prevent stale or cross-account saves. Pending requests disable related editing/actions. Unsaved edits warn on navigation and cannot be silently replaced through Reload without explicit permission. An account switch locks the workspace until cleared.

## Backend and database

Applied additive migration `college_recommendations_phase5` to the existing Unithink Supabase project. Existing student profiles, college data, authentication, forms, payments, assessments and portals were not replaced.

- `college_recommendation_state`: owner-only preferences, selected IDs, revision and timestamp; active-session RLS.
- `india_course_recommendation_rules`: published curated course policies, public factual sources, read-only for ordinary visitors/users.
- `save_recommendation_state`: SECURITY INVOKER RPC, empty search path, confirmed-profile revision check under a row lock and conditional state revision update.
- `valid_recommendation_selection`: rejects more than ten IDs, duplicates, nulls and unpublished/nonexistent colleges. The table constraint and RLS guard also protect direct authenticated writes.

Endpoints:

- `GET /api/college-recommendations`: authenticated owner; reads current confirmed profile, preferences and public catalogue/rules, then computes results server-side. Missing profile/preferences produce a clear setup/empty state.
- `PUT /api/college-recommendation-preferences`: validates, saves and regenerates; ignores any supplied academic profile or scores.
- `PUT /api/college-application-selection`: re-evaluates current supported results before saving up to ten selected IDs; explicitly reports that no application was submitted.

Public college/rule reads use the existing publishable transport; private state/profile reads use the verified user's token. Catalogue/rule pagination is bounded and fails clearly if unsupported size limits are exceeded, rather than silently padding or pretending a complete search. Responses retain the existing no-store, origin and session protections. No keys, credentials or private records were embedded in static output.

## Tests

- Combined existing and new Node suite: **107 passed, 0 failed**, none skipped/cancelled. Covers original backend/payment/authentication, resume, portal/shared controls plus the recommendation engine/API.
- Engine tests cover complete synthetic verified-criteria Strong Match, provisional Moderate, expired/current-unknown Additional Options, ineligible and insufficient withholding, missing/unconfirmed/future-degree profiles, 10th/12th predicates, explicit CGPA scales, course/state/specialization filters, budget basis/year/zero/unknown boundaries, identity invariance, unsupported identity rules, one course per college and ten-result cap. Synthetic institution/rule fixtures are test-only, never imported as real college data.
- API tests cover authenticated ownership, server-side profile use, preference save/regeneration, stale and cross-account writes, current-result-only selections, duplicate/eleven/unknown IDs, clear planning state, absent configuration and no fake application success.
- Live tests with the existing two synthetic QA accounts passed real-profile/course integration, one provisional IIT Madras research option, unsupported MBA/state/strict-budget/incomplete-profile exclusions, no invented numeric grade cutoff, selection save/clear, anonymous denial and direct cross-account REST read denial.
- The temporary synthetic student profile was restored to its original values after testing; QA planning choices were cleared. No real student account was modified. The ignored QA snapshot contains only synthetic profile data and is excluded from deployment.
- Database checks confirmed ten published IDs are valid; eleven, duplicate and unknown IDs are rejected; private state RLS is enabled; anonymous state read/save privileges are absent. Supabase advisor found no new table/function issues; the pre-existing leaked-password-protection Auth warning remains unchanged.
- Browser checks passed supported provisional result details and source links, score breakdown, empty Strong/Moderate categories, comparison, public shortlist save/remove, private planning save and reload, clearing the planning test selection, and regeneration to zero when changing state.
- No horizontal overflow at CSS widths 360, 390, 430, 768, 1024, 1280, 1440 and 1920; no normal-workflow browser console errors observed. Viewport overrides were reset.
- Offline curated-policy validation checks actual course keys, official source/check date, supported academic-only paths and validity/completeness flags. Current seed: two policies, zero complete/current-cycle claims.
- Full existing build (`python build.py`, the existing `npm run build` implementation): **PASSED, exit 0**. Original 717-route preservation, backend/profile/catalogue/recommendation tests, shared assets/SEO/module checks, resume/parser tests, composition/folio tests, six import checks, curated-policy checks, all 11 dashboard checks and final output verification passed. The output verifier was rerun successfully. No test was disabled.
- Final packaged-output smoke test against the restarted latest backend returned zero recommendations for the restored incomplete synthetic profile, with an explicit qualification/year evidence-gap explanation, zero fabricated cards, unique runtime IDs and no console errors.
- The local QA preview remains available at `http://127.0.0.1:4183/` for review; it is not a production deployment.

## Files added

- `backend/recommendation-engine.cjs`
- `backend/recommendation-engine.test.cjs`
- `backend/recommendations.cjs`
- `backend/recommendations.test.cjs`
- `backend/recommendations.live-test.cjs` (synthetic QA helper, deployment-excluded)
- `backend/recommendations.sql`
- `backend/recommendations-configuration.md`
- `college-data/recommendation-rules.json`
- `college-data/recommendation_checks.py`
- `college-ai/recommendations/page.html`
- `college-ai/recommendations/client.mjs`
- `college-ai/recommendations/styles.css`
- `qa/recommendations-build.json`
- `qa/college-ai-phase5-browser.json`
- `COLLEGE_AI_PHASE_5_REPORT.md`

## Existing files modified / generated

- `backend/server.cjs`: additive recommendation route delegation.
- `college-ai/prepare.py`: existing recommendation route, overview availability copy and scoped asset packaging.
- `college-ai/checks.py`: accurate shared availability notice.
- `college-ai/README.md`, `college-data/README.md`: maintenance references.
- `build.py`: new engine/API tests, policy curation and client syntax checks.
- `vercel.json`: new regression suites in existing release verification command.
- `deployment/verify-output.cjs`: policy hash, workspace asset and ten-college-limit verification.
- `.gitignore`, `.vercelignore`: local rule-import SQL and live-test deployment exclusions.
- Generated `dist/college-ai/recommendations/{client.mjs,styles.css}`, recommendation route/overview, updated availability notices on the 11 dashboard pages, and `qa/college-ai-build.json` hashes. Existing original route scripts remain protected by build preservation checks.

The generated SQL and test/build logs are ignored local artifacts. Existing uncommitted Phase 1–4 work remains in the working tree; no reset, deletion, commit or push was performed.

## Remaining evidence work and phase boundary

The architecture and workflow are implemented, but broad personalized coverage depends on verified course/route data for more institutions. Add complete current-cycle criteria, programme-specific exam matrices, fee periods and maintained sources before claiming full eligibility or stronger categories. Do not use ranking alone, generic assumed cutoffs, an LLM guess or a missing CGPA scale to fill these gaps. New policies must be curated and pass the offline checks documented in `backend/recommendations-configuration.md`.

No external application submission, new application backend, payment, deployment or Phase 6 work is included. Stop after Phase 5.

Reference criteria reviewed: [IIT Madras PG admission information](https://mtechadm.iitm.ac.in/), [IIT Madras UG programme information](https://www.iitm.ac.in/academics/study-at-iitm/undergraduate-programmes), [Supabase RLS](https://supabase.com/docs/guides/database/postgres/row-level-security).
