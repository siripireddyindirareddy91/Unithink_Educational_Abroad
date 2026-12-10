# Unithink shared design foundation

Created locally under the user's authorization to proceed without the existing source. This is a standalone component preview, not an integrated or deployed website update. No dependencies, build step, API calls or saved user data.

Open `index.html` directly in a browser. Optional: from the project root run `python -m http.server 4173 --bind 127.0.0.1`, then visit `http://127.0.0.1:4173/design-system/`.

## Files

- `tokens.css`: Stitch-derived semantic colors, system-font fallbacks, spacing, sizes, radii and shadows. Named fonts are used only if already installed; no external font request.
- `components.css`: namespaced `ui-` styles for shared components and responsive layouts.
- `components.js`: mobile navigation, Escape/outside-click dropdown behavior, opt-in active links, and local sample form validation.
- `index.html`: reusable semantic HTML examples and a component showcase.

## Components and integration

Header/navigation: copy the header HTML; keep unique `aria-controls`/IDs. `data-ui-menu-toggle` and `data-ui-nav` enable mobile behavior. Dropdowns use native details/summary and `data-ui-dropdown`; FAQ details work without JS. Set `data-ui-active-path` on body to the exact current production pathname when integrating. Preview deliberately marks no live route active.

Buttons: `ui-button`, secondary variant `ui-button--secondary`. Use anchors for navigation, buttons for actions. Cards: `ui-card`; optional `ui-card--featured`, `ui-price` and `ui-badge`. Headings: `ui-section-heading`, `ui-eyebrow`. Layout: `ui-container`, `ui-section`, `ui-grid`, `ui-two`, `ui-stack`, `ui-actions`.

Forms: `ui-field`, `ui-input`, `ui-help`, `ui-check`. Associate help/errors with aria-describedby and set aria-invalid only after actual validation. `ui-alert`, `ui-alert--error`, `ui-alert--success` provide state styling; actual asynchronous status containers should use role=status or role=alert as appropriate. Spinner is decorative alongside loading text; set aria-busy on the real submitting region. Never announce static sample states as real events.

Footer, FAQ, pricing/service cards and testimonial markup are in index.html. The testimonial is explicitly a placeholder, not a fabricated endorsement. The sample form is intercepted locally and has an inline submission guard as a no-script fallback. Remove both demo handlers only when wiring a verified real endpoint. No fake submission success is shown.

## Brand and integration limits

The user-supplied Stitch archive now supplies the crimson/warm-paper palette and typography direction. The earlier forest-green proposal has been replaced. Exact production logo/font assets remain unavailable. WhatsApp and Google review destinations were recovered from public homepage links and retained in the footer. Their external services were not tested. Text branding is used in this preview; do not claim the tokens were recovered from production. Replace the brand slot with the existing approved logo at integration; verify contact links and preserve all production footer links. No logo was redesigned. Service/pricing labels and published prices reference https://unithink.in/services; links reference the existing public site. No production routes or business logic were edited.

CSS includes document-wide reset/typography rules. Integrate in a scoped wrapper or review their effects on all existing templates before deployment; do not blindly append the stylesheet to production. The JS currently enhances one header and the sample form per document.

## Validation

Passed Node JavaScript syntax check, HTML ID/fragment/input-label/local-asset checks, CSS token-reference checks, and contrast calculations for core text/button/status pairs (at least 4.5:1). Static contrast calculations do not establish full WCAG compliance.

The earlier local HTTP preview timed out and its server was stopped. The current file preview was blocked by Browser Use URL policy. Browser interaction, screenshots, responsive viewport checks and existing-page regressions remain unverified. Existing application pages/tests are unavailable, so no production build or integration test could run.


## Stitch reference adoption

See ../DESIGN_REFERENCE.md for the 41-screen phase map and provenance. Imported HTML remains unchanged reference material under ../references/stitch; it is not served as the application. Preview cards, spacing, crimson buttons, warm surfaces, navy callouts, statistic grid and mobile CTA follow this direction. All future phases should consult their desktop/mobile/tablet references while retaining existing verified content and behavior.


## Phase 2 reusable templates and checks

`templates.html` provides ten inert templates: header (navigation/dropdown included), footer, buttons, service card, pricing card, FAQ, form (inputs/select included), section heading, loading/error/success feedback, and testimonial. Clone only the needed template, replace placeholders with approved content and keep IDs unique. Imported templates do not run on their own.

Mobile links remain available without JavaScript. With enhancement enabled, the menu exposes aria-expanded, closes on Escape with focus restoration and resets on desktop transition. Dropdown Escape is contained so it does not also close the mobile menu; outside clicks and focus departure close dropdowns. Only one header dropdown stays open at a time.

Run `node --test design-system/components.test.cjs` from the project root. Seven tests exercise DOM-event contracts using isolated fixtures; these are not browser layout or production integration tests. The test uses only Node built-ins and adds no dependencies.
