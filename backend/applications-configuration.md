# Application draft engine configuration (Phase 7)

The engine is deterministic field mapping, not an AI admission decision or external browser automation. No external application API or authorized form schema is currently configured. Both existing dashboard routes `/study-in-india/college-ai/applications/autofill` and `/applications` now provide the same private preparation workspace, with existing portal records linked separately.

## Mapping and integration contract

`backend/application-engine.cjs` owns the preparation field schema, source profile paths, per-college overrides, validation and safe portal checks. `BASE_FIELDS` is a Unithink preparation checklist, explicitly not a universal college form. `CONFIGS[collegeId]` can override `fields` completely or add `extraFields`; keys and snapshots are versioned. The current IIT Madras preparation config adds optional exam-reference/admission-route questions, but does not claim official external identifiers or current-cycle requirements. Other colleges receive a labelled preparation fallback. No supported external integration is falsely advertised.

Every draft snapshots its college-specific config and original profile revision. Values come only from confirmed profile paths, the actual supported recommendation course, or manual student edits. Arrays are rendered as newline-separated text. DOB and full postal address are blank because Phase 3 does not store those exact fields; location is kept separate. CGPA is never converted into percentage. Missing fields remain blank.

The automated tests inject three distinct synthetic configurations (PG exam reference, UG board details, and abroad essay/language score) through the schema factory. These are test-only definitions, never shown as real college forms and never added to production recommendation data.

To support a real official integration later, first obtain authorized field definitions, programme/cycle scope, required/conditional rules and permission/API documentation. Implement and review that adapter separately; do not turn preparation fields into alleged official mappings. Phase 7 intentionally contains no external submit/payment action, scraping, CAPTCHA handling, credential collection, AI-provider call or applicant-data transmission to a college.

## Private persistence

`backend/applications.sql` is the final additive schema for a fresh environment. The existing project received migrations `college_application_drafts_phase7` and `college_application_config_required_phase7`; the second makes absent config keys fail closed. RLS requires the active authenticated owner. The invoker creation RPC locks the confirmed profile and recommendation state, checks revisions and selections, and creates up to ten separate drafts atomically. Existing drafts are not replaced on reprepare. The insert trigger serializes the per-owner ten-draft cap; immutable college/config/profile snapshot metadata and monotonically advancing revisions protect updates. All persisted statuses are constrained to `draft`. Missing required preparation fields may be saved; invalid nonempty values are rejected.

APIs:

- `GET /api/college-application-drafts`: current owner's saved drafts and validation state.
- `POST /api/college-application-drafts`: prepare one to ten distinct, saved, currently supported recommendation selections. Requires owner/profile/recommendation revisions.
- `PUT /api/college-application-draft`: edit only that owner's fields using an expected draft revision. Returns field-specific errors for invalid nonempty values.
- `DELETE /api/college-application-draft`: remove only that owner's referenced draft with an expected revision.

Drafts contain personal data, so they are never written to localStorage or URLs. Browser pages bind the loaded owner; an account change clears/locks the screen. On returning to a hidden tab, private content stays hidden until account verification succeeds. An unsaved-edit warning protects navigation. Saving one college preserves edits in other draft forms. Draft exports/downloads are not introduced.

Official handoff links are retrieved afresh from the published college detail API rather than trusting a private snapshot. They contain no student values and use HTTPS plus `noopener noreferrer`. Current portal coverage is historical IITM PG information, not proof of an open cycle. Missing portals link to sourced college details instead. Handoff does not populate external forms.

## Operations and validation

No new dependency, environment variable or API key is needed. Existing Supabase publishable transport, verified sessions, active-session RLS, origin checks and request limits remain in use. No service key is used for student draft operations.

Run `npm run test:backend`, `npm run build`, and the existing combined suites. `backend/applications.live-test.cjs` uses existing synthetic accounts, snapshots their profile/state in ignored QA fixtures, and supports `--restore`. `backend/applications-boundary.live-test.cjs` temporarily exercises ten-draft limits and cleans its fixtures in `finally`. Both are excluded from deployment. Never run these helpers against real student accounts.
