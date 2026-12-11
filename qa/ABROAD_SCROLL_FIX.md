# Study Abroad scroll fix — 11 December 2026

The previous composition made the whole three-country results list sticky on desktop while the planning CTA occupied the following grid row. When scrolling through a tall results list, it could slide over the CTA. The results now remain in normal document flow at every breakpoint, and the CTA stays below the complete list.

Also refined the matcher cards, top-match emphasis, fieldset spacing, selection colors and keyboard focus. Original country matching scripts, inputs, data, calculations, prices, navigation destinations and backend logic are unchanged.

Checks passed:

- 24 browser checks: 360, 390, 430, 768, 1024, 1280, 1440 and 1920 CSS pixels, each at three scroll positions. No result/CTA overlap or horizontal page overflow; minimum clearance 24px. Results remained in normal flow.
- Budget selection changes the actual matches; undergraduate selection still returns three real calculated matches. Planning CTA navigates to `/study-abroad/plan`.
- Three existing composition preservation tests passed.
- Generated-output verifier passed for all 717 routes.
- All 15 backend unit/security tests passed. No backend code changed; no real payments or emails were sent.
- Packaging rechecked original script bytes/order across all routes.

Changed source: `visual-updates/compositions.css`, generated composition CSS, versioned links on homepage/Study Abroad and generated QA metadata. Existing payment/email owner configuration requirements remain unchanged.

Deployment `dpl_8S1VhrnRkdWYp9yQBpuW4jEMb5w3`: READY on the existing review URL. Live browser confirmation: three results, static positioning, 122px result/CTA clearance at the observed desktop viewport and no horizontal overflow. Deployed verification passed 80 media digests, presentation stylesheet digests, key routes, backend health and anonymous-access denial.
