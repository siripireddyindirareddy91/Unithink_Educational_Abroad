# Phase 7 — Authentication and dashboard interface enhancement

10 December 2026. Local review implementation; not deployed. Original application source/database are still unavailable. This phase enhances captured public interfaces and keeps original authentication, authorization and backend scripts intact. It does not certify production account isolation.

## Existing routes and resulting interface

| Route | Existing function | Enhancement / verified boundary |
| --- | --- | --- |
| /login | Student/parent or referral-partner route selection | Two spacious keyboard-accessible choice cards, clear hierarchy, responsive layout; original destinations retained |
| /portal | Shared student/parent dashboard | Welcome, original next-step checklist, advisor, counselling stages, sessions, deadlines, payment information, documents and referral controls styled consistently |
| /portal/documents | Advisor-requested documents and uploads | Responsive document cards, status hierarchy, file/date controls and error presentation; original validation and upload contract retained |
| /partner | Referral partner dashboard | Original totals, first-name/progress table, QR/link controls, share kit, tools, guides, destinations and consent form styled consistently |
| /partners | Public partner programme and enquiry | Existing programme explanation/cards, CTA and form use the shared design system |

The five supplied Stitch portal/login references informed typography, warm surfaces, crimson CTAs, card hierarchy, grids and mobile composition. No mockup identities, records, statistics, receipts or achievements were imported. No new application routes were introduced.

## Authentication findings and preservation

Fresh public captures contain a Clerk client configuration. This updates the Phase 1 finding that the portals were demo-only. Configuration presence does not prove that real sign-in completes successfully. Clerk's original mount locations, redirects, user button, token requests, scripts and endpoint contracts are unchanged. Configuration attributes are compared without printing their values.

The sign-in choice page is not a password form. Actual credentials, password visibility, credential validation and account recovery remain owned by the existing Clerk interface. Scoped styling is provided for mounted Clerk controls, including fields, buttons and errors. No replacement credential collection, fake login, synthetic session or new role was added. Those provider interactions could not be exercised on localhost because secure sign-in did not complete there.

Added accessible loading and delayed/error presentation with a link to the canonical portal. It does not unhide dashboards, choose users, fetch private data or switch to demo data on failure. Original errors remain visible. Local referral submission is blocked with an honest preview message. The new UI code writes no storage and does not fetch account data.

## Parent experience

The existing login combines student and parent access at /portal. No independent parent dashboard, guardian-student linking API or permission model is present in the supplied project. The shared interface is enhanced; no new parent entitlement, document access or student relationship was invented. Parent permission checks require source and staging access.

## Demo and fixture separation

Normal packaged pages keep their original client configuration and original hidden-state gates. Original demo banners are styled prominently and retain their text. No normal route is forced into demo mode.

`portal-pages/fixture-preview.py` serves a separate local-only test surface on port 4174. Only its response clears the client configuration to exercise the original published sample branch, with an additional TEST FIXTURE banner. It does not modify normal generated HTML, is not copied into dist and rejects POST requests. Original sample names, sessions, fees, referrals and documents are used solely for UI checks. Sample dates are not presented as current real appointments.

## Automated checks

`python build.py` passes: 1,356 tests total, including the 1,283 previous-phase tests and 73 new checks:

- 50 preservation checks: ten checks on each of five routes, including configuration, visible text, original inline scripts/data, fields, forms, links, photos, sections, IDs and module destinations.
- 12 simulated original-authentication contracts: signed out, denied response, missing account record and network failure for student dashboard, documents and partner dashboard. They retain hidden content, request the original endpoint with a token when appropriate, and do not fall back to demo records. These are client-contract tests with stubs, not real server role tests.
- Six original document-validation cases: no file, unsupported extension, MIME mismatch, 10 MB + 1 byte, exactly 10 MB and accepted PNG. Valid sample uploads report demo-only and make no request.
- Five presentation-state tests: pending, sign-in, original content, demo label and error precedence.

Original public module bytes are packaged unchanged; build rejects conflicting module filenames. JavaScript syntax checks pass. All five normal local routes return HTTP 200 with the enhancement stylesheet and without the test-fixture banner. Evidence: `http-results.json`, `unauthenticated-api-results.json`, root `phase7-build.log`.

