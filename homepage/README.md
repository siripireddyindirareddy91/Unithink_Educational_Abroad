# Phase 3 homepage enhancement

This enhancement starts with the actual public homepage HTML retrieved from https://unithink.in/ on 10 December 2026. It retains its original sections, logo SVG, founder image, gallery photographs, testimonials, language options, metadata, tracking guards, original script modules and consultation fields. It is not a generic replacement or recovered application source repository.

## Run and build

From the project root, run `python build.py`. This runs ten preservation tests and a JavaScript syntax check, then writes `dist/index.html` and its local styles/scripts. No packages are installed. For browser review run `python -m http.server 4173 --bind 127.0.0.1`, then open http://127.0.0.1:4173/dist/. Source preview: /homepage/.

The output is a review artifact. It still loads the original public CSS, scripts and approved image URLs from unithink.in. No media were downloaded or substituted. It is not a standalone backend deployment. Do not replace the site's original build output without integrating changes into its source and deployment process.

## Implemented sections

- Split hero with existing rotating photos, headline, promise, quiz and booking links; four visible trust-statistic cards.
- Founder strip and portrait, trust principles, awards and university names from the original page.
- Existing service cards plus research mentorship as a fourth card; all original plan prices retained.
- Existing three exploration links plus a grid exposing all seven existing free tools.
- Research mentorship and original four-step counselling process.
- Original testimonials with accessible Previous/Next controls and scrollable cards.
- Original eight-photo gallery and its existing controls; all original images/captions remain intact.
- All nine existing language options remain visible in a wrapping footer layout; original multilingual band preserved.
- Original callback form, fields, consent, attribution and required/phone/email validation retained; type=tel is enhanced client-side.
- Original FAQ disclosure, Google review QR/link, Instagram link and contact/navigation footer. Uses Phase 2 footer classes/tokens while preserving the richer live markup and all original links.

## Form integration

The public callback module imports lead.CjiB4rZ8.js. That module posts URL-encoded form data to `/` and JSON to `/api/lead`, preserving consent and attribution. Its additional exported delivery helper currently returns a skipped result; no unobserved CRM delivery is claimed. The form's native fallback action remains `/thank-you` (absolute on this local copy).

The public module itself is unchanged and referenced from its original URL. On unithink.in/www.unithink.in, the added enhancement retains its submission behavior and suppresses duplicate submissions while the button is disabled. On other origins, a capture-phase guard blocks the enhanced JS submission and points to the original live form. The preview does not claim success or forward test data. With JavaScript disabled the original native form fallback remains, so do not use real data for local testing.

Backend receipt, counsellor delivery, tracking attribution and production success/error paths require controlled same-origin integration testing. No live enquiry was sent. Do not infer that static packaging includes `/api/lead` or server form handling.

## Files

- index.html: enhanced copy of the real public page.
- homepage.css: scoped Stitch/Phase 2 presentation rules.
- homepage.js: testimonial navigation, menu Escape handling, telephone input and safe local form guard.
- checks.py: preservation tests comparing the page with the captured original.
- ../build.py: dependency-free static packaging.
- ../references/live-homepage.html, live-callback.js, live-lead.js and original CSS: read-only provenance snapshots of public assets; no private credentials or environment configuration.
- ../PHASE_3_REPORT.md: validation and remaining integration limitations.
