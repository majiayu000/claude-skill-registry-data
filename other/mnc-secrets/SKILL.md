---
name: mnc-secrets
description: 'Keep secrets out of code and history: scan with gitleaks, add a pre-commit hook, move secrets to the environment or a secret manager, and rotate anything leaked. Use when adding keys or config, or when a scan finds a secret.'
---

# Secrets

> Department: **Security** · Phase: `secure` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Scan the working tree and history: `gitleaks detect --redact`.
2. Add a pre-commit hook so new secrets are caught before commit (gitleaks has a pre-commit hook).
3. Move secrets to environment variables or the platform's secret manager. Commit a `.env.example` with names only.
4. If a real secret was committed: tell the user at once. Rotating the key is the fix; rewriting history alone is not enough, because the key may already be copied.
5. Never print a secret in chat, logs or evidence files.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event security secure "secrets checked"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
