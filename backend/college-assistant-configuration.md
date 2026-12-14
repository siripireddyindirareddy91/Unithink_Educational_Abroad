# Grounded College Assistant — Phase 10

`/study-in-india/college-ai/assistant` is now connected to `GET/POST /api/college-assistant`. This is explicitly **rule-based grounded retrieval**, not a generative model, independent academic verification or an admission-probability engine. No questions, conversations, profiles or raw resumes are sent to a third-party AI service by this assistant, and no chat history is persisted.

The six supported question families retrieve current owned/sourced records:

- Profile matches and missing eligibility: reuse the existing recommendation engine and its current policy caveats. Results stay capped at ten, with fewer when evidence is limited.
- Preferred courses: retrieve published course records matching saved preferences. Only sourced offerings are listed, at most ten; missing catalogue coverage is explicit.
- Documents: explain the private preparation categories and the absence of authorized official document schemas. Categories are never declared mandatory for every college.
- Incomplete applications: inspect required preparation fields and validation in current owner drafts. Complete preparation is not official application/document completion.
- Shortlist comparison: up to five public database IDs, supplied from browser-local shortlist/comparison state. Published sourced records only; unavailable/legacy IDs do not become verified facts.

Unsupported questions, credential requests and requests about another student receive an explicit unsupported response. The backend accepts no client-supplied profile, answers, database query, provider endpoint or user override. It verifies the actual session and current owner. Questions are bounded to 500 characters, IDs are validated/deduplicated/capped, unknown fields rejected, queries owner-scoped and public college rows filtered to published. All UI content is inserted as text; source links require HTTPS and private data is not placed in URLs/localStorage.

The assistant uses existing confirmed-profile storage and private draft APIs; Phase 10 adds no database table or migration. Optional resume-AI settings are separate and do not activate a generative assistant. Enabling paid or external AI would require separately reviewed behavior, server configuration and specific student consent; nothing is enabled silently.

Navigation now connects confirmed profile → preferences/recommendations → preparation/review → tracking, with the assistant accessible throughout. Existing section routes remain intact. Files: `backend/college-assistant-engine.cjs`, `college-assistant.cjs`, `college-assistant.test.cjs`, and `college-ai/assistant/*`. Run `npm run test:college-assistant`, `npm run test:backend`, and `python build.py`.

The excluded `backend/college-ai-final.live-test.cjs` prepares a private snapshot of the existing synthetic account, verifies browser-created end-to-end data, and restores it with `--cleanup`. Before cleanup, remove only the captured owner's final tracking fixture using a privileged query guarded by the exact synthetic profile identity and expected row count. It must never target real accounts. The excluded performance helper performs read-only latency samples and does not establish a production SLA.
