# Security policy

## Scope

Public Flask/SQLite coursework source on `main`. The hosted coursework instance and accounts are not authorized public test targets. This policy does not assert production security certification or a support SLA.

## Responsible testing

Reproduce with a local disposable database and test accounts. Do not access other users' comments, credentials or session material; avoid public guestbook payloads. Do not perform denial-of-service testing, credential attacks, bulk data collection or destructive actions. Keep tokens, passwords, personal information and private records out of reports, issues, commits and screenshots.

## Reporting a vulnerability

Use GitHub's private vulnerability reporting feature if enabled. Otherwise, use the [portfolio contact pathway](https://authority-engine-app.vercel.app/contact) to request a private reporting channel; do not submit exploit details or secrets through the public contact form or public issues. Provide the affected revision, a minimal safe reproduction with synthetic data, impact and suggested mitigation after a private channel is agreed. Do not publish sensitive details before coordination.

## Verification

Review findings against the exact affected revision. Separate source review, isolated test results, deployment acceptance and independent security assessment. A passing build is not a security certification.

## Login attempt boundary

The source uses a SQLite-backed fixed window (10 CSRF-valid sign-in attempts per WSGI peer address per minute), with atomic reservation before password verification. Unknown accounts use a dummy password hash. Expired counters are pruned on subsequent sign-in attempts; the database stores keyed address digests rather than raw addresses. Client-supplied forwarding headers are not trusted. A shared reverse-proxy peer can share a budget, and distributed abuse is not prevented. Production ingress needs its own independently configured rate limiting.

Before deploying this source to an existing installation, back up the database and run the additive `python -m flask --app flask_app init-db` command, then reload the application. The submitted coursework and hosted database are not modified by this source change.

## Authenticated session lifetime

Authenticated sessions expire eight hours after successful sign-in, regardless of activity. Missing, invalid or future authentication timestamps are rejected. Existing signed-in browser sessions without the new timestamp require a fresh sign-in after deployment. This is an absolute lifetime, not server-side revocation of a copied signed cookie; keep the signing key private and use HTTPS with secure cookies on hosted deployments.
