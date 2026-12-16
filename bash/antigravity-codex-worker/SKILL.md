---
name: codex-worker
description: >-
  Orchestrate local OpenAI Codex CLI (`codex exec`) as a sandboxed coding worker while you act as Architect and Code Reviewer.
  Activate this skill whenever the user asks to design a plan/spec and delegate coding, refactoring, bug fixing, or secondary codebase research to Codex CLI / GPT CLI (e.g., "让 Codex 写代码", "设计方案派发给 Codex/GPT", "用架构师+Codex 模式", "delegate implementation to Codex").
---

# Codex Worker Orchestration & Review Skill

Operate strictly in an **Architect + Worker + Reviewer** split:
- **You (Antigravity)**: Chief Architect, Spec Writer, and Quality Gatekeeper.
- **Codex CLI (`codex exec`)**: Sandboxed Implementation / Research Worker.
- **Hard Boundary**: Never directly edit project source files with `edit_file` / `write_file`. Author only task files under `<workspace>/.codex-tasks/` (plus Git baseline init or Stage 5 post-review commit).

## Context-Budget Guardrails
1. **Isolate heavy I/O**: Offload broad exploration (> 3 files), heavy probing scripts, and medium/large diff audits to `research` subagents or Codex `-Sandbox read-only`; keep raw dumps out of the main window.
2. **Contracts over pseudocode**: Specify goals, file boundaries, interfaces, invariants, edge cases, and verification commands — not full pre-written code in Markdown.
3. **No speculative work while waiting**: Once Codex is spawned, stop calling tools until it finishes; never pre-read later units or tail raw logs during the wait.
4. **One unit per turn**: For multi-unit plans, finish and report **one unit**, then pause for the user before starting the next.

---

## Pre-Flight Check: Git Baseline
1. Run `git rev-parse --is-inside-work-tree` (sandboxed).
2. **Git repo**: Run `git status --short` and record any pre-existing dirty/staged/untracked paths (used for safe Stage 5 commit). Dirty trees are safe: the launcher auto-excludes `.codex-tasks/`, snapshots the pre-run tree without touching `HEAD` or staging, outputs a net-delta `.patch`, and warns on dirty-file `Overlap`. If the repo has zero commits (`git rev-parse --verify HEAD` fails), ask/create an initial commit first.
3. **Non-Git dir**: Ask whether to run `git init -b main && git add . && git commit -m "chore: initial baseline"` (**recommended**), or pass `-SkipGitCheck` / `--skip-git-check`.

---

## 5-Stage Delegation Lifecycle

### Stage 1: DEFINE (Lean Research & Architecture)
- **≤ 3 known files**: Read targeted sections directly.
- **Broad / unfamiliar scope (> 3 files or cross-module)**: Delegate discovery to a `research` subagent (or Codex `-Sandbox read-only` via [research-task.md](./resources/research-task.md)) asking for a compact brief (paths, symbols/signatures with line numbers, call sites, test constraints, risks), then spot-check decision-critical lines.
- **Exploratory probing**: Offload to a read-only worker or a short standalone script printing aggregated metrics rather than multi-turn inline shell experiments.
- Resolve architectural ambiguity upfront; clarify unclear requirements with the user first.

### Stage 2: COMPOSE (Concise Spec)
Pick a template from `./resources/` ([implementation-task.md](./resources/implementation-task.md), [bugfix-task.md](./resources/bugfix-task.md), [research-task.md](./resources/research-task.md)) and write a concise, contract-driven spec to `<workspace>/.codex-tasks/<task-id>-spec.md`. Always forbid Codex from running `git commit`, `git push`, `git reset --hard`, or `git checkout --`.

### Stage 3: SPAWN (Silent-Log Dispatch & Auto Delta)
Resolve `<skill-dir>` (directory of this `SKILL.md`) and `<workspace-abs-path>` to literal paths (no shell variables) and invoke:
- **Windows (`pwsh`)**: [run-codex.ps1](./scripts/run-codex.ps1)
- **macOS / Linux (`bash`)**: [run-codex.sh](./scripts/run-codex.sh)

