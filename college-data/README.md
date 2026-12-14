# Maintaining the India college database

The state discovery route `/study-in-india/college-ai/states` reads the actual Supabase-backed API. The older India/abroad map and spreadsheet catalogues remain separate; they are not silently promoted to verified records.

## Initial coverage

The reviewed seed is the official NIRF **Engineering 2025 top-100** table (report section 9.10). It contains 100 institutions across 25 of the 36 supported regions. The remaining 11 regions correctly show empty results. This is not all colleges in India, not all NIRF categories, and not a claim that 2025 is the latest available edition. Tied ranks are retained.

All 100 identity/location/ranking records have their official report URL, edition and check date. Enrichment is intentionally limited: IIT Madras has sourced government status, official website/admission information, UG/PG programme details, one historical tuition figure and a dated placement cohort; VIT has sourced private status, official website and a historical NAAC award with current validity unverified. The other records retain unknown details. No UGC recognition or AICTE approval is inferred from NIRF participation.

## Database and API

`backend/india-colleges.sql` is the complete additive setup for a fresh environment after the existing backend schema. Three applied migration steps established the tables/RPCs, preservation safeguards and optional unranked imports. `backend/india-colleges-maintenance.sql` contains the final replacement import/metadata functions for an already-created catalogue. Do not rerun CREATE TABLE bootstrap statements on an existing database.

Tables: `india_regions`, `india_colleges`, `india_college_rankings`. Source-specific course, eligibility, fees, accreditation and placement details use structured JSONB with provenance. Ranking category/year are separate keys. Public readers can SELECT only published factual records; anonymous/authenticated writes are not granted. The import RPC is available only to the privileged maintenance role, uses SECURITY INVOKER and never consumes frontend uploads.

`GET /api/india-colleges/meta` returns supported regions, coverage and verified filter options. `GET /api/india-colleges?state=tamil-nadu` returns at most five records. Optional query fields are `type`, `city`, `course`, `specialization`, `level`, `maxFee`, `feeBasis`, `feeYear`, `category`, `year`, `mode`, `offset`. `mode=ranked` uses a single NIRF category/year; `mode=directory` is alphabetical, not a recommendation. No private student tables or account credentials are queried.

A programme must satisfy course, specialization, degree and fee filters together. Unknown attributes remain visible without detail filters, but are excluded if they cannot substantiate the selected filter. Fees are rupees, with an explicit academic year and tuition basis; no annualization or other-charge estimate is invented.

## Reviewed imports

1. Obtain an official source, inspect the actual table/claim and record the check date. Domain approval alone does not prove a fact. This run encountered HTTP 403 on direct NIRF downloads, so the committed source is a **factual extracted table excerpt** from the readable official report, not a pretend original PDF download.
2. Preserve the existing record ID when updating a college. Initial IDs are hashes of its source name and canonical region; review name changes and aliases manually to avoid duplicate institutions across editions. Never reuse a rank as a permanent ID.
3. Add field-specific evidence in `enrichment.json` or a reviewed structured record file. Unknown website/admission links are `null`; unknown lists are empty. Do not guess fees, approval, placement outcomes or ownership from names. Distinguish an accreditation award year from its current validity.
4. Validate and emit an SQL import locally. Example for the current reviewed table:

    python college-data/import_nirf.py --input college-data/sources/nirf-2025-engineering-excerpt.html --year 2025 --category Engineering --source-url https://www.nirfindia.org/nirfpdfcdn/2025/pdf/Report/IR2025_Report.pdf --checked-on 2026-12-14 --enrichment college-data/enrichment.json --output college-data/colleges.json --sql-output qa/college-data-import.sql

5. For additional sourced colleges, including **unranked** ones, use `python college-data/import_records.py --input reviewed-records.json --sql-output qa/college-data-import.sql`. Use the object shape in `colleges.json`; `ranking` may be `null`. Each source requires a title, HTTPS official URL and check date. An unranked record needs official identity evidence and appears only in directory mode. No synthetic example is inserted by the tool.
6. Review generated differences and apply SQL through the existing privileged database maintenance connection. Credentials stay in secure server/tool configuration. The CLI does not execute remote SQL or accept a browser-supplied service key. Normal builds perform offline validation only.
7. Run `npm run test:college-data`, `npm run test:backend`, the optional read-only `node backend/india-colleges.live-test.cjs`, and `npm run build`.

Imports upsert by stable ID and category/year without deleting older ranking editions. Unknown/empty incoming fields preserve previously enriched values, and withdrawn unpublished records stay unpublished. Non-empty rich arrays replace their prior reviewed version, so supply the complete reviewed programme/accreditation/placement list. Removing an incorrect existing claim or republishing a withdrawn record requires an explicit audited maintenance edit; an empty incoming list is not a delete instruction.

`regions.json` is the canonical 28-state/8-UT registry. Pondicherry is explicitly mapped to Puducherry; Jammu and Kashmir and Ladakh are separate UTs, and Dadra and Nagar Haveli and Daman and Diu is one UT. The ambiguous old spreadsheet label Jammu is not silently used as the canonical state registry.

## Data refresh and limitations

`checked_on` records when a source was reviewed, not the academic year of its facts. The UI shows ranking year, fee year, placement cohort and accreditation award date separately. Rebuilding does not update check dates automatically. Validate a newer official edition before adding it, keep source evidence, and do not treat a working historical admission page as an open application cycle.

Sources: [NIRF official 2025 report](https://www.nirfindia.org/nirfpdfcdn/2025/pdf/Report/IR2025_Report.pdf), [MHA official report / UT section](https://www.mha.gov.in/sites/default/files/AREnglish_24032026.pdf), plus the institution sources in `enrichment.json`.

Phase 5 recommendation eligibility policies are curated separately in `recommendation-rules.json`. College rank alone does not establish a personalized match. See `backend/recommendations-configuration.md`; validate policies using `python college-data/recommendation_checks.py`.
