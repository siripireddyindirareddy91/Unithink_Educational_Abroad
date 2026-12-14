# Application tracking operations — Phase 9

## Existing routes and data sources

`/study-in-india/college-ai/applications` now leads with My College Applications. The previous preparation/review/document workspace is preserved in a disclosure, and Continue links open the exact saved college draft at `/study-in-india/college-ai/applications/autofill#ap-draft-<college-id>`. No route was renamed. Existing portal application records remain separate and linked.

The dashboard reads owner-private tracking rows, saved drafts, selected recommendations, document metadata/consent links and Phase 8 protected receipts. Fresh published college data supplies official portal links and sourced dates. It does not synthesize college applications to fill ten cards. The production recommendation coverage from earlier phases remains unchanged.

New selections and drafts are synced automatically on initial load when there is capacity; a manual sync action is also available. The server derives candidates from actual current selected recommendations and existing saved drafts, never from client-supplied college names. Existing rows, manual notes and archived history are not overwritten by sync. Missing/unpublished candidate records are not invented. Archived records stay archived on subsequent syncs. Ten active records are allowed; archive to free capacity, then restore later if space exists. Archiving does not delete drafts, files or submission receipts.

## Status provenance and completion

All nine requested statuses are supported: Recommended, Shortlisted, Draft, Information Required, Ready for Review, Submitted, Under Review, Offer Received and Rejected. Automatic status uses actual saved preparation data; a protected Phase 8 submitted integration receipt is the only source of provider-confirmed submission.

Manual later-stage reports require explicit student attestation. If no provider-confirmed receipt exists, the student must enter the actual external submission date. Such reports, dates and references are always labelled student-reported/unverified; they do not submit anything or create a Phase 8 receipt. Actual receipt fields remain read-only and cannot be downgraded to preparation by manual editing. Unknown references/dates stay blank. Existing handoff-required events never become Submitted automatically.

Completion is the proportion of configured required preparation fields that are nonempty and valid, not official form completion. The dashboard shows the denominator and this limitation. Optional/unverified missing fields remain visible separately. Missing or invalid values produce Information Required; Ready for Review does not imply admission eligibility or external submission readiness. If a manually saved Ready for Review becomes inconsistent with current required fields or unavailable linked-file metadata, it is shown as Information Required until corrected. Physical file availability is reverified by the full Phase 8 review.

Document checklists display all nine categories with linked uploaded metadata and recorded consent. The official college-specific required-document list is not fabricated. Full preview, editing and attachment management continue through the existing Phase 7/8 workflow.

## Persistence and access control

`backend/application-tracking.sql` contains the final additive schema. Applied migrations: `college_application_tracking_phase9`, `application_tracking_india_dates_phase9`. The latter aligns reported-date validation with Asia/Kolkata, consistent with the backend's date-only alerts.

`college_application_tracking` is keyed by authenticated owner/college. Explicit grants plus active-session RLS permit only owner read/insert/update. Ordinary clients have no hard-delete grant. Inserts must relate to that owner's saved selection or draft. A trigger locks the owner's saved profile to serialize the ten-active-record cap, prevents identity/snapshot changes and requires monotonic revisions. The invoker sync RPC checks both profile and recommendation revisions, inserts new candidates atomically and preserves existing rows. Status/archive writes use expected revisions and owner binding. No security-definer workaround or new service key is used.

Snapshots retain the original college/course/application cycle. Current draft course is displayed when present. This is a one-record-per-college tracker, not a multi-cycle application-history system. A changed course or unknown cycle is not assumed to match old official deadlines.

Endpoints:

- `GET /api/college-application-tracker`: up to ten active records, archived history, completion, document checklists, source-labelled dates/references/receipts, pending sync count and in-page alerts.
- `POST /api/college-application-tracker-sync`: owner/profile/recommendation revisions; sync server-derived candidates without replacing saved updates.
- `PUT /api/college-application-status`: owner, college ID, expected revision, chosen status or Automatic, private note and optional explicitly reported external details.
- `PUT /api/college-application-tracker-archive`: expected revision and archive/restore flag. No draft/file/receipt deletion.

The dashboard stores no private tracking data in localStorage or URLs. Owner changes clear/lock it; hidden-tab private content stays masked until an account check succeeds. Student notes stay in the private database. Source college IDs in Continue hashes are public identifiers, not personal application details.

## Deadlines and alerts

The engine uses only valid sourced deadline entries with official HTTPS evidence and a last-checked date. A future alert requires exact saved application cycle plus course scope. Historical entries retain their original year and are labelled past. Mismatched/unknown course or cycle does not trigger alerts. Date-only calculations use Asia/Kolkata. No admissions dates are inferred from a different year, ranking or general college listing.

Alerts are on-screen while the dashboard is loaded, for matched sourced dates due today or within 30 days. No email, browser push, scheduled monitoring or background delivery is configured. Existing data currently contains historical 2026 IITM postgraduate dates; the test 2027 planning cycle correctly receives no alert. Positive future-alert cases use clearly synthetic unit fixtures, never production records.

## Commands and verification

Run `npm run test:backend`, `npm run test:college-ai`, the existing combined suites and `npm run build`. The build checks both tracker modules/tests and verifies generated dashboard assets. No new dependency or environment variable is required.

`backend/application-tracking.live-test.cjs` is excluded from deployment. It requires the existing synthetic QA profile/draft, asserts no pre-existing tracking data, and uses isolated internal database fixtures for multiple colleges/ten-record capacity. Fixture course labels explicitly say synthetic rather than claiming real offerings. It restores temporary selection changes in `finally` and never calls a college portal. After browser checks, use privileged cleanup scoped to the captured QA owner and guarded synthetic profile name to remove only the eleven created test rows, then run the existing `backend/applications.live-test.cjs --restore`. Ordinary user tracking records must never be targeted by that cleanup.
