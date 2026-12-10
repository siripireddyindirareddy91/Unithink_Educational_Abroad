# Phase 5 tools and assessment report

10 December 2026. Local review implementation using the actual public pages and supplied Stitch references. The deployed site has not been changed. Original assessment/calculation/prediction scripts and datasets remain intact; no dummy results or mock authentication were introduced.

## Career Assessment

Route: /tools/career-assessment. All 18 original statements/options and scoring retained. Added question cards, accessible answered-count/progress, Previous/Next, View all and validation around the original result button. Original retake/report CTA retained.

- Valid: Investigator statements at 3 and other statements at 1 produced Investigator 100%, other types 33%, with the original Investigator-first narrative.
- Invalid: Next without an answer displayed a choice-required error and stayed on the current question.
- Boundaries: all zero answers produced the original quiet-across-the-board narrative; all maximum answers produced the original broad/balanced narrative. Retake reset the question navigation.

## Career Profile

Route: /career-profile. Original Interests, Personality, Values and Aptitude, bank version, seed, answer IDs, consent, access code, timers and save/sync behavior retained. Improved onboarding/form/question styling, feedback semantics, and added a separate recovery-copy/export layer.

- Valid: completed all 20 Quick-profile pages through the original engine using synthetic Preview test input. Original report rendered; no report was sent. Full initialization on a separate localhost origin showed all four original areas, including Aptitude.
- Invalid: empty name rejected; school-age start required guardian details; malformed guardian email was invalid; Next on an unanswered assessment page displayed the original completeness warning.
- Boundaries: school9 and school11 stages required guardian email; college stage hid guardian fields and removed their required flag. Quick/Full variants retained their original area differences.
- Persistence: a fresh document restored all seven checked answers on the first page; previous/next retained them. Writing from a second document triggered the original other-tab warning. Completed Quick report also survived a new load. Recovery export was prepared successfully from saved test answers.
- Safety: eight isolated storage tests cover exact/raw backups, incompatible-bank recovery after original-key removal, deduplication/version retention, malformed JSON, quota failure, corrupt backup index, empty storage, and a bounded backup budget without pruning older copies or writing the canonical key.

The original completed-report screen contains an email/callback promise even when running the local engine. Only off-production, that promise is hidden and a local-only notice explicitly states no email or contact has been confirmed. Production messaging and handlers are unchanged.

Production Clerk sign-in, valid/invalid real access-code redemption, guardian verification emails, authenticated cross-device merges, blocked-storage browser scenarios and full timed-Aptitude completion remain unverified. No sign-in or paid entitlement was simulated. The 75-minute timed assessment was not accelerated or bypassed. Incompatible old banks are preserved for recovery, not automatically migrated into new question IDs. A browser that refuses all durable writes cannot guarantee persistence; the UI supports download of the loaded/current data before closing.

## College Predictor

Route: /tools/college-predictor. Exam/category/rank fields, original ordered results, historical cutoff/year/quota, shortlist controls, category labels and disclaimer preserved and restyled.

- Valid: original default JEE Main/general rank 1,500 produced the existing Target/Likely results.
- Invalid: rank 0 was rejected by the existing minimum; invalid results are now hidden with an accessible explanation.
- Boundaries: for the original NIT Tiruchirappalli CSE closing rank 1,700, ranks 1,360 / 1,361 / 1,700 / 2,210 / 2,211 switched that programme through Likely / Target / Target / Reach / excluded. Other programme results retained the original cutoff ordering.
- Empty states: very large rank produced the original no-nearby-programme message; missing PwD cutoff data produced the original still-adding-data message. No cutoff data or artificial maximum rank was added.

## Admit Chance Predictor

Route: /tools/admit-chance-predictor. CGPA, IELTS, experience, backlogs, combined research/projects selector, course filter, categories and original advice retained. Invalid numeric inputs suppress the result presentation without rewriting the score function.

- Valid: defaults CGPA 8 / IELTS 7 / no experience or backlogs produced the original Target/Reach/Unlikely mix.
- Invalid: CGPA 10.01 exceeded the original maximum and hid results with validation feedback.
- Boundaries: CGPA 10 / IELTS 9 / work 20 / strong projects yielded original Likely classifications. CGPA 4 / IELTS 4 / work 0 / backlogs 30 / no extras yielded original Unlikely classifications and IELTS-minimum explanations. Existing saturation/penalty weights are untouched.

Research and projects remain a combined original input; separate scoring was not invented.

## Free Profile Evaluation

Route: /profile-evaluation. Original student/academic/test/budget/message fields, consent, submission script and one-working-day text retained and styled.

- Valid: syntactically valid dummy name/email/phone and consent passed native validation; local submission was intercepted and focused the live-form notice. Original delivery status stayed empty, so no false confirmation was shown.
- Invalid: missing name, malformed email and short phone were invalid.
- Boundaries: original education length 120 and message length 800 were accepted at their exact limits. Original budget options and field limits unchanged.

No counsellor delivery or real one-working-day response test was performed.

## Study Abroad Cost Calculator

Route: /tools/study-abroad-cost-calculator. Country, tuition/lifestyle sliders, scholarship, original duration/currency assumptions, comparison bars, total/per-year breakdown and report CTA retained. A mobile screenshot found inherited dark text on the new navy summary; all nested summary labels/values were corrected for contrast.

- Valid: original Germany defaults displayed INR 26.0 lakh total for two years.
- Invalid: negative scholarship failed its original minimum and hid the result.
- Boundaries: Germany sliders at minimum displayed INR 20.9 lakh; both at maximum INR 32.3 lakh; INR 40 lakh scholarship floored the displayed total to INR 0.0 lakh. Independent arithmetic cross-checks matched the observed minimum/maximum figures.

