# Homepage and destinations visual release — 10 December 2026

Live site: https://unithink-education-stitch.vercel.app
Deployment: dpl_EHiGYhVoiVpaiVEK1LWjYCykZgm2

## Changes

- Fixed white research copy, checklist and secondary CTA on a pale background. Revised research draft typography, spacing and paper illustration.
- Fixed the faint multilingual homepage caption. Compared the supplied full Stitch homepage: all 11 main section headings are represented; existing founder, credibility, seven-tool and social sections remain.
- Restored all 23 existing country photos and 23 flags, plus world-map artwork. These 47 original public assets are now bundled and digest-checked; no mockup people or invented photographs were used. Updated 340 static image references, including destination detail pages. Dynamic root-relative flag URLs now resolve locally.
- Redesigned destination cards with a photo above readable content, clear cost/intake details, compact filters and responsive columns. Lazy loading and country links are preserved.
- Improved the India explorer with a warm hero treatment, three navigation shortcuts, navy map toolbar, refined results panel, and stacked mobile shortcuts. The original map, data, stream/type filters, scoring and backend remain unchanged.

## Files

`visual-updates/visuals.css` contains the presentation changes. `visual-updates/prepare.py` packages them after the existing preservation checks and asserts identical script tags on all 717 routes. `visual-updates/fetch-assets.cjs` and `asset-paths.json` describe the original media sources; `public-assets/manifest.json` records image hashes. `build.py` runs the additional packaging step. Generated HTML/media/styles under `dist` and the QA evidence files are committed.

## Checks

- Full build passed: 2,108 existing preservation/layout checks and 15 backend unit tests; no skipped tests.
- All 717 final routes retain their scripts across the visual packaging step.
- Browser: 24 layout checks across three pages at 360, 390, 430, 768, 1024, 1280, 1440 and 1920 CSS pixels; no horizontal overflow.
- Browser: India stream/type filters and new college shortcut worked. Destination low-tuition filtering worked. Photo loading confirmed on desktop and mobile; live country-page console check returned no errors.
- Live HTTP: all 717 routes passed their existing Stitch layout checks. All 47 image digests and MIME types matched the packaged originals. Updated stylesheet digest and all three updated page bindings passed. Backend health and anonymous-access denial passed.

Evidence: `homepage-stitch-review.json`, `visual-browser-results.json`, `visual-assets.json`, `visual-deployed-results.json`, and `deployed-all-pages.json`.

This release changes presentation and asset delivery. Previously documented Razorpay, email/admin setup, report delivery and referral attribution work remains pending; see `BACKEND_RELEASE.md`. The original unithink.in domain was not moved. No dependencies were added.
