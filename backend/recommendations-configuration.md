# Maintaining personalized recommendations

The existing route `/study-in-india/college-ai/recommendations` combines the authenticated, confirmed Phase 3 profile with published Phase 4 college/course records. It uses an explainable deterministic rules engine, not generative AI or an admission-probability model. No third-party model receives student profiles during recommendation generation, and no new provider key or dependency is required.

## Data boundaries

Initial course coverage remains limited. Only IIT Madras has sufficiently sourced course metadata in the Phase 4 seed. The two policies in `college-data/recommendation-rules.json` deliberately have `complete:false` and `current_cycle_verified:false`. The UG programme page is undated; the PG source describes 2026. Neither proves a current open admission cycle. Suitable academic/course matches can therefore appear only as **Additional Options / Potentially eligible**, with unresolved requirements. The system never promotes the remaining rank-only records into personalized recommendations or pads a list to ten.

For an institution to gain another policy, first import its verified course through the Phase 4 process. Then curate `india_course_recommendation_rules` with exact college/course/level keys, an official source and check date, explicit academic predicates and unresolved checks. `complete:true` means the complete applicable route criteria have been represented and reviewed, not merely that a minimum grade is known. `current_cycle_verified:true` requires a published admission year and non-expired `valid_until`. Recheck the source before asserting either. A working historical portal is not proof that applications are open.

Allowed predicate paths are academic qualification, year, percentage, CGPA and scale under the three Phase 3 academic levels. Personal identity, names, email, income, caste and other protected/personal identity information are not scoring fields. Missing CGPA scales are never converted. Qualification families can establish compatibility but unsupported families remain unknown rather than an invented rejection. A qualification/completion year is required for the relevant degree level; a completion year after the target admission year withholds the candidate for insufficient readiness evidence.

Run `python college-data/recommendation_checks.py` and all engine/API tests before applying reviewed rule updates. `qa/recommendation-rules-import.sql` is a local generated maintenance artifact, not a public importer. Use the existing privileged maintenance connection and keep secrets out of frontend code and Git. Normal builds validate the curated file and package its digest; they do not write to the remote database.

## Scoring and eligibility

The fixed total is 100 points; missing or unspecified signals earn zero, with no rescaling:

| Signal | Points |
| --- | ---: |
| Verified course name and level match | 25 |
| Explicit verified specialization match | 15 |
| Full verified-criteria eligibility / provisional compatibility | 25 / 8 |
| Requested state match | 10 |
| Sourced comparable tuition within budget | 15 |
| Advisory subject relevance: skills / projects / certifications | 5 / 3 / 2 |

Advisory keywords are app-defined subject signals, not published admission requirements. Ranking and placement numbers add no points. Marks are checked only against explicit sourced predicates; absent thresholds are not invented. Preferred state and specialization restrict results. Known comparable fees above budget are excluded; the optional strict-budget control also excludes unknown/incompatible fees. Fee basis, academic year and target admission year must be compatible before awarding budget points. No annualization or CGPA/percentage conversion is made.

Strong Match requires 80 points and full eligibility. Moderate Match requires 55 points and a verified current matching admission cycle. Other supported course/academic candidates are Additional Options. Ineligible and insufficient-information candidates are excluded from recommendations and can be reviewed in a separate evidence-gap disclosure. Scores are preference-fit points, never probabilities or guarantees.

## Private persistence and selection

`backend/recommendations.sql` adds the owner-only `college_recommendation_state` table and a public, curated `india_course_recommendation_rules` table. Active-session RLS and invoker RPCs protect private preferences and planning selections. Profile and preference revisions prevent stale saves, and API owner binding prevents cross-account writes. Student profile records remain separate and are not overwritten by preference editing.

Endpoints:

- `GET /api/college-recommendations`: verified owner only; uses saved profile and preferences, with a clear setup/empty state when insufficient.
- `PUT /api/college-recommendation-preferences`: saves validated preferences and regenerates from server-side source data.
- `PUT /api/college-application-selection`: saves at most ten distinct current recommended IDs. It does not submit applications.

Application selection is private and account-backed. The SQL helper/RLS guard reject more than ten IDs, duplicates and unpublished/nonexistent colleges even for direct authenticated writes. Recommendations use one best matching course per college. Previously saved choices no longer in the current recommendation set are flagged for review and are not presented as current matches.

Comparison is an in-page, sourced comparison of up to five current recommendations. Public shortlist data continues to use the existing device-local `ut-shortlist` module; no profile, recommendation reasons or scores are written to localStorage. Existing global shortlist/comparison routes remain intact.

Relevant checks: `npm run test:backend`, `python college-data/recommendation_checks.py`, and `npm run build`. `backend/recommendations.live-test.cjs` is for the existing synthetic QA accounts only and is excluded from deployment. It snapshots the synthetic profile in the ignored QA-fixture directory and provides `--restore`; it must never operate on real student accounts.
