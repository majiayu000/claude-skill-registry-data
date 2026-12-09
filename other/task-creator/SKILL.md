---
name: task-creator
description: Break down features, bug fixes, or implementation plans into granular, single-session coding task checklists saved as Markdown task files (TASK-NN-*.md) with step-by-step execution checklists, acceptance criteria, session estimates, and status tags. Works fully standalone (inspecting the codebase directly) or links milestones from existing plan files. Use this skill whenever the user asks to create tasks, split work into steps, make a checklist, or prepare implementation work — even casually ("turn this into tasks", "what do I do first", "break this down for me"). Filters available MCP servers and skills down to only what each task needs and never attaches irrelevant tools.
---

# Task Creator Skill

## 1. Output Directory Resolution (Strict Priority)

Before writing any files, resolve the target directory at the project root:

1. **Primary:** If `.claude/` exists at the project root, save all task files inside `.claude/tasks/` (create `.claude/tasks/` if missing).
2. **Fallback:** If `.claude/` does NOT exist at the project root, save all task files inside `docs/tasks/` (create `docs/tasks/` if missing).

Commit to exactly one location for the whole run.

## 2. Context, MCP & Skill Discovery (Plan-Optional Mode)

This skill works **with or without** `plan-creator` — never require it to exist.

**2a. Check for existing plans (look in both `.claude/plans/` and `docs/plans/`):**
- **If matching plan file(s) exist:** Read the relevant plan, extract its milestones, contracts, and Selected MCPs & Skills table, and link the plan file in the task's `Parent Plan` field. Reuse the plan's already-filtered tools where the task inherits them.
- **If NO plans exist** (or none match this request): Inspect the codebase directly (directory tree, manifests, `git status`, relevant source files) and derive the breakdown from the user's request. Set `Parent Plan: Standalone (No plan file)`.

**2b. Discover & filter MCPs and skills** (same scan discipline as any capability audit):

| # | Location | What it yields |
| :--- | :--- | :--- |
| 1 | `.mcp.json` (project root) | Project-level MCP servers |
| 2 | `.cursor/mcp.json`, `.vscode/mcp.json` | IDE-level MCP servers |
| 3 | `~/.claude.json` (global user config; `mcpServers` keys) | User-wide MCP servers |
| 4 | Live/active MCP tool declarations visible at runtime | Servers actually connected |
| 5 | `.claude/skills/*/SKILL.md` frontmatter (project) and `~/.claude/skills/*/SKILL.md` (global) | Installed sibling skills |

- Keep ONLY the MCP servers or skills needed to **execute or verify this task's checklist steps** (e.g., a docs MCP before writing third-party SDK code, a DB MCP to verify a migration, a browser MCP for UI checks).
- Bind kept tools directly into the **Required MCPs & Skills** section AND reference them inline inside the relevant checklist steps, so the executing agent meets them exactly where they apply.
- **Never invent non-existent tools.** If nothing applies, write `None — standard CLI and file editing tools only.`

**2c. Check existing tasks:** Inspect the resolved `tasks/` directory so new IDs increment cleanly without overwriting prior tasks.

## 3. File Naming & Scoping Rules

- Name files `TASK-NN-<kebab-case-slug>.md` (e.g., `TASK-01-jwt-auth-middleware.md`, `TASK-02-encrypt-broker-keys.md`).
- **Right-size each task:** Every task file must represent **one focused coding session** (roughly 3–8 concrete steps). If the request is too large, generate multiple sequential `TASK-NN` files ordered by dependency, and set each file's `Depends On` field accordingly.
- One deliverable per task — a task that touches five unrelated modules is several tasks, not one.

## 4. Authoring Workflow

1. **Load template:** Read `assets/task-template.md` (relative to this skill's directory).
2. **Map exact paths & tools:** Reference real file paths, function names, commands, and the filtered MCPs/skills — never vague placeholders like `path/to/file`.
3. **Define verification:** Include exact test/lint/typecheck commands and pass/fail acceptance criteria the executing agent can run without interpretation.
4. **Save to disk first:** Write the `.md` task file(s) to the resolved `tasks/` directory before responding in chat.
5. **Summarize in chat:** List generated task file path(s), the filtered tools/skills attached, execution order (with dependencies), and offer to start executing `TASK-01`.

## 5. Guardrails

- Never require `plan-creator` or any plan file to exist before creating tasks.
- Never attach irrelevant MCPs or skills to a task — keep the tool list minimal and purposeful.
- Tasks inherit domain rules from their parent plan when one exists; when standalone and the domain has unstated rules (security, precision, compliance), ask the user rather than assume.
- Do not include implementation code inside task files — describe actions and expected outcomes, not function bodies.
