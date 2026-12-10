# Backend, integrations and business logic

10 December 2026. No backend code, API specification, database model, integration configuration or environment template was supplied. **All endpoint paths, request contracts, deployment topology and database technologies remain unknown.** Public UI is not proof of backend functionality.

## Authentication, authorization and portals

[Student/parent portal](https://unithink.in/portal) and [partner portal](https://unithink.in/partner) explicitly disclose sample/demo data and say real sign-in requires Clerk connection. This establishes a public dependency statement, not a verified Clerk installation or configuration. Login links students and parents to one portal; independent guardian roles and student relationships are unverified.

Inspect server-side session verification, role/record ownership checks, parent consent/linking, partner data filtering, storage access, logout and expiry once source is available. Public demo pages are not by themselves evidence of a data leak. Portal copy says checklist progress is device-local; actual storage behavior has not been tested. Partner copy describes 90-day device attribution; persistence and server reconciliation remain unverified.

## Forms and submission inventory

| Surface | Visible purpose | Endpoint/delivery status | Required checks |
| --- | --- | --- | --- |
| Homepage/pricing | Consultation callback, consent and optional attribution | Unknown; no submission performed | Server validation, anti-spam, duplicate handling, CRM/email delivery and honest success states |
| Career Clarity | Short callback and paid booking fields | Unknown | Booking/payment reconciliation and receipt delivery |
| Career Assessment | Optional report request | Unknown | Report generation/delivery and consent |
| Career Profile | Onboarding, access code and guardian consent | Unknown | Access-code verification, save/resume/version migration and consent enforcement |
| Profile Evaluation | Advertised counsellor review workflow | Unknown | Validate receipt and routing to counsellor; preserve published turnaround |
| Partner | Student referral with consent and under-18 indicator | Unknown | Attribution, deduplication, guardian process and restricted student access |
| Portal | Document-upload link | Target/backend not verified | File permissions, validation, private storage and download authorization |

Visible empty-field prompts may be honeypot controls; no anti-spam implementation is confirmed. No real enquiries or test records were sent.

## Payments

[Career Clarity](https://unithink.in/services/career-clarity) exposes a payment CTA for INR 4,130. Gateway/provider, checkout endpoint, order creation, webhook verification, idempotency, refunds and receipts are unknown. Do not infer Razorpay, Stripe or any other provider.

[Published pricing](https://unithink.in/services): Career Clarity INR 3,500 plus GST (4,130 total); Comprehensive Counselling and India Admission Guidance each INR 25,000 plus GST (29,500 total); Application & Admission Support INR 48,500 plus GST (57,230 total); Country-Focused support priced on consultation. Displayed totals agree arithmetically with the published 18% rate; backend calculation and collection were not tested. Preserve fee adjustment and refund terms.

## Seven tools: logic audit status

| Tool | Evidence | Logic still requiring source inspection |
| --- | --- | --- |
| Career Assessment | 18 statements and immediate-results/report UI | Answer encoding, score grouping, ties, completeness, report payload |
| Career Profile | Interests/personality/values/aptitude, Quick/Full, consent/access UI | Question pools, timing, scoring, access rules, version migration and cross-device saving |
| College Predictor | Public tool page and historical-rank description | Data provenance/year, exam/category matching, rank boundaries and result grouping |
| Admit Chance Predictor | Public predictor page | Input normalization, weights, course matching and category thresholds |
| Profile Evaluation | Public entry and advertised human written response | Submission schema, queue/notification, response ownership and tracking |
| Study Abroad Cost Calculator | Public calculator page | Tuition/living datasets, currency conversion, duration, scholarships and totals |
| Education Loan EMI Calculator | Public calculator page | Rate conversion, amortization, study/moratorium interest and edge cases |

Sources: [tools index](https://unithink.in/tools), [Career Assessment](https://unithink.in/tools/career-assessment), [Career Profile](https://unithink.in/career-profile). Calculation correctness and prior answer preservation are not verified.

Career Profile extraction includes old-version answer rejection, blocked-storage and multi-tab messages. They could be hidden state templates. Investigate them; do not report them as reproduced live errors. Its published assessment version is not a frontend framework version.

## Other integrations and models

Public links indicate WhatsApp, Instagram, Google review and Google Tag Manager surfaces. Runtime analytics events, consent behavior, messaging/report automation and third-party APIs were not inspected. No database vendor or model names are inferred from UI entities. Obtain redacted architecture/configuration documentation, migrations, schema and integration code; never include secret values in this document.


## Phase 3 public-script evidence update — 10 December 2026

The actual public homepage HTML and callback/lead JavaScript were retrieved read-only during Phase 3. The callback form uses POST with `/thank-you` fallback and the original public handler posts URL-encoded fields to `/` and JSON to `/api/lead`. Both paths are relative to the executing page origin. Consent, referral/UTM attribution and the existing result/error handling remain in the public module; no API receipt or human delivery has been tested. Its additional delivery helper returns a skipped result in this observed build. Local preview submission is guarded and links to https://unithink.in/#book. See homepage/README.md and PHASE_3_REPORT.md. These observations supersede the earlier endpoint-unknown entries for this callback only; other integrations remain unverified.


## Phase 4 payment and interactive-module evidence — 10 December 2026

The public Career Clarity checkout module identifies Razorpay, POST /api/create-order and POST /api/verify-payment, plus /payment-confirmed navigation after verification. The public browser module is captured unchanged under references/services/. No order/payment/verification request was made during testing; server verification, webhook implementation, refunds and settlement remain unknown. This supersedes provider-unknown findings for this observed checkout only.

India explorer, stream-map, abroad guide/matcher, comparison and timeline datasets/scripts were retained byte-for-byte. Twelve original public module files are bundled locally without edits to support same-origin browser execution. Local capture-phase guards prevent lead/payment handlers running off the production host; original handlers remain for source integration. See PHASE_4_REPORT.md for tested controls and source-data anomalies.


## Phase 5 assessment and tool evidence

The nine public tool/assessment pages and their public modules were captured read-only. Original inline scoring/calculation scripts and embedded datasets are preserved. Career Profile uses ut-career-profile-v1, a bank-version/seed/answer-ID format, Clerk sign-in, /api/career-profile actions and /api/career-profile-pdf. Actual server processing remains unverified. Its original incompatible-state gate can clear the canonical local key; a separate early recovery-copy/export layer now preserves raw pre-load data without changing the original schema or storage key. No automatic migration or fake successful cloud save was added.

Local Quick Profile completion, fresh-document resume and multi-tab protection were tested with synthetic answers; Full mode's four areas were initialized. Production sign-in, code redemption, guardian email, complete timed Aptitude, PDF backend and authenticated sync were not tested. Local report delivery promises are suppressed in favor of an unconfirmed-delivery notice. See PHASE_5_REPORT.md for each tool's valid/invalid/boundary checks and the best-effort recovery limits.


## Phase 7 evidence update — 10 December 2026

Fresh public captures of /portal, /portal/documents and /partner now contain Clerk client configuration. This supersedes the earlier statement that public pages are necessarily demo-only; the original demo fallback branches still exist. Original scripts use Clerk JS 6.43.1 and UI 1.42.6 and pass session bearer tokens to /api/me, /api/my-documents, /api/partner and /api/my-referral. Read-only unauthenticated checks returned 401 at all four endpoints. Public client configuration is not proof of successful authenticated access or server authorization.

Other observed contracts include POST /api/upload-document (start/finish plus signed storage PUT) and POST /api/partner-refer. They were inspected, not exercised against production. The UI layer does not change these contracts or configuration. Student and parent access share /portal; an independent parent relationship model is not verified. Existing checklist storage uses counselling-stage keys, with potential cross-account carry-over on shared browsers; fix in original source before release. See PHASE_7_REPORT.md for evidence, simulated client tests and required authenticated role/ownership tests.
