# Phase 4 service-page enhancements

The five requested service pages and their existing detailed abroad planner are enhanced from captured public HTML, not recreated with a generic template. Original visible content, form contracts, SVGs/images, metadata, links, inline scripts and embedded datasets are preserved by automated comparisons. Stitch desktop/mobile service references guide the shared typography, colors, cards, spacing and responsive controls.

## Build and preview

Run `python build.py` from the project root, then `python preview.py`. Open http://127.0.0.1:4173/services/career-clarity/, /study-in-india/, /study-abroad/, /research-paper/, /services/ or /study-abroad/plan/. Stop the preview with Ctrl+C when finished. The server serves dist/ as its root; it redirects unknown GET routes/assets to the existing site and rejects local POSTs. It is a review server, not a replacement backend.

Original navigation destinations remain on unithink.in; existing same-page anchors stay local. The built directory structure mirrors the existing URL paths. No production URL was renamed. Paths with trailing slashes are an artifact of this local directory server, not a production routing change.

## Shared files

- pages.json: existing production route map, including /study-abroad/plan for comparison/timeline support.
- prepare.py: deterministic additive HTML transformation; preserves inline script/data bodies.
- services.css: shared responsive presentation layer using Phase 2 variables/components.
- services.js: live-region semantics, exact active navigation, Escape handling, keyboard-scrollable comparison region and local-only form/payment guards.
- checks.py: nine preservation checks per route (54 total).
- ../references/services/: captured public pages/modules, not the missing original application source.
- ../dist/: generated static review output, original JavaScript modules and shared styles.

## Public JavaScript bundle

Twelve public original JavaScript files and their imports are copied byte-for-byte into dist/_astro/. This permits module execution on the local origin instead of relying on cross-origin module loading. Their map filters, college datasets, scoring, cost calculations, intake timeline, submission handlers and checkout logic are not edited. Original CSS and images still load from their public production URLs; no photographs were downloaded or substituted. No dependencies were installed.

## Backend and payment boundary

The original checkout uses Razorpay and POST /api/create-order and /api/verify-payment, with existing confirmation/failure logic and package identifier preserved. It is not activated in the local preview. Callback, guide and WhatsApp report forms retain their original public modules and fields. With JS enabled, off-production form submissions are intercepted before original handlers and provide a link to the actual live page; no success is simulated. The query-only country planner form is not intercepted. Original production handlers execute normally on unithink.in/www.unithink.in.

No payment, order, webhook, receipt or enquiry was created. Real backend acceptance and settlement require controlled same-origin integration/sandbox testing. With JS disabled, original native actions remain in the HTML; do not enter real data into this review artifact. Do not deploy dist as a standalone site and assume the original backend is included.

## Validation

See ../PHASE_4_REPORT.md for per-page checks, build results, responsive measurements and remaining gaps. After source access is available, integrate the scoped presentation changes into original templates and run the actual application build and full backend regression suite.
