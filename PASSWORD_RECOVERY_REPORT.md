# Password Recovery

Date: 14 December 2026.

## Implementation

Forgot password requests a reset link; it does not ask users to contact support. Reset links use the existing /login route and a URL fragment removed immediately by the client. Tokens are cryptographically random, stored only as SHA-256 digests, expire after 20 minutes, and are consumed atomically. Successful reset replaces the password hash, unlocks password-failure lockouts, revokes all previous sessions, and requires sign-in. Reset requests alone do not invalidate sessions.

Known and unknown addresses receive the same generic request-accepted response. Raw tokens and account eligibility are never returned by the public request endpoint. Failed mail delivery is audited, its token invalidated, and no sent/delivered-success claim is made. Issuance and delivery audit require a dedicated server secret; the public gateway cannot issue attacker-chosen reset proofs without that secret. Existing accounts, authorization, and data are unchanged.

## Configuration

Production Vercel needs RESEND_API_KEY, MAIL_FROM (verified sender), APP_URL, and RECOVERY_SERVER_SECRET. No values are committed. The dedicated recovery secret has been configured and its verifier is stored privately in the database; existing production secrets were not downloaded. Email settings are owner-managed. Missing configuration returns an explicit temporary-unavailability error, not fake email success.

The Edge account gateway remains protected by platform JWT verification and performs independent recovery proof checks. Applied migration: password_recovery (20261214112451_password_recovery.sql). It adds only private reset/attempt tables and service-only RPCs; existing RLS policies are unchanged.

## Validation

- 136 release tests passed; zero failures/skips.
- Live database with explicitly mocked mail: issuance, password replacement, old-password rejection, replay rejection, all-session revocation and known/unknown response parity passed.
- A real expired database token was rejected; two concurrent attempts consumed one proof exactly once.
- Mail-provider failure is tested and cannot be presented as verified delivery.
- Actual email acceptance/delivery remains unverified until the owner configures RESEND_API_KEY and MAIL_FROM. Do not describe the mocked transport tests as delivered emails.

## Security references

[OWASP recovery guidance](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html) and [Resend send API](https://resend.com/docs/api-reference/emails/send-email).
