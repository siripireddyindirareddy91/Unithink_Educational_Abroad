# COLLEGE AI PHASE 7 — Application preparation and auto-fill engine

Date: 14 December 2026. Scope: Phase 7 only. No external submission, payment, deployment or GitHub push.

## Delivered

The existing `/study-in-india/college-ai/applications/autofill` and `/study-in-india/college-ai/applications` routes now contain a functional private preparation workspace. Students save up to ten colleges from their current recommendations, prepare separate drafts, review/edit mapped values, save incomplete drafts, reload them, and remove obsolete drafts. Existing student-portal applications remain separately linked and unchanged.

The engine reuses the Phase 3 confirmed profile and Phase 5 recommendations/selection. It verifies profile and preference revisions before creation, confirms each college is still published, checks selections against regenerated current recommendations, and creates the batch atomically. Preparing again does not overwrite existing draft edits. Each draft has its own optimistic revision; a stale save is rejected. Saving one draft preserves unsaved edits in other forms. Profile changes are flagged for review rather than silently replacing values.

## Honest integration status

**No authorized external college form API or field schema is currently available in the project.** Therefore every production configuration is explicitly `preparation-only`. No college website was scraped or automated; no browser security, CAPTCHA, login or terms were bypassed. No external form is claimed to have been populated.

The engine provides the required unsupported-portal fallback: a working prefilled editable preparation draft and a verified official portal handoff where available. The handoff retrieves current published college-link data, contains no applicant values, and does not transmit the draft. Missing official portals lead to sourced college details instead. The existing IIT Madras portal is scoped to historical 2026 postgraduate information and does not prove a current application cycle is open.

`BASE_FIELDS` is labelled as a Unithink preparation checklist, not a shared official college form. Reusable college-keyed configurations can override all field definitions or append fields. The actual IITM preparation configuration includes optional exam-reference and admission-route questions. Supporting an external form later requires its authorized programme/cycle-specific field definitions and a separately reviewed adapter; none is fabricated here.

## Mapped fields and validation

- Full name, email, phone and city/location.
- 10th, 12th and undergraduate qualifications, schools/colleges, boards/universities, years, percentages, CGPA and scale.
- Certifications, projects and skills, preserving actual profile entries.
- Supported recommendation course and profile specialization.
- Editable DOB, full postal address and additional college-specific preparation details.

Phase 3 does not contain exact DOB/full-address fields, so those are blank for manual entry. A city is never promoted into a full address. No missing values, academic conversions, exam scores or official requirements are invented.

Server validation covers required preparation fields, email, phone digits/format, real past ISO dates, four-digit academic years, percentages from 0–100, numeric CGPA/scale and their relationship, configured course choices, custom configured requirements, unknown fields and payload size. Missing required preparation values may remain blank in a saved draft; invalid nonempty values are rejected with field-specific messages and highlighting. Preparation completeness never means that official college requirements are complete or that an application is submitted.

## Backend and security

Added owner-private `college_application_drafts` in the existing Supabase database, with active-session RLS, explicit grants, immutable mapping/college/profile snapshot metadata, monotonic revisions, bounded JSON and a `draft`-only status constraint. An invoker creation RPC locks the confirmed profile/recommendation records, verifies revisions/selections, preserves existing drafts and enforces a ten-draft per-owner cap. SQL contains no security-definer workaround.

Applied migrations: `college_application_drafts_phase7` and `college_application_config_required_phase7`. The latter makes absent configuration fields fail closed; the final `backend/applications.sql` includes the combined final schema for fresh environments.

Authenticated endpoints:

- `GET /api/college-application-drafts` — current owner's drafts and validation state.
- `POST /api/college-application-drafts` — prepare 1–10 current saved recommendation selections.
- `PUT /api/college-application-draft` — save one owned draft with expected revision.
- `DELETE /api/college-application-draft` — remove one owned draft with expected revision.

