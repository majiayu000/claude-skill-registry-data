---
name: okf-lint
description: >
  Audit an OKF knowledge base or agent memory repository for health issues:
  missing YAML frontmatter `type`, broken or ambiguous [[wiki-links]], orphan
  files, oversized files (>200 lines), and stale timestamps. Use for OKF QA,
  检查知识库, 死链检查, 孤岛检测, or when the user invokes /okf-lint.
argument-hint: "[okf_root] [--stale-days 90] [--security] [--drift-git] [--scorecard] [--json]"
license: MIT
compatibility: >
  Works with Claude Code, Codex, Antigravity, WorkBuddy, CodeBuddy, and ZCode.
metadata:
  version: "0.4.0"
  author: "okf-ecosystem"
---

# OKF Lint — Knowledge Base Health Audit

Run a fast, deterministic audit of an OKF repository without modifying files unless the user explicitly asks to fix issues.

## 1. Run the Checker

1. Prefer `okf lint <okf_root> --drift-git` or `okf-memory doctor --drift-git --scorecard --min-score 80` if `okf-memory` is installed on `PATH`.
2. Otherwise run `okf_check.py` using the **absolute path** resolved from this `SKILL.md`'s parent directory (`<abs-skills-root>/okf/scripts/okf_check.py`, never a bare `../` relative to the project `cwd`):

```bash
python3 "<abs-skills-root>/okf/scripts/okf_check.py" lint <okf_root> --stale-days 90 --security
```

Pass `--json` when machine-readable output is needed.

## 2. Checks Performed

- **Errors (must fix)**:
  - Missing YAML frontmatter or missing required `type` field.
  - Broken links (`[[wiki-links]]` or relative Markdown `[text](path.md)`) pointing to non-existent files.
  - Ambiguous short-name links `[[name]]` matching multiple files.
  - Broken `superseded_by` target on lifecycle-managed concepts.
  - **Security (`--security`)**: hardcoded secrets/API keys/private keys (`secret_leak`) and prompt-injection / exfiltration / unauthorized SSH tamper directives (`prompt_injection`).
- **Warnings (should review)**:
  - Orphan concept files (not linked from any `index.md` or peer concept).
  - Oversized files (`> 200` lines for concepts, `> 100` lines for `index.md`).
  - Missing recommended fields (`id`, `title`, `updated_at`), invalid `status`/`trust`/`stale_after`, `status: deprecated` without `superseded_by`, or stale `updated_at` older than per-doc `stale_after` / `--stale-days`.
  - **Security (`--security`)**: remote shell pipe commands (`curl|wget ... | sh`, `remote_pipe_exec`).
  - **Code drift** (with `okf` / `okf-memory --drift-git`): `code_refs` files modified more recently in Git than the concept file, or missing `code_refs` paths.

## 3. Present Actionable Findings

Group findings by severity (**Errors** first, then **Warnings**), include exact file paths and line numbers, and suggest concrete fixes (e.g. replacing an ambiguous `[[customers]]` with `[[analytics/tables/customers]]` or registering an orphan in `index.md`).