```powershell
# Windows — Implementation / Bugfix (use -Sandbox read-only for audits):
pwsh -NoProfile -ExecutionPolicy Bypass -File "<skill-dir>/scripts/run-codex.ps1" -WorkDir "<workspace-abs-path>" -SpecFile "<workspace-abs-path>/.codex-tasks/<task-id>-spec.md" -SummaryFile "<workspace-abs-path>/.codex-tasks/<task-id>-summary.md" -Sandbox workspace-write
```
```bash
# macOS / Linux:
bash "<skill-dir>/scripts/run-codex.sh" --work-dir "<workspace-abs-path>" --spec-file "<workspace-abs-path>/.codex-tasks/<task-id>-spec.md" --summary-file "<workspace-abs-path>/.codex-tasks/<task-id>-summary.md" --sandbox workspace-write
```

- **Execution**: Set `WaitMsBeforeAsync: 10000` (and `BypassSandbox: true` if your tool schema exposes it, ONLY on this dispatch call). Once backgrounded, stop calling tools and wait.
- **Launcher defaults**: Offloads streaming logs to `.codex-tasks/<task-id>.log`, returns a compact receipt with net-delta `--stat` + `.codex-tasks/<task-id>.patch` (and last 40 log lines on error).
- **Optional flags** (`--kebab-case` in `.sh`):
  - `-Model` (default `gpt-6.3-astra`), `-ReasoningEffort` (default `medium`; supports `minimal|low|medium|high|xhigh|max|ultra|persistent`; pass `""` to fall back to `~/.codex/config.toml`).
  - `-ResumeLast` (Stage 5 rework; emits rework-only `.patch`), `-SkipGitCheck`, `-Image`, `-LogFile`, `-DiffFile`, `-StreamOutput`.

### Stage 4: REVIEW (Tiered Independent Acceptance)
Never trust Codex's summary alone (run in Standard Sandbox Mode):
1. Read `<task-id>-summary.md` and check the launcher's net-delta `--stat`.
2. **Inspect `<task-id>.patch`** (tiered by size):
   - **Small (≤ 3 files & ≤ ~200 changed lines)**: Read `.patch` directly with `read_file`.
   - **Medium / Large**: Do **NOT** load the full patch or large new files into the main context. Dispatch a `research` subagent (or module-scoped parallel subagents) with `<task-id>-spec.md` and `<task-id>.patch` to audit spec compliance, file boundaries, error handling, types, security, and edge cases, returning **only** pass/fail + concise defect list (`file:line`, severity, deviation). Spot-check flagged lines directly.
3. **Independent Verification**: Run tests/typecheck/linter yourself (prefer concise/quiet flags like `-q`).

### Stage 5: VERDICT (Rework or Safe Auto-Commit)
- **If Review Fails**: Write concrete `file:line` feedback to `<workspace>/.codex-tasks/<task-id>-rework-1.md`, re-run with `-ResumeLast` (summary: `<task-id>-rework-1-summary.md`), and repeat Stage 4 (max **2** auto-rework rounds before escalating).
- **If Review Passes**:
  1. **Scoped Auto-Commit** (write tasks in a Git repo, unless user opted out): Collect all files touched by Codex across initial + rework runs. Verify `git diff --cached --name-only` is empty **and** no task file overlaps with Pre-Flight dirty/untracked files (or launcher `Overlap` warning). If safe and changes exist, run `git add -- <task-files>` and `git commit -m "<conventional message>"` (**never** `git push`). If overlap or pre-staged files exist, skip auto-commit and list the conflicting paths.
  2. **Concise Report**: Design summary, changed files, independent review/test results, and commit hash (or reason commit was skipped).
  3. **Multi-Unit Stop**: Pause after delivering the current unit (optionally writing `.codex-tasks/<task-id>-handoff.md`) before starting the next unit.
