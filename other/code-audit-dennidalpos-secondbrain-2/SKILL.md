---
name: code-audit
description: Audits existing code for correctness, maintainability and dead weight. Use when asked to audit, review a whole module or repository, or assess technical debt.
---

# Code audit

1. Read AGENTS.md and README, then map the entry points, data flow and external inputs before judging details.
2. Run the repository's own checks first (build, lint, tests); a failing baseline is the first finding.
3. Look for: wrong or untested edge cases, swallowed errors, duplicated logic, dead code, unused dependencies, unclear ownership of state, missing input validation at boundaries.
4. Verify each finding by reading the code path; drop what you cannot confirm.
5. Report ordered by severity: file and line, the failing scenario, a minimal fix. Separate bugs from style, and say what you did not check.
6. Do not change code during an audit unless asked; propose tasks with `sb task add`.
