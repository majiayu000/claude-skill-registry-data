---
name: security-review
description: Reviews code and configuration for security issues, organised on the OWASP Top 10:2025 and ASVS 5.0. Use when asked for a security review, or when changing authentication, input handling, secrets, dependencies, file or network access.
---

# Security review

> Sources, checked 2026-12-18: OWASP Top 10:2025 (top10.owasp.org/2025) and OWASP ASVS 5.0.0 (github.com/OWASP/ASVS, tag v5.0.0). ASVS 5.0 renumbered its chapters: do not use 4.0 chapter numbers.

Scope first: list the entry points (HTTP, CLI, files, IPC, queues, database, webhooks) and what each can reach. Review the changed code and everything it trusts.

## Checklist (OWASP Top 10:2025, ASVS 5.0 chapters in brackets)

1. **A01 Broken Access Control** (V8, V4, V3): authorization on every entry point and object (IDOR, BOLA), function-level checks (BFLA), deny by default, no client-side-only checks, CORS, CSRF, path traversal, forced browsing, SSRF (allow-list outbound targets, block internal ranges and metadata endpoints, no raw user URLs fetched server-side).
2. **A02 Security Misconfiguration** (V13, V3): debug off, default accounts removed, security headers, no verbose errors, no open storage or ports, least-privilege CI tokens and workflow permissions.
3. **A03 Software Supply Chain Failures** (V15): dependencies from official registries only, lockfiles committed, versions pinned and changed on purpose, new dependencies approved, ecosystem audit run (`npm audit`, `pip-audit`, `cargo audit`, `govulncheck`, `dotnet list package --vulnerable`, `composer audit`), unmaintained or typo-squatted packages flagged, third-party CI actions pinned to a full commit SHA, build and release pipeline protected.
4. **A04 Cryptographic Failures** (V11, V12, V14): TLS everywhere, no secrets or personal data in clear text or logs, vetted libraries and modern algorithms, passwords hashed with Argon2id, scrypt or bcrypt, no hard-coded keys or IVs.
5. **A05 Injection** (V1, V2): parameterised queries, no shell built from input (pass argument arrays), output encoding against XSS, safe templates and paths, type, length and format validated on the server.
6. **A06 Insecure Design** (V2, V15): abuse cases, rate limits, trust boundaries, secure defaults, no business-logic bypass (skipped steps, replay, race conditions).
7. **A07 Authentication Failures** (V6, V7, V9, V10): brute-force limits, MFA where it matters, session ids rotated on login and invalidated on logout, tokens with expiry, audience and scope, no credentials in URLs.
8. **A08 Software or Data Integrity Failures** (V1, V15): no unsafe deserialization, signed or checksummed updates and artifacts, integrity checks on data from untrusted sources.
9. **A09 Security Logging and Alerting Failures** (V16): security events logged (login, access denied, admin actions) without secrets or personal data, log injection prevented, alerts reach someone.
10. **A10 Mishandling of Exceptional Conditions** (V16, V2): errors fail closed, no swallowed exceptions on security paths, resources released on error, no sensitive detail in error messages, partial operations rolled back.

## Also

- Secrets: none in code, config, logs, history or fixtures; read from the environment or a secret store; rotate anything that leaked. Run the repository's secret or publication check before any push.
- Files and processes: least privilege, temporary files created safely, atomic writes, no world-writable paths (V5 for uploads and file handling).
- Client-side rules never replace server-side validation.

## Report

By severity (critical, high, medium, low), each with file and line, the exploit scenario, the fix and the matching category above. Separate confirmed issues from suspicions. Do not run exploits against systems you do not own.
