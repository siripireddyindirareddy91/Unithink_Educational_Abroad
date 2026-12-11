# Remaining-page layout release — 11 December 2026

This release extends the supplied Stitch homepage direction into the remaining captured pages. It changes page structures as well as styles. Existing homepage, India and Abroad compositions remain; 42 other purpose-specific compositions bring the total to 45 route families across 717 existing routes. Detail pages use their own existing headings to generate a native contents outline. The full inventory is `page-folios.json`.

## Layout changes

- Career Clarity: consultation cover, proof strip and organised counselling dossier.
- Research mentorship: split introduction/deliverables board and process layout.
- Pricing: native package-navigation rail and comparison cards; original prices/inclusions retained.
- Seven tools: distinct assessment stages, profile access panel, college-result ledger, admission cockpit, profile-evaluation form, cost ledger and EMI workspace. Original controls and result nodes stay intact.
- Happy Path and Dream to Degree: journey rail alongside the existing interactive quiz/story.
- Parents and planning: guidance dossiers and step-based reading layouts.
- Guides and Journal: lead article and editorial collections; article pages receive contextual contents outlines.
- Team, stories and gallery: founder/roster, varied story cards and framed image collection respectively. Existing photos and testimony retained.
- Country pages, destination guides, university details and India city/state/institution pages: identity covers, contextual outlines and organised related information.
- Login, student/partner dashboards and documents: choice paths, protected dashboard navigation and document centre. Dashboard navigation is inserted inside the existing authentication gate only.
- Programme, policy, biography, shortlist, comparison and directory pages receive layouts suited to their content.

## Source files

`visual-updates/folios.py`, `write_folios.py`, `folios.css`, `folios_test.py`, `compositions.py`, `prepare.py`, `build.py`, `.gitattributes`, `deployment/verify-output.cjs`, `qa/check-deployed-pages.py`, `qa/check-visual-release.cjs`, README, generated reports and all 717 generated HTML pages. No backend application logic changed. No dependencies installed.

## Verification

- All-route structural preservation: original text, fields, forms, IDs and script order retained; generated fragment targets valid; transform idempotent.
- Protected dashboard navigation remains within the original hidden gate.
- Calculator input/result workspaces remain separate without replacing the original controls.
- Browser: 135 layout checks across 45 representative families at 360, 768 and 1440 CSS pixels, plus 35 checks across seven major pages at 390, 430, 1024, 1280 and 1920 widths. No page-level horizontal overflow observed. Screenshots reviewed for research and login. A transient unloaded article image loaded on recheck.
- EMI interaction: invalid zero amount suppresses results with validation; restoring the amount and changing interest-payment mode recalculates the original output.
- Real backend synthetic-account suite: 22 checks passed, including authentication, consented enquiry persistence, assessment save/resume/conflict protection, private uploads/download ownership, RLS isolation, privilege escalation rejection and logout replay rejection.

## Limits retained

The live site is a review deployment, not a migration of the original unithink.in host. Razorpay keys/webhook setup, administrator recipient and email/SMTP configuration remain owner tasks. Payment or email success is not fabricated. Original source-only integrations and unavailable external destinations cannot be certified as working by a layout release. No new positive guardian/partner grants were provisioned in this release; authenticated isolation is tested with synthetic accounts and structural gate tests. See `readiness.json` and backend setup documentation for remaining production dependencies.

Authenticated browser verification also confirmed the new student contents rail at 360px, genuine student data loading, partner-access denial for the student role, and successful sign-out redirect to login.

## Deployment

Full `python build.py`: PASS. Vercel deployment `dpl_66hfqBh2ydwEJTzJak1WmWUvuQC8`: READY, aliased to https://unithink-education-stitch.vercel.app. Deployed verification: 47 image digests and four presentation stylesheet digests passed; 13 deployed API/authentication/isolation and QA-resource-exclusion checks passed. Live Career Clarity FAQ expansion also verified.

All 717 deployed routes returned HTTP 200 with the expected Stitch family, current premium/folio styles and required composition markers; zero failures. Evidence: `deployed-all-pages.json`.
