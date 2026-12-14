# College AI Phase 3 — Resume Upload and Student Profile Extraction

Date: 14 December 2026 (Asia/Calcutta)

## Completed scope

Extended the existing `/study-in-india/college-ai/resume` route inside Unithink. No separate application, route removal, pricing change, college-data replacement, payment change or site deployment was performed. Existing uncommitted Phase 1/2 and resume-finder work was retained. The older India college-name matcher remains available in a labelled disclosure on the same page.

The new workspace provides PDF/DOCX file selection and native drag-and-drop, type/size checks, cancellation, private text extraction, a text-review/paste option, structured editable fields, source excerpts, missing/ambiguous/unverified/edited indicators, explicit confirmation, authenticated save, and explicit loading of a saved profile. New extraction/loading cannot silently replace unsaved fields. Version guards preserve edits made while asynchronous parsing/loading is pending. Unsaved changes trigger a navigation warning; only confirmed server saves can be restored after refresh.

## Parsing and structured data

Reuses the existing vendored PDF.js 6.5.438 reader and bounded DOCX ZIP/XML extraction. No parsing dependencies were installed. An optional `preserveLines` setting was added to the existing reader; its default behavior remains unchanged for the original finder. PDF source line endings improve academic section separation.

Limits: one file; 5 MB; 10 PDF pages; 120,000 extracted characters; existing DOCX XML/decompression and CRC safeguards. Invalid signatures, damaged archives, encrypted/unsupported content and unreadable PDFs are rejected by the existing reader. Scanned/image-only PDFs require OCR, which is explicitly unavailable; no imaginary text is generated. TXT remains supported by the original finder, while the new structured upload control accepts PDF/DOCX; text can also be pasted.

The version-1 profile contains 31 editable fields:

- `personal`: full name, email, phone, location.
- `education.tenth`, `education.twelfth`, `education.undergraduate`: institution, board/university, qualification, completion/graduation year, percentage, CGPA, explicit CGPA scale.
- `skills`, `projects`, `internships`, `certifications`: lists entered one item per line.
- `preferences`: preferred course and specialization, only when provided.
- `review`: server-generated confirmation timestamp and a statement that the data is student-confirmed, not independently verified.

The conservative rule-based fallback extracts explicit labels, academic section details and experience section text. Conflicting name/email or other explicit values are flagged as ambiguous. Unknown details remain blank; it does not infer CGPA scales, convert grades, guess preferred courses or invent qualifications. Unfamiliar layouts can leave more fields blank and require manual correction. Numeric grades, explicit scales, years, email, lengths and overall profile size are validated again on the server. The server projects only allowed fields: extra caller fields, raw resume text and supplied ownership/review metadata are not persisted.

## Optional AI configuration

The supported optional adapter is OpenAI, configured only through server-side deployment variables:

| Variable | Purpose |
| --- | --- |
| `COLLEGE_AI_PROVIDER` | Set to `openai` to enable the supported adapter; unset means fallback. |
| `COLLEGE_AI_API_KEY` | Server-only provider key; never placed in public assets. |
| `COLLEGE_AI_MODEL` | Account owner's chosen compatible model identifier; no paid model is selected automatically. |

The AI request requires verified authentication and separate consent to transmit the displayed resume text. The adapter uses a fixed HTTPS endpoint, a 12-second timeout, a 6,000-token output cap, JSON-object responses, `store:false`, and existing API abuse controls. Resume instructions are treated as untrusted text, and provider output is restricted to known fields. Values without supporting source excerpts are discarded. All accepted AI suggestions remain unverified and editable. Source checks do not prove semantic correctness; student review remains mandatory.

Missing configuration, provider failures, invalid JSON and unsupported values produce an explicitly labelled fallback, never a fabricated successful analysis. No live paid AI request was made; provider behavior was tested with controlled responses. `store:false` is not a zero-retention guarantee: provider policies and organization settings still apply, linked from the consent UI.

## Backend and database

New API endpoints inside the existing native Node handler:

- `GET /api/resume-parser`: availability only; no secrets.
- `POST /api/resume-parser`: authenticated optional AI parsing or labelled server fallback.
- `GET /api/college-profile`: verified current owner's saved profile, revision and owner binding; empty profile if none exists.
- `PUT /api/college-profile`: validates reviewed data, confirmation, expected owner and revision; performs an atomic save through the existing authenticated Supabase transport.

Applied additive migration `college_student_profiles_phase3` to the existing **unithink-education** Supabase project. Schema source is `backend/college-profile.sql`. Supabase CLI is not installed, so the existing connected migration tool was used; no CLI dependency was installed.

New table `public.college_student_profiles` has an owner foreign key, bounded JSON, revision and timestamp. Its RLS policy requires both matching `auth.uid()` and an active session, with both USING and WITH CHECK. Anonymous table/RPC access is revoked. The save RPC is SECURITY INVOKER with an empty search path. Conditional revision matching prevents stale tabs from overwriting a newer save. API owner binding rejects saving a draft after an account change. No parent, referral partner or administrator access to another student's new profile is implicitly granted.

Original `profiles`, `assessments`, documents, guardian links, existing permissions and payment tables were not modified. No original file, raw source resume text or extraction evidence is stored in the new table. No resume content is logged or put in localStorage/sessionStorage. Confirmation saves only the reviewed structured profile. Existing authentication, origin checks, secure production cookies, no-store responses and active-session verification are reused.

## Files changed

New sources:

- `college-ai/profile/parser.mjs`
- `college-ai/profile/parser.test.mjs`
- `college-ai/profile/client.mjs`
- `college-ai/profile/page.html`
- `college-ai/profile/styles.css`
- `backend/college-profile.cjs`
- `backend/college-profile.test.cjs`
- `backend/college-profile.live-test.cjs` (synthetic QA helper, excluded from deployment)
- `backend/college-profile.sql`
- `backend/college-profile-configuration.md`

Modified sources/configuration:

- `college-ai/prepare.py` — embeds the new profile workspace, preserves the old finder and packages profile assets.
- `college-ai/checks.py` — verifies the new UI IDs and accurate availability notices.
- `college-ai/README.md` — links to Phase 3 usage/configuration.
- `resume-colleges/read-resume.mjs` — opt-in PDF line preservation, default behavior preserved.
- `backend/server.cjs` — additive route delegation; original handler behavior retained.
- `backend/dev-server.cjs` — JavaScript MIME type for `.mjs` so the local authenticated preview runs the existing ES modules.
- `build.py` — includes new backend/parser tests and client syntax checks.
- `package.json` — includes parser tests in `test:college-ai`; existing `test:backend` wildcard includes the new backend tests.
- `vercel.json` — includes the new regression tests in the existing build verification command.
- `.vercelignore` — excludes the new live-test helper.

Generated artifacts:

- `dist/college-ai/profile/{parser.mjs,client.mjs,styles.css}`.
- Eleven College AI route pages: the resume page gains functionality; other dashboard pages receive accurate availability notices. Route URLs remain unchanged.
- `dist/resume-colleges/read-resume.mjs` and existing resume page hashes/cache references.
- Existing resume entry pages may gain a new reader/style hash during generation; original script preservation checks remain enabled.
- `qa/college-ai-build.json`, `qa/resume-colleges-build.json`, and routine existing build manifests are regenerated by their existing generators.
- `qa/college-ai-phase3-browser.json` records non-sensitive QA observations; console test/build logs remain ignored local artifacts.

Synthetic PDF/DOCX and invalid/boundary fixtures are in the already-ignored, deployment-excluded `qa/resume-fixtures/` directory. No credentials or user resumes were added to source control or public output.

## Tests and verification

- Combined Node suites: **87 passed, 0 failed**, no skipped/cancelled tests. Includes existing backend/payment/auth, resume, portal, shared-component, tool-safety tests and the new parser/API tests.
- New parser tests cover complete explicit academic details; incomplete resumes; conflicting extraction; correction/serialization; empty, short and oversized text; invalid grades/year/email; exclusion of unknown/raw fields.
- New API tests cover authentication, confirmation, owner binding, revision conflicts, unavailable storage, AI consent, valid source-grounded responses, hallucinated fields, invalid AI JSON, provider failure and honest fallback.
- Live backend tests using only the existing two synthetic QA accounts passed: confirmed save/reload; stale revision conflict; account-switch rejection; unchanged second-account profile; direct Supabase REST cross-account read denial; anonymous denial. No real accounts were modified. A clearly named synthetic QA profile remains only on the synthetic test account.
- Database verification confirmed RLS enabled, owner/active-session predicates in USING and WITH CHECK, no anonymous SELECT/RPC permission and a non-definer save function.
- Supabase security advisor reported no new table/function findings. It retains the existing Auth warning that leaked-password protection is disabled; no unrelated Auth settings were changed.
- Browser tests passed with actual synthetic PDF and compressed DOCX files: text extraction, undergraduate year, explicit CGPA/scale, skills/projects, editable values and labelled fallback.
- Browser rejection tests passed for invalid file extension, damaged PDF signature, empty PDF, >5 MB DOCX, image-only/no-text PDF and an 11-page PDF.
- Browser ambiguity/correction test showed conflicting names, a user-corrected status and protection against replacing edited fields.
- Browser authenticated save and refresh/load restored the synthetic profile and graduation year. Missing configuration correctly disabled optional AI assistance.
- The profile UI was measured at CSS widths 360, 390, 430, 768, 1024, 1280, 1440 and 1920 with no horizontal overflow. Normal browser workflows produced no console errors.
- Native drag/drop handlers use the same validated extraction path as file selection. File selection was exercised through the real browser chooser; a native desktop drag gesture was not automated.
- Full existing website build (`python build.py`, the existing `npm run build` implementation): **PASSED, exit 0**. Original 717-route preservation, shared assets/SEO/module checks, backend/profile tests, composition/folio checks, resume/parser tests, 11 dashboard route checks and final output-hash verification passed. The final deployment verifier was rerun successfully. No tests were disabled.
- Final packaged-output browser smoke test restored the confirmed profile and found no duplicate element IDs. Switching from synthetic account A to B in a second tab locked Save and Load in the original tab; repeated account checks could not bypass the lock. Clearing the page released it without deleting saved data.

## Remaining limitations and configuration

The deterministic fallback is intentionally conservative and can miss unlabeled or complex layouts. Manual entry/correction remains available. OCR, independently verified transcripts, recommendations, rankings and automated applications are outside Phase 3. An actual provider/model/key must be configured before real AI requests work; no credentials were assumed or exposed. Original files are not archived by this workflow; the existing authenticated document manager remains separate.

No production deployment or GitHub push was performed. Stop after Phase 3.

## Reference documentation reviewed

[Supabase RLS](https://supabase.com/docs/guides/database/postgres/row-level-security), [Supabase changelog](https://supabase.com/changelog), [OpenAI Chat API](https://developers.openai.com/api/reference/resources/chat). Detailed configuration is in `backend/college-profile-configuration.md`.