The UI binds its owner, clears/locks on account change, hides private forms while a returning tab verifies the account, warns about unsaved navigation and stores no draft PII in localStorage or URLs. Existing authentication, origins, session checks, backend transport, uploads and payment logic are preserved. No new dependency, API key or environment variable is needed.

## Tests and results

- Combined existing/new Node suites: **126 passed, 0 failed, 0 skipped**. New phase tests cover mapping, required/missing data, validation, course selection, unsupported portals, account mismatch, duplicate/excessive college selections and stale revisions. Targeted tests were rerun after refinements.
- **Three distinct synthetic configurations** tested: PG with exam reference; UG with board details; abroad MBA with essay/language-score fields. Each has its own definitions and missing requirements. These are clearly synthetic test fixtures; they are not real college forms, recommendations or integrations and are never served as such.
- Live synthetic-account backend checks passed: actual private draft creation, edit/save/reload, preserved edits on reprepare, missing DOB/address, stale-save rejection, anonymous denial and cross-account isolation.
- Direct authenticated database boundary checks passed: ten distinct drafts accepted, an eleventh rejected, cross-account UPDATE/DELETE changed zero rows, anonymous read denied. Nine temporary boundary drafts and temporary selection changes were cleaned in `finally`.
- Browser checks passed for saved fields, invalid email rejection with edits retained, consecutive revision saves, reload persistence, official handoff without personal parameters and account B's empty workspace. Final built-page checks also confirmed inline email error highlighting, correction/save and preserved edits on repeat preparation. All 35 inputs had labels. At 360, 390, 430, 768, 1024, 1280, 1440 and 1920 CSS pixels there was no page-wide horizontal overflow.
- Console inspection found the pre-existing captured Clerk origin restriction on `/portal` during synthetic sign-in, not a new draft-module failure. Existing Supabase sign-in and draft operations succeeded.
- Supabase security advisor returned only the existing disabled leaked-password-protection warning; no new RLS warning.
- Full build: **PASSED (exit 0)**. Existing 717-route preservation, responsive/content/tool/portal checks, backend suites, College AI and profile-route checks, and the final deployment-output verifier passed. The two application routes and their new asset hashes were verified. The combined 126-test suite was rerun successfully after the final refinements. Build/test logs are local ignored files under `qa/college-ai-phase7-build.log` and `qa/college-ai-phase7-tests.log`.
- Synthetic QA fixture restoration: **completed**. The original synthetic profile, preferences and selections were restored, and the Phase 7 draft was removed. No real student profiles were used.

## Added files

`backend/application-engine.cjs`, `application-engine.test.cjs`, `applications.cjs`, `applications.sql`, `applications.test.cjs`, `applications.live-test.cjs`, `applications-boundary.live-test.cjs`, `applications-configuration.md`; `college-ai/applications/page.html`, `client.mjs`, `styles.css`; `qa/college-ai-phase7-browser.json`; this report. Live helpers are excluded from deployment and use ignored synthetic QA snapshots.

## Updated files

`backend/server.cjs` (additive route delegation), `college-ai/prepare.py` (existing routes/layouts/navigation), `build.py`, `deployment/verify-output.cjs`, `vercel.json`, `.vercelignore`, generated `dist/college-ai/applications/*`, both application workspace pages, other regenerated dashboard/profile pages and associated hash manifests. Full build regenerates existing site artifacts. Earlier uncommitted work remains preserved; this is not a clean Phase 7-only Git diff.

## Limits and next dependencies

Production draft creation is limited by the real recommendation evidence available: currently one provisional IITM option for a suitable PG profile; no invented additional colleges are returned to reach ten. Abroad directories remain intact but verified abroad recommendation/form coverage is not fabricated. College-specific official required/conditional rules, authorized external APIs and current-cycle portals remain future dependencies. Students must review official requirements and manually transfer draft values for unsupported portals. No payment or submission action exists in this phase.

Maintenance and future adapter instructions: `backend/applications-configuration.md`. Stop after Phase 7; do not proceed to submission, deployment or later phases without a new instruction.
