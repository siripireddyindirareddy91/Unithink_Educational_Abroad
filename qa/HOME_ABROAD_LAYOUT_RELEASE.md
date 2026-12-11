# Homepage and Study Abroad layout release — 11 December 2026

Live homepage: https://unithink-education-stitch.vercel.app/
Study Abroad: https://unithink-education-stitch.vercel.app/study-abroad
Deployment: dpl_Fa5F6RUeYWHUj5UDFRs5nAcmgNvA

## Structural design changes

Homepage: a large editorial hero with an arched approved photo, relocated founder badge, a separate four-statistic ribbon, a four-link section index, asymmetrical service cards, an editorial founder section, a numbered two-column directory of all seven tools, a four-step timeline treatment and a split consultation layout. Existing testimonials, gallery, multilingual content, prices and forms remain present.

Study Abroad: a three-photo destination atlas replaces the hero's embedded map. The original university explorer is relocated into its own full-width section, retaining its JSON data, module script, controls and script order. A section index connects the subject guide, country matcher, university explorer and country guides. Subject controls and recommendations now form a decision workspace; the budget/preferences matcher has a question sidebar and result list. The destination map and photo catalogue have dedicated editorial layouts. The existing detailed planner route remains linked and functional.

## Implementation files

- `visual-updates/compositions.py`: relocates intact source nodes using HTML spans, preserving scripts and form fields.
- `visual-updates/compositions.css`: styles the two distinct compositions and their responsive breakpoints.
- `visual-updates/compositions_test.py`: tests original content, form attributes, IDs, script order, idempotence and the new node placements.
- `visual-updates/prepare.py`, `build.py`, `deployment/verify-output.cjs`: build, package and verify the page-specific layout markers and versioned stylesheet.
- `.gitattributes`: preserves stylesheet bytes across Git checkouts.
- Generated homepage, Study Abroad HTML and composition stylesheet under `dist`.
- QA scripts, evidence JSON, and README links.

## Test results

`python build.py` passed: 2,108 existing preservation/layout checks, 15 backend unit tests and 3 new composition tests. No tests were disabled or skipped. The original script order and contents are preserved across the structural changes; all 717 route bindings passed final artifact verification.

Browser checks passed at 360, 390, 430, 768, 1024, 1280, 1440 and 1920 CSS pixels for both pages (16 layout checks). Four original statistics, all seven free-tool links and the standalone abroad explorer were present at every size. No horizontal overflow was observed; mobile map controls fit within the viewport.

Homepage interactions: testimonial next navigation, gallery next navigation, FAQ expansion, invalid-phone handling and required consent passed. A consented synthetic enquiry submitted through the deployed homepage UI was saved with reference `b7e6e57d-0ffa-4c12-ad10-4e425c7e91b5`. Notifications were unconfigured, so no email was sent.

Study Abroad interactions: country selection showed Canada's 98 universities and region controls; subject selection changed real existing recommendations; a 40 lakh+ budget changed the existing match results. Country comparison changed to Japan, the 2028 intake updated dated milestones, and the budget slider responded at its 8/80 lakh boundaries. Live low-tuition filtering showed Germany; all three atlas photos loaded and the featured photo link navigated to the existing Germany route. No WhatsApp message or payment was sent.

22 real backend checks passed for confirmed-account login, session verification, enquiries, saved-assessment resume/version conflicts, private uploads/downloads, RLS ownership isolation, rejected privilege escalation, logout revocation and unavailable payment configuration. The deployed backend health and anonymous-access denial checks passed. Backend source and business logic were not changed.

All 717 deployed routes passed layout/theme checks. All 47 bundled image digests and all three stylesheet digests matched the source. Live page console checks reported no errors.

## Remaining dependencies

This does not make the previously incomplete integrations production-ready. Razorpay credentials/webhook setup, production email/admin configuration, report/guardian email delivery, PDF export and automatic referral-link attribution remain pending as documented in `BACKEND_RELEASE.md`. No missing integration was simulated. The original unithink.in domain was not moved.

Evidence: `composition-browser-results.json`, `backend-live-results.json`, `visual-assets.json`, `visual-deployed-results.json`, and `deployed-all-pages.json`.
