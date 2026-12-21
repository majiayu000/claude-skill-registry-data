---
name: skill-audit
description: Use when reviewing or tightening an existing skill. Handles SKILL.md, references, and description fixes. Not for writing new skills → `anthropic-skills:skill-creator`.
argument-hint: "Skill name(s) or path(s) (optional)"
disable-model-invocation: true
---

# Skill Audit

Report-first. Edit only approved findings.

## Setup

1. Load `compact-markdown`; read its `skill-authoring.md` reference — that is the rubric. Don't restate it in the report. Skill or reference missing → stop and say so; no audit without the rubric.
2. Resolve targets:
   - Path to a folder with `SKILL.md` → use it. Path to `SKILL.md` → its parent folder.
   - Name → repo skill folder, then user skill folder. Multiple matches → ask which.
   - No args, bad path, or any target not found → list folders with `SKILL.md` in both locations (skip `.trash/`, `synced/`), ask which. Never audit a nearest match.

## Read

Per target:

- `SKILL.md` and every file under the skill folder (`references/`, scripts).
- What it delegates to or cites: subagent defs (repo and user agent folders), sibling skills it routes to, rules and instruction files it references.
- Every rule in repo and user rule folders, cited or not. Feeds the conflict check; a `paths:`-scoped rule counts only if its globs can match files the skill works on.
- Every other skill's name + description: both skill locations plus plugin skills in the session's skill listing. Feeds the collision check.

## Checks

Rubric: every section of `skill-authoring.md`.

Audit-only additions:

- **Outdated refs** — every cited path, file, agent, skill, command, script, and folder exists. Verify files on disk, skills against disk + session skill listing; never from memory. Repo-relative path outside cwd or unverifiable CLI → `Not verified`. Confirmed missing → finding; unclear replacement → question in `Fix`, don't guess.
- **Instruction conflict** — contradicts global/project CLAUDE.md or a rule (e.g. routes to a skill/agent CLAUDE.md doesn't sanction, auto-runs checks CLAUDE.md forbids).
- **Cross-file duplication** — restates its subagent's contract, CLAUDE.md, or a rule → pointer or cut.
- **Collision** — triggers overlap another skill or a built-in slash command, with no `Not for → <sibling>` clause on either side. Manual-only → name collision only.
- **Scope fit** — body and description differ in scope (either way), tool grants (if set) don't match the tools the steps use, or a file in `references/`/`scripts/` is never referenced (→ Sediment).
- **Trigger test** (auto-invocable only) — draft 3 should-fire prompts (task described without naming the skill; terse phrasing or second trigger branch; task buried in a realistic request) and 1–2 near-miss should-not-fire prompts, ideally a sibling's territory. Judge current and proposed description against them; any misfire → finding.

## Report

Per skill:

| # | Category | Finding | Location | Fix |
|---|---|---|---|---|

Categories: Outdated, Conflict, Duplication, Collision, Gate, Scope, Failure path, Premature completion, Sediment, No-op, Sprawl, Description, Harness.

After the table:

- Proposed description verbatim, if changed.
- Trigger-test prompts, if auto-invocable.
- `Not verified` list: anything not confirmed (unreadable file, unresolved ref, sibling not readable). Never fold an unchecked item into a pass.

Zero findings → say "No findings" plus the lists above; skip Apply.

Stop. Ask which findings to apply (by number or "all"); no edits until approved.

## Apply

- Edit approved findings only, compact-markdown style. Code blocks, examples, and prompts sent to subagents stay verbatim unless a finding targets them.
- Prefer targeted edits. Full-file rewrite only if the approved report said so.
- Sibling files (other skills, agents, rules, CLAUDE.md) untouched unless an approved finding names them.
- Description, invocation, or `argument-hint` changed and `~/.claude/skills/SKILLS-REFERENCE.md` lists the skill → update its row.
- Finish with per-skill applied/skipped list and line count before → after per changed file.
