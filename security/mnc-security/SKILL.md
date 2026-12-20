---
name: mnc-security
description: 'Run the security phase: threat model for new surfaces, OWASP ASVS checks, and the scans (Semgrep, dependency audit, secrets, containers, IaC), with findings fixed by severity. Use before merging anything that touches auth, input, data or infrastructure.'
---

# Security review

> Department: **Security** · Phase: `secure` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Threat model new surfaces with STRIDE: spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege. One line per threat with the control that covers it.
2. Run the scans the repo supports (install missing ones only after the user's yes):
   ```bash
   semgrep scan --config auto --error
   osv-scanner scan -r .
   gitleaks detect --redact
   trivy fs --scanners vuln,misconfig,secret .
   ```
3. Check the OWASP ASVS items that apply: authentication, session, access control, input validation, output encoding, cryptography, logging.
4. For a running app, run `mnc-appsec-test`.
5. Triage every finding: true or false positive, severity, fix or accept. Accepting a critical or high needs the user's written yes.
6. Write `.mnc/evidence/security.md`: threats, scans, findings and their status.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event security secure "security reviewed"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
