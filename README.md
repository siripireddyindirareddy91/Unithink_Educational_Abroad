# Unithink_Educational_Abroad

Unithink website UI enhancements based on the supplied Stitch screens. Includes
717 captured public routes, 36 layout families, source presentation layers,
preservation checks, design references, and the generated `dist/` review build.

The site now includes a new Supabase-backed server implementation for authentication, enquiry storage, saved assessments and private documents. Razorpay order/verification/webhook code is implemented but awaits owner keys. Administrator email and notification configuration were deferred by the owner. See [backend setup and verification](backend/README.md). The original `unithink.in` host has not been moved.

## Build and review

Requires Python 3 and Node.js; no third-party packages are required.

```sh
python build.py
python preview.py --port 4180
```

The full build runs the existing preservation and presentation checks. Commit
the regenerated `dist/` together with source changes. Vercel verifies and serves
the committed output with `node deployment/verify-output.cjs`. Unknown routes and
APIs are not converted into successful homepage responses. The review deployment
has a `noindex, nofollow` response header; original canonical metadata is retained.

The old static preview and labelled portal QA fixture are never production backends. The new local backend harness uses synthetic accounts only and is excluded from deployment.
Secrets, local Vercel account bindings, environment files and caches are ignored.

## Documentation

- [Page layouts and validation](STITCH_PAGE_LAYOUTS_REPORT.md)
- [Every route and its Stitch reference](stitch-layouts/route-screen-map.csv)
- [Architecture audit](PROJECT_AUDIT.md)
- [Backend dependencies](BACKEND_INTEGRATIONS.md)
- [Production migration requirements](DEPLOYMENT_PREPARATION.md)
- [Environment review](ENVIRONMENT_REVIEW.md)

## Deployed review site

- Website: https://unithink-education-stitch.vercel.app
- Vercel project: https://vercel.com/resume-projects3/unithink-education-stitch
- Deployment record: [VERCEL_DEPLOYMENT.md](VERCEL_DEPLOYMENT.md)

The public review URL is live. The existing `unithink.in` domain was not moved.

## Premium interface refresh

The shared palette and page treatments are in `visual-updates/premium.css`; `python build.py` packages them across all existing routes. The India explorer has a dedicated desktop/mobile composition. See [premium release and QA coverage](qa/PREMIUM_RELEASE.md).

The homepage and Study Abroad also have distinct structural layouts in `visual-updates/compositions.py` and `compositions.css`. See [layout release and feature checks](qa/HOME_ABROAD_LAYOUT_RELEASE.md).

All remaining routes now receive purpose-specific structural folios: service dossiers, calculator workspaces, article outlines, destination and institution covers, editorial collections, and protected portal navigation. See [remaining-page release and checks](qa/REMAINING_PAGE_LAYOUT_RELEASE.md) and the [717-route composition inventory](qa/page-folios.json).

The latest Stitch completion pass adds explicit Home navigation, fixes the mobile menu icon, refines the homepage and editorial sections, introduces a navy footer, and bundles 33 additional approved photos locally. See [Stitch completion release](qa/STITCH_COMPLETION_RELEASE.md).

The site-wide scrolling review fixes tall calculator/journey panels, stretched pricing navigation and the completed-assessment progress overlap, with additional Stitch section refinements. See [scrolling review and coverage](qa/ALL_PAGES_SCROLL_REVIEW.md).