## Unauthenticated API checks

Read-only requests to the four endpoint paths discovered in the original scripts returned 401 without credentials: /api/me, /api/partner, /api/my-documents and /api/my-referral. Only status codes were saved; no response payload or private account information was retained. No production POST, upload, payment, registration or referral was sent.

This verifies rejection of unauthenticated requests at those endpoints on the check date. It does not verify role restrictions, record ownership or authenticated responses.

## Browser checks

- Login: keyboard choice navigation reaches the original student/parent and partner routes.
- Student/parent fixture: original sample dashboard renders; checkbox changes persist across reload; original document link opens the checklist; referral QR SVG is generated. Copy retains the provider/browser clipboard fallback; clipboard success was not confirmed in this environment.
- Documents fixture: required-file error appears; verified sample document has no upload form. Automated tests cover file-type and size boundaries without real files being uploaded.
- Partner fixture: original three sample rows, 3/2/1 totals, QR and 24 share-kit items render. Blank required fields are invalid; alphabetic phone input fails the existing pattern; a valid synthetic local form shows the preview-block message and sends nothing. External WhatsApp/native sharing and PNG/SVG downloads were not end-to-end tested.
- Normal student, documents and partner routes: dashboard and demo content remain hidden while secure sign-in loads. The delayed loading message provides recovery instead of a blank screen.
- All five interfaces: 20 final layout checks at CSS widths 360, 768, 1280 and 1440 have no horizontal document overflow. Fixed an observed document form overflow on mobile. Existing shared mobile navigation is retained.

## Release blockers and unverified dependencies

1. Original portal checklist storage uses a counselling-stage key, not an account key. On a shared browser, selections can carry across users at the same stage. This is existing behavior in the captured script, not introduced by the UI layer. It remains a release blocker until the original project can namespace/migrate storage by authenticated identity and verify sign-out/account switching. No claim of cross-account isolation is made.
2. Real student, parent and partner credentials were not used. Wrong-role access, student A versus student B, parent-child relationships, partner ownership, paused partners, session expiry/logout and direct document access require authorized staging tests.
3. Original backend/database/RLS/storage policies are unavailable. No server permission or schema change was made. A 401 check is insufficient evidence of authenticated authorization correctness.
4. Real Clerk credential errors/password visibility/recovery, successful sign-in, real data loading, upload ticket flow, receipts and notifications require the original runtime and configured staging domain. No missing notifications or guardian links were fabricated.
5. Approved remote fonts/assets and QR/Clerk libraries require network access. Original referral URLs are generated for the current origin; fixture links must never be distributed as real partner links.

## Changed files

- `portal-pages/portals.css`, `portals.js`, `ui-state.js`: additive shared presentation and accessible status layer.
- `portal-pages/prepare.py`, `checks.py`, `pages.json`: five-route adaptation and preservation contracts.
- `portal-pages/auth-contract.test.cjs`, `ui-state.test.cjs`: authentication failure and validation tests.
- `portal-pages/login.html`, `portal.html`, `documents.html`, `partner.html`, `partners.html`: enhanced generated pages.
- `portal-pages/fixture-preview.py`: isolated sample-only browser QA server, excluded from packaged output.
- `portal-pages/http-results.json`, `unauthenticated-api-results.json`, `README.md`: evidence and usage.
- `references/portals/*`: original public captures/scripts; no private user data.
- `build.py`, generated `dist/`, `phase7-build.log`: build and package output.
- `PHASE_7_REPORT.md`, `IMPLEMENTATION_PLAN.md`, `BACKEND_INTEGRATIONS.md`: current findings and integration status.

## Reproduce and next development step

Run `python build.py`, then `python preview.py` for normal routes at http://127.0.0.1:4173/login/. For isolated visual QA only, run `python portal-pages/fixture-preview.py` and open http://127.0.0.1:4174/login/. Both owned servers are stopped after verification.

Before production development, create a backup or reviewed Git baseline; project files remain untracked/uncommitted. Next integrate this layer into the real source, fix account-scoped checklist storage, and run the role/ownership staging matrix above before release. This phase did not deploy or alter live accounts, authentication, backend logic or database data.
