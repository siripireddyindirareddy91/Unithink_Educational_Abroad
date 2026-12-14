# Resume profile configuration

The Phase 3 workspace is `/study-in-india/college-ai/resume`. It uses the existing vendored PDF.js 6.5.438 reader and bounded DOCX ZIP/XML reader in the browser. Files stay on the device; only a student-confirmed structured profile is saved. No new parsing dependency is installed. Scanned PDFs require OCR outside this feature.

The existing Node API verifies Supabase identity and an active session for profile reads, saves and optional AI requests. `backend/college-profile.sql` is the additive schema extension applied to the existing Unithink project through migration `college_student_profiles_phase3`. For another environment, apply that SQL once after the original schema and active-session functions. Do not rerun the original bootstrap schema against an existing database.

Optional server-side environment variables:

- `COLLEGE_AI_PROVIDER=openai` enables the supported adapter. Leave unset to use the local fallback.
- `COLLEGE_AI_API_KEY` is a server-only OpenAI API key. Add it through deployment environment settings; never add it to public HTML, build substitutions, Git or chat.
- `COLLEGE_AI_MODEL` is the model identifier selected by the account owner. It must support Chat Completions JSON-object output. No paid model is selected automatically.

The adapter uses the fixed HTTPS OpenAI endpoint, a 12-second timeout, a 6,000-token output cap, `store:false`, explicit user consent, authenticated access and existing per-instance API rate limits. `store:false` is not a zero-retention guarantee; provider data policies and organization settings still apply. An unavailable provider or invalid output returns a clearly labelled fallback. Source excerpt checks reject unsupported values but do not certify semantic correctness. Students must review every field.

`GET /api/resume-parser` returns availability only. `POST /api/resume-parser` accepts resume text with explicit AI consent. Raw resumes and extracted source text are not written to the database or application logs. `GET /api/college-profile` returns only the current owner's profile and revision. `PUT /api/college-profile` requires the expected owner ID, revision, reviewed profile and explicit confirmation. An atomic invoker RPC and RLS enforce ownership and prevent stale overwrites. Parent/partner access to this new table is not granted.

The profile has `schemaVersion:1`, personal details, three academic levels, experience lists, preferences and server-generated review metadata. Missing details remain empty; grades are not converted or inferred. Academic verification is explicitly separate from student confirmation. Unsaved drafts live only in page memory, with a navigation warning. A refresh restores only a previously confirmed server save after the user chooses Load.

Tests: `npm run test:backend`, `npm run test:college-ai`, `npm run test:resume`; full generation and preservation checks: `npm run build`. The optional `node backend/college-profile.live-test.cjs` reads the existing ignored synthetic QA credential file privately and tests only those accounts. It must never target real student credentials. The helper is excluded from deployment.

References: [Supabase RLS](https://supabase.com/docs/guides/database/postgres/row-level-security), [OpenAI Chat API](https://developers.openai.com/api/reference/resources/chat), [OpenAI data controls](https://platform.openai.com/docs/guides/your-data).
