---
name: deps-secrets-audit
description: Checks dependencies for known problems and the history for leaked secrets, and reports without changing anything.
disable-model-invocation: true
---

Audit dependencies and secrets. Report only.

1. Dependencies: the package manager's audit (`pnpm audit`, `npm audit`, `pip-audit`, `dotnet list package --vulnerable`).
   If a tool is missing, say so; do not install it without asking.
2. New or changed dependencies on this branch: age, maintainers, install scripts.
3. Secrets: `gitleaks git --no-banner --redact=100` (and the project's `.gitleaks.toml`). Never print a value.
4. Report most serious first, with what to do. A leaked value: say to rotate it first (`docs/dev/LEAKED-SECRET.md`).
