# College details and comparison maintenance

Phase 6 adds public published-college reads, 100 stable generated college profile routes and a generic lookup route for future imported IDs. The existing 11-section navigation remains intact. New records added to `college-data/colleges.json` receive static routes on the next build; backend-only records use the generic `colleges?id=...` profile.

Apply `backend/college-details.sql` once through a privileged migration. It adds an optional `details` JSON object to `india_colleges`; existing publication RLS remains effective. No student data, authentication, application submissions or account permissions are changed. The migration has been applied to the Unithink Supabase project.

Maintain reviewed optional facts in `college-data/detail-enrichment.json`. Each fact needs an official source title, HTTPS URL and checked date. Keep programme scope, source/data years, fee periods and historical dates explicit. Do not fill unknown values. Supported optional keys are listed in `college-data/import_details.py`.

Generate a merge-only SQL import:

```
python college-data/import_details.py --input college-data/detail-enrichment.json --output qa/college-details-import.sql
```

Review that SQL and apply through a privileged migration. It merges only supplied detail keys, preserving other existing details. It does not insert colleges, republish withdrawn records or edit private student records. Nested arrays/objects supplied for a key replace that key, so retain all reviewed entries when revising it. The original college import continues to preserve this separate details column.

Public endpoints (no private profile/session data):

- `GET /api/college-profiles` — published index and profile URLs.
- `GET /api/college-details?id=...` — one published profile, 404 for unavailable records.
- `GET /api/college-comparison?ids=...` — one to five distinct IDs, explicit missing IDs, request order preserved.

Comparison selections contain only public college IDs in `ut-college-compare-v1`, browser-local and shareable by URL. Shortlist reuses the existing browser-local module. Neither is claimed to sync to an account. Application planning remains separately account-backed with its existing ten-college limit.

Apply Now links only to a stored sourced official programme portal. A historical portal is explicitly not evidence of an open cycle; there is no external application submission integration. Missing portals disable the action. Existing abroad and legacy directories remain accessible but are not falsely promoted into verified detail records.

Tests: `npm run test:college-details`, `npm run test:backend`, `npm run test:college-ai`, `npm run build`. The excluded local live test reads only public data; no real student records are touched. No new dependencies or environment variables are required.
