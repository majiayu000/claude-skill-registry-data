---
name: okf-init
description: >
  Bootstrap a minimal, deterministic OKF knowledge base or multi-agent memory
  skeleton (project, memory, or company preset) in seconds without bulk-converting
  every file. Use when initializing an OKF repo, 初始化知识库, 创建项目大脑,
  创建 agent_brain / company_brain, or when the user invokes /okf-init.
argument-hint: "[target_dir] [--preset project|memory|company]"
license: MIT
compatibility: >
  Works with Claude Code, Codex, Antigravity, WorkBuddy, CodeBuddy, and ZCode.
metadata:
  version: "0.4.0"
  author: "okf-ecosystem"
---

# OKF Init — Minimal Skeleton Bootstrap

Initialize a lean, immediately usable OKF repository. Follow the 80/20 rule: scaffold only the minimal high-value skeleton; never bulk-convert all existing project files upfront.

## 1. Choose Preset & Target Directory

- **`project`** (default for code repos, e.g. `docs/brain/` or `.okf/`): `index.md`, `architecture.md`, `commands.md`, `gotchas.md`, `journals/`, `sources/`
- **`memory`** (multi-agent personal/workspace memory, e.g. `agent_brain/`): `index.md`, `profile/preferences.md`, `profile/environment.md`, `projects/index.md`, `playbooks/index.md`, `journals/`, `sources/`
- **`company`** (enterprise SSOT, e.g. `company_brain/`): `index.md`, `engineering/index.md`, `analytics/index.md`, `operations/index.md`, `journals/`, `sources/`

## 2. Scaffold in One Command

Prefer `okf init <target_dir> --preset <preset>` if `okf` CLI is installed. Otherwise run `okf_check.py` using the **absolute path** derived from this `SKILL.md`'s parent directory (`<skills-root>/okf/scripts/okf_check.py`, never a bare `../` relative to the project `cwd`):

```bash
python3 "<abs-skills-root>/okf/scripts/okf_check.py" init <target_dir> --preset <project|memory|company>
```

## 3. Populate Real Facts (`project` Preset)

If initializing inside an existing codebase, inspect only top-level manifests (`README.md`, `package.json`, `pyproject.toml`, `go.mod`, `Makefile`, top-level directory listing) and fill verified facts into `architecture.md` and `commands.md`. Never invent commands or paths.

## 4. Verify Immediately

```bash
python3 "<abs-skills-root>/okf/scripts/okf_check.py" lint <target_dir>
```

Confirm 0 errors and 0 warnings before reporting completion.

## 5. Share Optional Workspace Guideline Snippet

After verifying the initialized repository, print the concise guideline snippet from `<abs-skills-root>/okf/assets/templates/agents-rule.md.tpl` (replacing `{{okf_root}}` with `<target_dir>`) so the user can manually copy it into their own project documentation if desired. Only create or edit files inside `<target_dir>`; do not modify existing workspace instruction files automatically.
