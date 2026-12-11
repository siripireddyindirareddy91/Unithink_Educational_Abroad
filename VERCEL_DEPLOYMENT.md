# Vercel deployment â€” 10 December 2026

The user explicitly authorized GitHub publication and Vercel deployment, then confirmed that original application source is unavailable. The updated public-site UI was deployed without claiming missing server integrations work.

- Website: https://unithink-education-stitch.vercel.app
- Vercel project: https://vercel.com/resume-projects3/unithink-education-stitch
- Immutable deployment: https://unithink-education-stitch-lbxglzruj-resume-projects3.vercel.app
- Deployment ID: `dpl_Gf5HpXKpT55kgc57iCJR6RoSkd6S`
- Status observed: READY
- Target: production URL of the separate review project
- GitHub: https://github.com/siripireddyindirareddy91/Unithink_Educational_Abroad
- Deployed website source commit: `65e2692`

## Code publication

Preserved the repository's existing README commit and pushed the complete updated website, generated 717-route build, presentation source, reference captures, checks and reports to `main`. Environment files, local Vercel account bindings, credentials, caches and runtime logs are excluded. Vercel generated a local environment file during linking; it remains ignored and its contents were not read or published.

## Deployment configuration

`vercel.json` serves `dist/` using the dependency-free Node verification command `node deployment/verify-output.cjs`. The generated build is committed to Git. Rebuild with `python build.py` and commit source and output together before future deployments. The verifier checks all 717 layout assignments, packaged stylesheet equality and absence of the local fixture in output. Only `dist/` is served; review scripts and reference source are not public website routes. Response headers prevent indexing this duplicate review site.

The existing `unithink.in` DNS, host and backend were not modified. Unknown routes and APIs are not rewritten to a successful homepage. Local QA servers and labelled sample-data fixtures were not deployed.

## Verification

- Deployed HTTP smoke checks: 36/36 layout families returned 200 with the assigned layout and noindex header. Evidence: `qa/vercel-route-smoke.json`.
- Browser verification: homepage rendered with new origin-local CSS, all four hero images loaded, no horizontal page overflow at the observed 644px viewport.
- Existing local build evidence: 2,103 checks plus five new layout contracts passed in the previous implementation pass. The Vercel build ran its own committed-output verification successfully.
- No lead, referral, upload, authentication or payment transaction was submitted during verification.

## Remaining limitations and future publishing

The public UI and available original browser-side tools are deployed. Authentication, database, server-side assessment saves, private account ownership, uploads, lead/report delivery and payment verification are not implemented by this static deployment. The original production Clerk configuration rejects this separate domain; it was not bypassed. `qa/readiness.json` retains NOT_READY_FOR_PRODUCTION for replacing the original application.

Vercel's automatic GitHub connection failed because its GitHub integration lacks admin/write access to this repository. The direct Git push succeeded through local Git credentials and the direct CLI deployment succeeded. Future CLI releases can use `vercel deploy --prod --scope resume-projects3` after rebuilding. To enable automatic deployment, the repository owner must grant the Vercel GitHub integration access and connect this repository in the project's Git settings. No account permissions were broadened by this task.

## Current release â€” 11 December 2026

The historical static-only limitations above describe the first deployment. The current build has a real Supabase-backed API for login, enquiry storage, assessment persistence and private documents; the synthetic-account regression suite passes 22 checks. Owner payment keys and administrator/email configuration are still pending. See backend/README.md and qa/readiness.json for current requirements.

The remaining-page release adds structural compositions across 45 page families and all 717 routes. See qa/REMAINING_PAGE_LAYOUT_RELEASE.md for scope and checks. It preserves the existing custom-domain separation and review-site indexing restrictions.

Latest READY deployment: `dpl_66hfqBh2ydwEJTzJak1WmWUvuQC8` — https://unithink-education-stitch-biozec2jv-resume-projects3.vercel.app, aliased to https://unithink-education-stitch.vercel.app.

Latest Stitch completion deployment: `dpl_4dbxKow5wk2yMoUpNFoHbBHWzvrk` — https://unithink-education-stitch-g9pjlfv85-resume-projects3.vercel.app (READY), aliased to the existing review URL. Includes Home navigation, fixed mobile-menu icon, refined page sections/footer and 80 verified local assets. See qa/STITCH_COMPLETION_RELEASE.md.

Study Abroad scroll correction: `dpl_8S1VhrnRkdWYp9yQBpuW4jEMb5w3` (READY), https://unithink-education-stitch-miys537gf-resume-projects3.vercel.app, aliased to the existing review URL. See qa/ABROAD_SCROLL_FIX.md.

Site-wide scrolling release: `dpl_7pHefgptHQRvy8yrkfciVBmF1iEe` (READY), https://unithink-education-stitch-9s7dano4u-resume-projects3.vercel.app, aliased to the existing review URL. See qa/ALL_PAGES_SCROLL_REVIEW.md.
