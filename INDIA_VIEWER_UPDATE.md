# India viewer correction and page checks

The screenshot showed an overlap while scrolling. The previous single-column composition retained the original sticky introduction. The correction places the hero in normal document flow, keeps clear spacing before the original map, sets explicit map/result-panel heights, and stacks results under the map on mobile. Styling follows the provided Study in India Stitch reference, with restrained crimson/navy and warm neutral surfaces. Original map data, filters, SVG viewBox, zoom handlers, university links and calculations are unchanged.

All 717 captured routes now reference the layout stylesheet using a content hash. This prevents a cached earlier stylesheet from hiding new fixes. The Vercel build verifier rejects stale stylesheet versions.

Browser checks covered the India viewer at 360, 390, 430, 768, 1024, 1280, 1440 and 1920 CSS pixels, including page scrolling. The map stayed below the introduction at every size. Another 37 representative routes passed mobile/desktop overflow and sticky-hero overlap checks. Karnataka selection, stream/type filters, question navigation, calculator validation and predictor updates were exercised without submitting enquiries or payments. See `qa/india-viewer-browser-checks.json`.

The full existing build passed; the final regenerated pages also receive the 717-route preservation checks, layout checks, footer checks and Vercel committed-output verification. Logs are local QA evidence; no tests were disabled.

This deployment remains a captured public-site UI with available browser-side tools. Real login, database persistence, uploads, submission delivery and payment verification still require backend implementation/configuration. No mockup record or simulated backend success was added. `unithink.in` is not being migrated in this update.

Ordinary wheel scrolling over the viewer now scrolls the page without changing map zoom. Modifier-wheel, pinch, marker and button handlers remain available. A browser wheel check preserved the initial viewBox, and the zoom-in button then changed it successfully.

## Published verification

Published to https://unithink-education-stitch.vercel.app/study-in-india from source commit `1d38bec`. Deployment `dpl_5MiVHBKMZ2f53zdG7TCEsmjdiboY` reached READY. All 717 deployed routes returned HTTP 200, their assigned layout and the latest stylesheet version. Evidence: `qa/deployed-all-pages.json`. The deployed browser showed static introduction positioning, a 40px gap before the map, a 560px map viewport and no document overflow at 1280px.
