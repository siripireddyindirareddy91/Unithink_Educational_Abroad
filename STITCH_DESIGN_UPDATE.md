# Stitch design fidelity update

The Downloads archive contains the same 41 HTML screens and one design specification already held in references/stitch. All 42 files match byte-for-byte; references were not overwritten or executed as application code. See qa/stitch-archive-comparison.json for provenance.

The existing local website has received a closer visual fidelity pass using desktop_homepage_full_page, homepage_first_viewport_hero, homepage_services_pricing and reusable_global_components:

- Original homepage photos and trust statistics now share a framed right-hand panel; content remains first in the reading order.
- Statistics stay at 25+, 5,500+, 712 and 29, with a four-column desktop and two-column narrower layout.
- Hero headline, brand eyebrow and secondary quiz CTA follow the reference hierarchy.
- Homepage service/pricing cards use restrained corners and lighter elevation, with the existing abroad option visually emphasized.
- Shared buttons use 8px corners; card elevation, nav hover states and section rhythm are refined.
- Shared header content aligns with the reference's 1280px page container on wide displays.

No mockup people imagery, business claims, scores, prices or testimonials were substituted. Existing approved photos, content, links, authentication configuration and backend/calculation scripts remain intact. No dependency installed and no deployment performed.

Changed source files: homepage/index.html, homepage/homepage.css, responsive/responsive.css and DESIGN_REFERENCE.md. Generated dist was rebuilt. This report and qa/stitch-archive-comparison.json record the update.

Validation: python build.py passes the existing 2,103 tests; the final static audit covers all 717 captured routes. Final built CSS matches source. Browser checks on homepage, pricing, Guides, Career Assessment, login and portal entry pass at 360, 390, 430, 768, 1024, 1280, 1440 and 1920 CSS pixels (48 checks), without horizontal overflow. Browser verification confirms the photo/statistics panel and preserved figures, plus 8px primary button corners. Original portal authentication remains subject to the staging dependencies documented in PHASE_9_REPORT.md.

Run python preview.py --port 4180 from the project root and open http://127.0.0.1:4180/ to review. The QA server is stopped after verification. Existing production-release blockers remain unchanged; this is a local design update, not a live-site deployment.
