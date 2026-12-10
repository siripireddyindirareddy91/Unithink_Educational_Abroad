# Phase 5 tools and assessments

The seven free tools, Happy Path and Dream to Degree are enhanced from their actual public HTML with the Phase 2/4 shared styles and the supplied Stitch tool references. Original algorithms, question banks, data, form fields and scripts are retained. No dummy results are used.

## Build and preview

Run `python build.py`, then `python preview.py` from the project root. Open the corresponding existing route on http://127.0.0.1:4173:

- /tools/career-assessment/
- /career-profile/
- /tools/college-predictor/
- /tools/admit-chance-predictor/
- /profile-evaluation/
- /tools/study-abroad-cost-calculator/
- /tools/education-loan-emi-calculator/
- /happy-path/
- /dream-to-degree/

The preview is local; the live website is unchanged. Original media/CSS remain remote dependencies. Public JS modules are bundled locally unchanged to support same-origin module imports. Static output does not include production authentication, lead delivery, email, PDF backend or payment endpoints.

## Implementation

`prepare.py` captures additive HTML hooks without rewriting inline JS or datasets. `tools.css` styles question cards, accessible progress, numeric forms, result panels, existing charts and career timelines. `tools.js` adds Previous/Next/View all navigation around the original 18 statements and nine Happy Path question groups. The final buttons still call the original scoring/result handlers; optional Happy Path questions remain optional. Required numeric values are validated in the UI; invalid results are hidden until corrected and report submissions are blocked while numeric inputs are invalid; the original formula code remains untouched.

No course-duration formula, cutoffs, university weights, pricing, data or separate research/project scoring was invented. Duration remains country-data driven; research/projects remain the original combined selector; study period/grace remain the original combined months input.

## Career Profile persistence

The original canonical key `ut-career-profile-v1`, bank version, random seed, answer IDs, timers, save/resume and consent rules are unchanged. The original script clears records it considers incompatible. The synchronous `profile-safety.js` captures an exact recovery copy before that script runs and before explicit restart actions, and on page exit. It writes only to `ut-cp-ui-backups-v1`; it never edits/removes the canonical key. Backup snapshots are deduplicated, never pruned automatically and capped at 256Ki characters to avoid exhausting storage needed by original answer saving. If storage is full/blocked/corrupt, the UI warns; the recovery download can also include the in-memory record loaded at page start and the current canonical record without requiring a successful backup write.

The recovery file contains private information. It downloads only on an explicit button click and is never uploaded. Keep it securely. There is no automatic restore/migration into a different question bank: that would require validating the original schema and IDs. A browser that refuses all storage cannot guarantee durable saves; download before closing in that case. Browser profiles/origins do not share localStorage automatically.

## Honest local behavior

The existing form guards block real enquiries/report sends off the production host. Career Profile retains its original local-engine behavior, with a prominent notice that production sign-in, access codes, guardian email and cross-device sync are unavailable. Local Full availability does not establish entitlement. Local report completion hides the original email/callback promise and explicitly states that delivery/contact are unconfirmed. Real production consent/auth logic and message handling are not replaced.

The Quick Profile was completed with synthetic test input named Preview test; Full mode was initialized on an isolated localhost origin to confirm all four areas. No real student data or credentials were used. The complete 75-minute timed assessment, production code redemption and authenticated sync still require staging QA.

## Tests

`python build.py` runs 81 tool preservation tests, eight recovery safety tests, and previous homepage/service/shared suites (160 total), plus JavaScript syntax checks. See ../PHASE_5_REPORT.md for per-tool valid/invalid/boundary browser checks. No dependencies installed.
