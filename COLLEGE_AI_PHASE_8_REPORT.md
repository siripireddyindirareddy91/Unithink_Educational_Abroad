# COLLEGE AI PHASE 8 — Review, documents and submission workflow

Date: 14 December 2026. Phase 8 only. No real college applications, payments, deployment or GitHub push.

## Completed workflow

The existing application/autofill pages now provide a Review application action for every saved college draft. The preview displays all 35 configured answers grouped into personal information, academics, selected course and college-specific answers, with missing values explicit. It includes uploaded/attached documents, consent, validation errors, current eligibility caveats, profile-change warnings and private activity history. Unsaved edits must be saved before review; edits after review invalidate it.

All six requested checklist confirmations are present and enforced again by the backend. Continue is disabled until preparation validation passes and every box is checked. The final dialog displays exactly:

> Are you sure you want to submit your application to [College Name]?

It includes **Go Back and Edit**, **Save as Draft**, and **Confirm & Submit**. A separate explicit portal-handoff action is available for unsupported colleges. Missing required preparation information blocks continuation even if every checkbox is checked. Official requirements are not assumed to match the preparation checklist.

## Honest submission behavior

No authorized external college API or official form schema is configured. Therefore **production external submission remains unsupported and Confirm & Submit stays disabled**. The workflow prepares a verified official link where available and keeps the complete preview available for manual transfer. It does not populate external forms or put applicant details/documents into the URL. Missing/unpublished portals are blocked. The current IITM link retains its historical programme/cycle caveat.

Unsupported activity is recorded only as `handoff_required`, with no external reference or submitted timestamp. The website does not claim to know what a student subsequently does on the external portal. No college portal was opened to submit a real application during testing.

Reusable server submission handling and secure receipt storage are implemented and tested with isolated mock adapters. Success requires explicit provider confirmation; actual optional references and sanitized response details/timestamps are retained. Rejection, uncertain outcomes and verification/payment requirements remain distinct. Receipt reservation/idempotency prevents repeated automatic requests, including after an uncertain result with a changed draft. OTP, CAPTCHA, MFA and payments always require the student's own action. No college password fields or credential workflow were introduced; submission payloads reject unsupported credential keys.

Mocks are injected only in test processes, ignored in production, and never accessible through HTTP flags or browser configuration. Synthetic success/reference values stay in memory, never in real submission records. A future real integration requires authorization, official field/document definitions, a reviewed adapter and secure server receipt configuration; this phase does not pretend those dependencies exist.

## Document management

Added an owner-only application library supporting the nine requested categories: resume, 10th marksheet, 12th marksheet, degree marksheets, graduation certificate, entrance scorecard, identity proof, photograph and other documents. Accepted formats are PDF, JPEG and PNG, up to 10 MB each. Existing Phase 3 PDF/DOCX resume parsing remains unchanged; DOCX is not added to this application-document bucket.

Students can upload, obtain a private preview, replace a college attachment, delete a file, revoke an attachment and reuse a library file with explicit college-specific consent. Replacement uploads create a new immutable file; each college's attachment changes only when explicitly selected and consented. Other colleges retain their existing attachments. Deleting a library file removes its college links and invalidates existing reviews. Size and file signatures are checked; this does not certify malware safety or document authenticity.

The existing College AI Documents route now exposes the manager. Existing portal documents and their access policies are untouched and separately linked. The new bucket has no public or guardian-inherited access. Preview links expire after 60 seconds. No private draft or document values are stored in browser localStorage, static HTML or route URLs.

## Backend changes

Applied additive migrations:

- `college_application_review_phase8`: owner-private document metadata, consent links, activity/receipt table, private storage bucket and RLS.
- `college_application_document_identity_phase8`: immutable file identity so consent cannot silently refer to changed content/category metadata.

New endpoints handle document listing/upload completion/preview/deletion, consent attach/replace/revoke, complete review and explicit submission/handoff. Existing draft/profile/authentication/upload/payment APIs remain intact. Server authentication, owner checks, origin checks, active-session RLS and bounded metadata are reused.

