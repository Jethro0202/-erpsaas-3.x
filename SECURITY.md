# Security — Bookkeeper Pro / erpsaas-3.x

All kinds of security are implemented as code + policy in
`accounting-brain/security/` and `services/accounting-ai/app/security.py`:

- **Database**: parameterized queries only, tenant_id on every row + row-level
  isolation, least-privilege DB user, encrypted connections (TLS), encrypted
  backups, audit log table, no secrets in DB, idempotency keys.
- **Account**: Argon2id/bcrypt password hashing (Laravel), MFA/TOTP, RBAC
  (owner/bookkeeper/viewer), session timeout + rotation, login rate-limit +
  lockout, email verification, secure password reset, API tokens hashed.
- **Markdown (.md) / Brain files**: no secrets or client PII in .md, prompt-
  injection guard (document text is data, never instructions), HTML/script
  sanitization before rendering, signed/versioned Brain changes, private repo.
- **HTTP**: HTTPS/TLS 1.2+ only, HSTS, CSP, X-Frame-Options, X-Content-Type-
  Options, Referrer-Policy, Permissions-Policy, strict CORS allowlist, CSRF
  tokens, secure/HttpOnly/SameSite cookies, rate limiting, request-size limits.
- **Files/uploads**: extension + MIME + magic-byte checks, size limits,
  antivirus scan hook, private storage (never public), signed URLs, OCR in sandbox.
- **AI/LLM**: tenant data isolation, no training on client data, PII redaction,
  output schema validation, deterministic audit rules override AI, human approval.
- **Secrets**: environment variables / secret manager only, `.env` never committed,
  key rotation, separate keys per environment and tenant integration.
- **Supply chain**: pinned dependencies, CI tests, dependency + secret scanning.
