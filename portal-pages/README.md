# Portal interface review

See ../PHASE_7_REPORT.md for scope, tests and release blockers.

Run `python build.py` and `python preview.py` from the project root. Normal routes preserve original client configuration and auth gates. No local fake sign-in exists.

`python portal-pages/fixture-preview.py` is a separate port-4174 sample-only test server. It exercises only the original published demo branch, adds a TEST FIXTURE warning and rejects submissions. It is excluded from dist; never deploy it or share its sample referral links.

Edit portals.css/portals.js for presentation; generated pages are produced from references/portals by prepare.py. Keep original Clerk configuration, scripts, API paths, redirects and data contracts intact. Real parent/partner ownership checks require staging accounts and original server code.