Course length remains read from the original country data rather than a new duration formula. Source data includes unverified/indicative records; all existing disclaimers remain. No current tuition/exchange-rate accuracy claim is made.

## Education Loan EMI Calculator

Route: /tools/education-loan-emi-calculator. Original amount/rate/repayment/study-grace controls, interest-payment toggle, EMI, principal/interest visual and disclaimer retained and restyled.

- Valid: INR 30 lakh, 10.5%, 10 years, 30 months moratorium, interest added to loan displayed monthly EMI INR 51,107.
- Invalid: amount 0 failed the original minimum and hid results.
- Boundaries: INR 1 lakh / 4% / 3 years / 0 moratorium displayed INR 2,952 monthly. INR 200 lakh / 20% / 15 years / 72 months displayed INR 7,72,770 monthly when interest capitalizes. Paying study interest instead displayed INR 3,51,259 monthly plus the original study-interest amount. Independent amortization cross-checks matched all four observed EMI figures.

Study period and grace remain the original combined months input. The original 4% minimum remains; zero-interest UI support was not invented.

## Happy Path Quiz

Route: /happy-path. Original six scored statements plus three optional context questions retained. Added question navigation, View all, answered progress, error semantics and responsive result cards. Optional answers remain optional.

- Valid: investigator/helper interests with Class 11–12 / India / lowest budget produced the original Investigator + Helper result, entrance-exam next step and three career recommendations.
- Invalid: Next with a scored statement blank was blocked.
- Boundaries: all minimum and all maximum scored answers retained the original stable Builder + Investigator tie outcome. No new tie-breaking, weighting or recommendation content was introduced.

## Dream to Degree

Route: /dream-to-degree. Original eight careers, subject/exam/degree information, future journey/timeline, guidance and CTA links retained. Added keyboard left/right tab navigation and responsive timeline cards.

- Valid: Engineer selection showed the original engineer pathway.
- Invalid identifier: an unrecognized hash on the existing document retained its prior valid career state without a fabricated pathway.
- Boundaries: ArrowLeft on the first career wrapped to the last Chartered Accountant career. Original selection/hash behavior retained.

## Build and preservation

`python build.py` prepares/packages the nine existing route paths and runs all suites: 81 tool preservation checks + 8 recovery checks + 10 homepage checks + 54 service checks + 7 shared-component checks = 160 passed. JavaScript syntax checks passed. Public tool-module files are copied unchanged; overlapping module filenames must match prior bytes or the build stops.

Preservation checks compare all visible static content, form fields/attributes, actions, link destinations, images/alt text, sections, IDs, inline script/data bodies and module destinations. Added required-number validation and transient view/status/navigation hooks operate in a separate UI layer; original calculation/scoring code is unchanged.

## Responsive and browser verification

All nine pages measured at actual CSS widths 360, 768, 1280 and 1440px: 36 page/viewport combinations without page-level horizontal overflow. Initial measurements on a background tab did not honor the override and were discarded; the final pass used the visible tab and read innerWidth for every measurement. Host pixel ratio 1.25 was compensated, then the override reset. Screenshots reviewed mobile cost/calculator and profile/assessment states; this is not an exhaustive pixel comparison of every result state.

No console errors were captured in the checked calculator session. Native browser validation, real engine outputs, local form guards, category thresholds, consent boundaries, recovery export and original multi-tab protection were exercised. No production enquiries, emails, payments or API-backed authentication were performed.

## Remaining verification and integration

- This is an enhancement of captured public rendered pages, not the missing original source-framework build. The live website remains unchanged; original CSS/media and production APIs are dependencies.
- Full timed Aptitude and valid/invalid production access-code/login scenarios require a controlled authenticated environment. Do not report them as tested.
- Actual report delivery, one-working-day response, guardian email and cloud progress reconciliation remain unverified. No missing integration is represented as connected.
- Recovery is best-effort when browser storage fails; prior copies are never automatically pruned, and no old-bank answers are silently restored into a new schema. Production storage/privacy/retention review is still required for rollout.
- Static numeric boundary tests exercise the stated original ranges; they are not a statistical validation of prediction accuracy or a new financial/educational recommendation.

## Files changed

Added tool-pages/pages.json, prepare.py, tools.css, tools.js, profile-safety.js, profile-safety.test.cjs, checks.py, README.md and nine generated source HTML pages; captured public HTML/modules under references/tools/; updated build.py and generated dist/ route/assets; updated backend/implementation notes; added this report. No dependencies installed and no original business module edited. Preview instructions are in tool-pages/README.md.


## Final UI checks

Dark calculator summary descendants now inherit white text on academic navy; this fixes the low-contrast inherited styles found during mobile inspection. Numeric report-request forms also check the calculator's native validity before allowing original report handlers; valid backend payloads are unchanged. Recovery export can include the initial in-memory raw record if original version handling removed it and persistent backup storage failed. No canonical key writes or automatic schema migrations were introduced.


## Final packaged-output check

All nine local routes and three new UI assets returned HTTP 200. Nine captured original tool modules matched the built copies byte-for-byte. Final browser computed-style checks confirmed white total/label text on the #1E3A5F cost panel; the original total remained INR 26.0 lakh. The final Career Assessment view contains all 18 statements and starts at Question 1 of 18 with zero answers. The temporary viewport override was reset. The QA server is stopped after verification; restart it using the README command.