Normal authenticated users can record only handoff-required activity with no provider response/reference. Privileged server transport alone can store integration outcomes; this path checks secure receipt configuration before making a supported external request. No new dependency or environment variable is required for the delivered document/review/handoff experience. The existing server-only Supabase secret setting would be required for a separately authorized submission adapter; the production adapter registry remains empty.

## Validation results

- **139 Node tests passed, 0 failed, 0 skipped**, including all existing suites. Thirteen new tests cover review fingerprints/checklists, missing/invalid data and required sandbox documents, mock confirmed success, definitive failure, unsupported handoff, duplicate/uncertain outcomes, OTP/CAPTCHA/MFA/payment handling, credential rejection and file signatures.
- Mock successful, failed and unsupported scenarios were exercised through the server workflow using in-memory fake persistence and synthetic profiles. No real submissions were made.
- Live synthetic-account tests passed actual private PDF upload, signed retrieval/preview, owner isolation, explicit consent, replacement, revocation, physical object deletion, stale review rejection, unsupported-only handoff and duplicate protection.
- Live negative security tests passed: a client-forged submitted receipt was denied, another account could not read events or sign documents, anonymous file access was denied, document identity could not be silently edited, and a falsely labelled PDF was rejected and could not be attached. The invalid object was removed.
- Browser tests passed full 35-field preview, all nine categories, actual upload, private preview controls, consent gating, replacement resets, deletion confirmation/cancellation, dedicated Documents route, account B's empty library, requested final question, Save as Draft, and unsupported submission disabled. Missing email blocked continuation despite all six confirmations; correcting and saving reset the review.
- Preview and confirmation were checked at 360, 390, 430, 768, 1024, 1280, 1440 and 1920 CSS pixels: no page-wide or dialog horizontal overflow.
- **Production build passed (exit 0)**, including preservation of 717 original routes, existing tools/content/portals, 11 dashboard routes, 101 college profiles/lookup and final output hash verification. The final combined suite was rerun after the last regression test addition.
- Supabase security advisor reported only the existing disabled leaked-password-protection warning; no new RLS finding. The pre-existing captured Clerk origin warning appeared on `/portal` during synthetic login; the new Supabase-backed review/document operations worked.
- **Cleanup complete:** all Phase 8 synthetic storage files were deleted, temporary draft/handoff records were removed, and the original synthetic profile/preferences/selection restored. No real student data was used.

Local ignored logs: `qa/college-ai-phase8-tests.log`, `qa/college-ai-phase8-build.log`. Browser summary: `qa/college-ai-phase8-browser.json`.

## Added files

`backend/application-documents.cjs`, `application-review-engine.cjs`, `application-review.cjs`, `application-review.sql`, `application-document-identity.sql`, `application-review.test.cjs`, `application-submission.test.cjs`, `application-review.live-test.cjs`, `application-review-security.live-test.cjs`, `application-review-configuration.md`; `college-ai/applications/review.html`, `review.mjs`, `review.css`; `qa/college-ai-phase8-browser.json`; this report. Live helpers are excluded from deployment; test PDFs/snapshots remain in the existing ignored QA fixture directory.

## Updated files/pages

`backend/server.cjs`, `college-ai/applications/client.mjs`, `college-ai/prepare.py`, `build.py`, `deployment/verify-output.cjs`, `vercel.json`, `.vercelignore`, regenerated `dist/college-ai/applications/*`, existing application/autofill/Documents pages and generated hash manifests. The full build refreshes existing artifacts across the site; pre-existing uncommitted work is preserved. No original route, authentication policy, business price, college data or payment logic was removed or replaced.

## Remaining dependencies and boundaries

Real external submission requires a genuinely authorized, supported integration and its current official schemas/requirements. College data and eligibility coverage remain limited to existing verified records; no missing criteria, required files, admission outcomes or reference numbers are invented. Unsupported colleges remain a manual official-portal workflow. No real submission, payment, deployment or Git push was performed. Stop after Phase 8.

Detailed maintenance contract: `backend/application-review-configuration.md`.
