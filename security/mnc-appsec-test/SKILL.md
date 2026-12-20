---
name: mnc-appsec-test
description: 'Test a running app for vulnerabilities: OWASP ZAP baseline scan, auth and access-control tests, injection and input fuzzing, against localhost or a system you own. Use in medium and hardcore mode before release.'
---

# Test the running app

> Department: **Security** · Phase: `secure` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Start the app locally (`mnc-local-sim`).
2. Baseline scan with OWASP ZAP:
   ```bash
   docker run --rm -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t http://host.docker.internal:8080 -r zap.html
   ```
3. Access control tests: for each endpoint, call it as no user, as a normal user and as another tenant. Only the right one succeeds. Write these as automated tests.
4. Input tests: fuzz API inputs from the contract with Schemathesis; property-test parsers with fast-check or Hypothesis.
5. Check headers and cookies: CSP, HSTS, `Secure`, `HttpOnly`, `SameSite`.
6. Record findings in `.mnc/evidence/security.md`.

## Rules

- Only test systems you own or are allowed to test, and never production without the owner's written plan.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event security secure "app tested"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
