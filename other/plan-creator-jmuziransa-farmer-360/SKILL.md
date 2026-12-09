---
name: plan-creator
description: Design and document high-level technical architecture plans and multi-phase implementation roadmaps as Markdown plan files with numbered milestones, estimates, and rollback steps. Use this skill whenever the user asks to plan, architect, roadmap, scope, or break down a feature, system, migration, or refactor into phases — even if they never say the word "plan" (e.g., "how should we build X", "design the approach for Y", "we need to add auth to the backend"). Automatically discovers available MCP servers and installed skills, keeps only the ones relevant to the feature, and binds them to the Planning, Building, and Verification phases. Never invents tools that do not exist in the environment.
---

# Plan Creator Skill

## 1. Output Directory Resolution (Strict Priority)

Before writing any files, resolve the target directory at the project root:

1. **Primary:** If `.claude/` exists at the project root, save all plan files inside `.claude/plans/` (create `.claude/plans/` if missing).
2. **Fallback:** If `.claude/` does NOT exist at the project root, save all plan files inside `docs/plans/` (create `docs/plans/` if missing).

Commit to exactly one location for the whole run — do not split plan files across both.

## 2. Capability Discovery — MCP Servers & Sibling Skills

Before drafting the architecture, audit what the environment can actually do. This matters because a plan that references a tool the user doesn't have will fail at execution time, and a plan that ignores a tool they do have wastes their setup.

**Scan these locations (all optional — silently skip any that don't exist):**

| # | Location | What it yields |
| :--- | :--- | :--- |
| 1 | `.mcp.json` (project root) | Project-level MCP server definitions |
| 2 | `.cursor/mcp.json`, `.vscode/mcp.json` | IDE-level MCP servers |
| 3 | `~/.claude.json` (global user config; `mcpServers` keys) | User-wide MCP servers |
| 4 | Live/active MCP tool declarations visible at runtime | Servers actually connected right now |
| 5 | `.claude/skills/*/SKILL.md` frontmatter (project) and `~/.claude/skills/*/SKILL.md` (global) | Installed sibling skills |

Never hardcode assumptions about which tools exist — every run re-scans.

**Filter for relevance:**

1. Keep ONLY MCP servers and skills that directly accelerate **Planning** (e.g., a database MCP to inspect live schema), **Building** (e.g., a docs MCP to verify SDK syntax, a domain skill for the feature area), or **Verification** (e.g., a browser/playwright MCP for E2E checks).
2. Discard noise — an installed Slack or Figma MCP is irrelevant when planning a FastAPI JWT migration.
3. **Never invent non-existent tools.** If discovery finds nothing relevant, write `None required — standard CLI and codebase tools only` in the template's Selected MCPs & Skills section. An honest "none" is always better than a fabricated tool name.
4. List the minimum: never enumerate every installed tool blindly.

**Assign to phases:** For each kept tool/skill, tag whether it is used during **Planning**, **Building**, or **Verification**, and what it concretely does — then record it in the plan's **Selected MCPs & Skills** table.

## 3. File Naming & Sequencing

- Inspect the resolved `plans/` directory first so numbering continues cleanly and never overwrites an existing plan.
- Name files `NN-<kebab-case-slug>.md` with a two-digit prefix (e.g., `01-backend-multi-user-auth.md`, `02-turborepo-frontend.md`).
- Split independent systems (e.g., Python backend vs. Next.js frontend) into separate numbered phase files, and record cross-file dependencies in each plan's **Dependencies** field.

## 4. Authoring Workflow

1. **Inspect codebase & capabilities:** Check folders, manifests (`package.json`, `pyproject.toml`, `requirements.txt`), schemas, existing docs — plus MCP servers and sibling skills per Section 2.
2. **Load template:** Read `assets/plan-template.md` (relative to this skill's directory) and populate every section — leave no placeholder unfilled.
3. **Define contracts & security:** Document API endpoints, database schema changes, auth/isolation rules, and edge cases. If the domain has specialized rules the user hasn't stated (decimal precision, row-level security, compliance), ask about them rather than assuming.
4. **Write to disk first:** Save the Markdown file(s) to the resolved `plans/` directory before replying in chat.
5. **Summarize in chat:** List created file paths, the selected MCPs/skills and why each was kept, key decisions, and proposed next steps.

## 5. Guardrails

- Do NOT write line-by-line code implementation inside plan files — plans describe architecture, contracts, milestones, and verification, not function bodies.
- Keep the tool list minimal and purposeful; never attach an MCP or skill "just in case."
- When the request is too small for a multi-phase plan (a one-file fix), say so and suggest a task checklist instead instead of padding the plan.
