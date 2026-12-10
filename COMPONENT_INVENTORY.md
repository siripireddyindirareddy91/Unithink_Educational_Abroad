# Component inventory

10 December 2026. No component source files exist in the supplied workspace. **Actual component names, imports, props, reuse relationships and file paths cannot be identified.** The following are observed UI patterns/candidates, not a claim that corresponding reusable components exist.

| Visible pattern | Public surface | Review opportunity |
| --- | --- | --- |
| Header/navigation and CTA links | Public pages | Keyboard menus, active states and mobile behavior |
| Footer and legal/social navigation | Public pages | Consistent links and accessible naming |
| Service/pricing cards | Homepage and pricing | Preserve inclusions, amounts and GST presentation |
| Consultation form | Homepage, pricing and assessment | Shared validation, consent, loading/error/success states |
| Founder/credibility sections | Homepage | Approved content, readable layout and image alternatives |
| Testimonials/gallery presentation | Homepage and content pages | Approved assets, responsive dimensions and navigation |
| Tool navigation cards | Tools index | Clear purpose and access conditions |
| Assessment statements/results/report request | Career Assessment | Preserve scoring and improve completion feedback |
| Assessment onboarding/access/consent/progress controls | Career Profile | Safe saved-answer recovery and accessible status announcements |
| Role entry cards | Login | Explain account provisioning and demo limitations |
| Checklist/advisor/status/document/payment sections | Portal | Distinguish samples from real records and check permissions |
| Referral statistics/table/link/QR/share kit/form | Partner | Verify ownership, attribution and empty/error states |

## Styling and design tokens

No CSS, Sass, Tailwind configuration, theme files, font declarations or design-token definitions are available. Actual color values, typography, spacing, radii, shadows, breakpoints and styling framework/version are unknown. Text extraction cannot establish contrast, layout, animation quality or visual defects.

When source is supplied, inventory existing tokens and utilities before proposing changes. Record exact files and consumers, consolidate only within approved scope, and preserve the brand identity and existing assets. Measure the specified mobile/tablet/desktop sizes and keyboard/reduced-motion behavior after a runnable baseline exists.

Evidence: [homepage](https://unithink.in/), [pricing](https://unithink.in/services), [assessment](https://unithink.in/tools/career-assessment), [Career Profile](https://unithink.in/career-profile), [portal](https://unithink.in/portal), [partner](https://unithink.in/partner).


## Implemented local component foundation and enhancement layers

The initial inventory above records the missing-source state before the user authorized the local captured-site implementation. The current project supplies reusable HTML/CSS/JS patterns in design-system/components.css, templates.html, components.js and tokens.css: header/nav/dropdown, buttons, cards/grids, section headings, fields/select/check/help/errors, FAQs, testimonials/quotes, pricing/service presentation, footer, loading/spinner and alerts. They are not claimed as original framework components.

Original page controllers remain in captured public modules. Scoped companion layers live in homepage/, service-pages/, tool-pages/, content-pages/, portal-pages/ and responsive/. They add gallery controls/focus, question navigation/progress, separate saved-answer recovery, article matching/TOC, portal access states and responsive semantics. Phase 9 corrects their build-origin asset URLs so these shared layers initialize in packaged output. See PHASE_9_REPORT.md for actual tests and deployment limitations.
