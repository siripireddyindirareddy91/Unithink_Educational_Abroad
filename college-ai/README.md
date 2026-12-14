# College AI Engine interface

This additive UI uses the existing Python build architecture. Run `npm run build` to regenerate it; do not edit `dist` manually.

Routes are defined in `college-ai/prepare.py` under `/study-in-india/college-ai`. The dashboard reuses the site's header, footer, styles and original browser-local shortlist module. The resume view embeds the existing `resume-colleges/page.html` and its unchanged client module.

`prepare.py` projects public fields from the two existing map datasets and the supplied resume-finder spreadsheet catalogue into `dist/college-ai/catalog.json`. These are overlapping source records, not independently verified colleges. This phase does not crawl, enrich, rank or infer admission eligibility.

Run `npm run test:college-ai`, `python college-ai/checks.py` after generation, and `node deployment/verify-output.cjs` for generated-output checks. Full build runs these checks automatically. Build provenance is recorded in `qa/college-ai-build.json`.

AI recommendations, assistant chat, application auto-fill and new application submission are deliberately unavailable. Existing authenticated applications and document services are reached through their original portal routes. Browser shortlist changes are device-local and share the original `ut-shortlist` contract; they are not account-backed.

Phase 3 extends the resume route with editable structured profiles and owner-only authenticated persistence. See `backend/college-profile-configuration.md` and `COLLEGE_AI_PHASE_3_REPORT.md`. Optional resume AI is separate from college recommendations and assistant chat, which remain unavailable.

Phase 4 replaces the state directory preview with read-only, database-backed discovery across all 28 states and 8 union territories. NIRF year/category are explicit; the existing India/abroad directory remains separate. See `college-data/README.md` and `COLLEGE_AI_PHASE_4_REPORT.md`.

Phase 5 connects the recommendations route to the confirmed private profile, curated college/course rules and saved preferences. See `backend/recommendations-configuration.md` and `COLLEGE_AI_PHASE_5_REPORT.md`. Application selection is planning only; no submissions are sent.
