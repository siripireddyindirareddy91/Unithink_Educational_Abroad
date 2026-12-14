# Application review and submission operations — Phase 8

## Production status

No authorized college submission adapter exists in this repository. Production therefore supports full local review, private documents and an explicit official-portal handoff only. The application remains unsubmitted, and no external reference number is generated. The existing college-specific preparation mappings are not official form schemas or verified required-document lists.

`applicationAdapters` is an in-process test dependency for `createHandler`, accepted only with `NODE_ENV=test`; the default is empty, and production ignores injected adapters. There is no HTTP flag, environment JSON adapter, arbitrary endpoint input or public mock-success route. Tests inject authorized sandbox objects and store outcomes only in an in-memory fake service. Do not enable real submissions by relabelling an unsupported portal as authorized.

A future production integration needs separately reviewed authorization, official field/document definitions, programme/cycle scope, an allowlisted server adapter and provider confirmation semantics. This phase's sandbox contract (`authorized`, `mode=sandbox`, `requiredDocuments`, `submit`) demonstrates the workflow without shipping a fake live integration. No browser automation, OTP/CAPTCHA/MFA bypass, college credential collection or payment automation is included.

## Schema and storage

Apply the additive migrations represented by `backend/application-review.sql` and `backend/application-document-identity.sql` to a fresh environment. They have been applied to the existing Unithink project as `college_application_review_phase8` and `college_application_document_identity_phase8`.

- `college_application_documents`: owner-only metadata; category/name/path/type/size/identity immutable after insertion. Pending files cannot be attached. Allowed PDF/JPEG/PNG, 1 byte–10 MB. Actual size and file signatures are checked by the server. This does not certify malware safety, authorship or academic authenticity.
- Private bucket `college-application-documents`: owner-folder insert/select/delete with active sessions. No public reads, guardian inheritance, upsert or file-overwrite policy. Existing `student-documents` and its policies are untouched.
- `college_application_document_links`: one document per college/category with recorded consent. Matching category, same owner and uploaded status are required. A replacement is a new upload plus explicit per-college consent, preserving other colleges' choices. Revocation detaches without deleting the library file.
- `college_application_events`: private activity and receipt data. Ordinary authenticated clients can insert only handoff-required events with no reference, response or completion timestamp. Integration receipts are written only with server privileged transport after an adapter response. Clients cannot forge submitted receipts. Unique snapshot/kind keys reserve idempotent attempts. Actual provider references are optional and never invented.

Review rechecks attached storage objects, validation, profile/recommendation revisions and sourced portal availability. A SHA-256 fingerprint covers the saved answers/config/revision, account profile/preferences revisions, attachment IDs/consent/file state, portal and integration context. Editing/deleting/replacing/revoking changes the fingerprint and invalidates confirmation. All six checklist values and explicit confirmation are required again on the server. The fingerprint is not an authentication credential; verified identity, origin checks and RLS remain authoritative.

## Endpoints

- `GET /api/application-documents`: current owner's private library and consent links.
- `POST /api/application-document-upload`: prepare signed upload or finish after size/signature verification.
- `GET /api/application-document-url?id=...`: owner-only preview signed for 60 seconds.
- `DELETE /api/application-documents`: explicitly confirmed file deletion through the Storage API, followed by metadata deletion and attachment cascade. Failure does not claim success.
- `PUT /api/application-document-link`: explicit consent to attach/replace one category for one college and expected draft revision.
- `DELETE /api/application-document-link`: revoke that college/category's reuse consent.
- `GET /api/application-review?collegeId=...`: complete saved preview, document state, missing/invalid fields, eligibility caveats, checklist, fingerprint, sourced portal and activity.
- `POST /api/application-submit`: validates owner, current fingerprint, six confirmations and explicit intent. Unsupported integrations only permit `action=handoff` and leave status `handoff_required`. No personal values are placed in the external URL.

Supported sandbox testing reserves an activity before calling the adapter. Only explicit provider confirmation yields `submitted`; definitive rejection yields `failed`; OTP/CAPTCHA/MFA/payment yields `requires_action`; timeout/ambiguous output yields `uncertain`. A prior started, uncertain, verification-required or submitted integration attempt prevents another automatic request even after the draft changes. Do not retry an uncertain real-world operation without provider verification. No automatic payments occur.

The existing `SUPABASE_SECRET_KEY` server setting is required before any supported adapter attempt can reserve/store privileged receipts. Missing secure storage stops before an external request. Unsupported handoff and document operations use existing authenticated transport and need no new environment variables or dependencies. The current production adapter registry remains empty regardless of key availability.

## UI and privacy

The existing application and autofill pages contain full saved previews and review buttons; the existing College AI Documents route contains the private manager. Existing portal records remain separate. All categories are preparation categories, not invented official requirements. Students can edit in the existing draft form before reviewing again. Missing-field checks cannot be bypassed by ticking the checklist.

The exact final question is followed by Go Back and Edit, Save as Draft and Confirm & Submit. Unsupported submission stays disabled; a separate handoff action records only that handoff and presents an HTTPS official link. The preview stays available for manual transfer. No applicant data is appended to that link.

Private data is not saved to localStorage, route URLs or static HTML. Account binding and visibility checks clear/hide private content when the account changes. Preview links expire after a minute; close/reset removes the preview DOM. Native dialogs provide modal focus behavior; responsive layouts and existing focus styling are retained.

## Testing and cleanup

Run the existing build and Node suites; the new files are included in `build.py` and release verification. `backend/application-review.live-test.cjs` and `application-review-security.live-test.cjs` are excluded from deployment and operate only on the existing named synthetic QA fixture. They never submit to a college. The upload helper has `--cleanup`; the existing Phase 7 helper restores its synthetic profile and planning state with `--restore`. Never point these helpers at real student accounts.

Mock successes/reference strings are synthetic and confined to test memory; none is written as a real college submission. Test cleanup removes storage objects through the Storage API, not raw SQL against storage metadata. Existing file retention/account-deletion operations remain an operational responsibility; no background purge job was introduced.
