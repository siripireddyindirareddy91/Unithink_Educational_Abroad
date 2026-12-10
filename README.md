# Unithink_Educational_Abroad

Unithink website UI enhancements based on the supplied Stitch screens. Includes
717 captured public routes, 36 layout families, source presentation layers,
preservation checks, design references, and the generated `dist/` review build.

This is a **static UI review deployment**, not the original server application.
Authentication, database, private documents, form delivery, saved server-side
assessments and payment verification require the original backend. Do not move
`unithink.in` to this build until those integrations have been restored and tested.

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

The local preview and labelled portal QA fixture are never production backends.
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
