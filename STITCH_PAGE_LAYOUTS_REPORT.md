# Page-specific Stitch layout update

Completed 10 December 2026. This pass addresses the request to update each page using its corresponding Stitch composition, beyond the homepage and shared styles.

## Coverage and reference fidelity

All 717 captured routes receive an explicit layout and reference-screen assignment. There are 36 layout families. See [complete route-to-screen inventory](stitch-layouts/route-screen-map.csv), including `direct` versus `derived` matches. The archive contains 41 screens, not one screen for every live URL. Country, university, directory, policy and other detail pages use related supplied composition patterns; they are not represented as exact mockup matches. Existing business content and approved images take precedence over illustrative content in Stitch.

## Page compositions implemented

| Pages | Layout changes |
| --- | --- |
| Career Clarity | Hero copy and proof beside the original booking panel; separate payment panel and pricing hierarchy. |
| Study in India | Full-width introduction above the original interactive map workspace; stream/category organization. |
| Study Abroad and planner | Subject/budget preference controls, destination results, comparison and planning sections. |
| Research Paper | Hero, four research pillars, six-step process cards, eligibility and integrity panels. |
| Plans and prices | Journey heading rails, grouped package cards and consistent price/CTA placement. |
| Free tools index | Categorized tool cards using the existing questions and links. |
| College and admit predictors | Input sidebar beside real results; stacked mobile workspace. |
| Cost and EMI calculators | Input/output workspaces, cost summary and comparison/repayment presentation. |
| Career assessment | Progress panel, question choices and actual result panel. |
| Career Profile | Intro/assessment overview beside the existing entry gate and form; quiz question cards. |
| Profile evaluation | Intro and existing FAQs beside the original form. |
| Happy Path / Dream to Degree | Question/report panels, career-choice cards, route timeline and life-stage presentation. |
| Parents | Guidance cards, paired questions/warnings and financial-safety presentation. |
| Guides / Journal | Article cards, featured journal arrangement and distinct long-form reading layouts. |
| Team / Stories | Founder portrait/profile, advisory cards and editorial testimonial cards. |
| Gallery | Static editorial introduction, responsive four/two-column image grid and native lightbox composition. |
| Login / student portal / documents | Login choices, dashboard card hierarchy and document tiles, respecting original visibility gates. |
| Referral portal / partner information | Statistics, referral card, student table, share kit and referral form; responsive program cards. |
| Destination / university / India detail / directory / policy | Related Stitch detail, listing and reading patterns applied to existing content. |

The existing homepage fidelity pass remains in place. No new testimonial, student record, package, price, score, destination calculation or backend integration was imported from mockups.

## Files changed

- `stitch-layouts/layouts.py`: route mapping and byte-preserving HTML wrappers/stylesheet attachment.
- `stitch-layouts/write_styles.py`, `stitch-layouts/layouts.css`: reproducible page-specific compositions and breakpoints.
- `stitch-layouts/route-screen-map.json` and `.csv`: all 717 route assignments.
- `stitch-layouts/checks.py`: reference coverage, exact/derived classification, balanced wrappers, form separation and hidden-state contracts.
- `responsive/prepare.py`: package the layout layer after existing page preparation.
- `responsive/checks.py`: include the new asset prefix in the origin-safety check; existing preservation assertions remain intact.
- `build.py`: run layout contracts during future builds.
- `portal-pages/fixture-preview.py`: optional port for isolated visual QA; fixture is excluded from `dist`.
- `dist/`: regenerated 717 pages and the packaged stylesheet.
- This report, design-reference addendum and QA evidence.

## Build and preservation checks

`python build.py` passed: 2,103 existing checks across Python and Node suites. Five additional layout contracts passed separately after the final layout fixes (2,108 checks in total). Future builds include those five contracts automatically. Evidence: `qa/stitch-all-pages-build.log`, `qa/stitch-layout-contracts.log`.

The 717 final-route contracts preserve visible content order, original headings/IDs, metadata, canonical URLs, form fields/actions, link destinations, approved image sources, authentication configuration and original inline scripts/public JavaScript modules. Static audit: 0 missing alt attributes, 0 unlabelled controls, 0 duplicate IDs, 0 heading skips across captured routes.

## Responsive and interaction checks

Browser DOM layout checks covered 32 representative routes at CSS widths 360, 390, 430, 768, 1024, 1280, 1440 and 1920. Four additional routes covered the remaining home, service-detail, assessment-entry and journal-detail families at 360 and 1440. All 36 layout families were therefore checked on mobile and desktop. Final checks found no horizontal document overflow. This is representative template testing, not a claim that every one of 717 routes was visually inspected at eight sizes.

Fixed during visual QA: Career Clarity booking-panel gap, evaluation-form wrapper grouping, referral-dashboard mobile implicit columns, and partner-program mobile grid overflow. The student/referral dashboard layouts were checked using the existing isolated fixture with explicit sample-data banners at 360, 1024 and/or 1440; real account permissions were not simulated as successful authentication.

Interactions checked: gallery keyboard open, Escape close and focus return; college predictor rank change updated original results; EMI loan change updated output; invalid EMI input showed validation and hid output. No enquiries, referrals, uploads, payments or messages were submitted.

## Remaining integration limits

This workspace contains locally enhanced captures of the public website, not the original application source/backend. Production Clerk configuration is unchanged and rejects localhost, so real sign-in, parent authorization, cross-account isolation, saves, uploads, payment and submission integration still require the original application/staging environment. The existing stage-keyed portal checklist storage concern remains a release blocker documented in Phase 9. Remote images/styles and third-party services remain dependencies. No deployment occurred; `qa/readiness.json` remains NOT_READY_FOR_PRODUCTION.

Git still has no committed project baseline. Make a backup or initial reviewed commit before integrating these changes into the original repository. Run `python build.py`, then `python preview.py --port 4180` for local review; the preview intentionally does not process submissions. Do not use the preview server as a production backend.
