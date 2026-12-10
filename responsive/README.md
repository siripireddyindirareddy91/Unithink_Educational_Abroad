# Phase 8 responsive review

See ../PHASE_8_REPORT.md for scope, verified widths, issues fixed and limitations.

Run `python build.py` from the project root, then `python preview.py`. The build preserves original source HTML and applies prepare.py to dist only. routes.json includes all 710 sitemap URLs plus existing non-sitemap review routes (717 total).

Edit responsive.css/responsive.js for the shared presentation layer. Preserve content, SEO metadata, source scripts, authentication configuration, form contracts and API logic. Additional captures are original public pages under references/responsive. Do not deploy the isolated portal fixture server; use it only for labelled original sample layouts.

Tests: checks.py preserves every route and original SEO/module assets and validates eight token contrast pairs. audit.py inventories static labels, headings, IDs, image metadata and SEO presence. Browser results are aggregate measurements, not a full WCAG or performance certification.
