---
name: tracking-tasks
description: Tracks task state and findings as Obsidian task notes so work survives across sessions. Use when starting any multi-step task, resuming prior work or referring to an earlier task/issue/PR, switching direction or scope mid-task, wrapping up or reporting task status, or hitting a TIL, workaround, env/tooling quirk, or cross-cutting decision worth recording — even in a single-response task with no note yet.
compatibility: Requires Obsidian with CLI enabled, vault "memex", and anna recall configured.
allowed-tools: Bash(obsidian:*) Bash(anna recall:*) Bash(ghq get memex) Bash(date +%F) Read Edit Write
license: MIT
metadata:
  author: h3y6e
  version: 2026.12.2
---

# Tracking Tasks

## Vault

`~/ghq/github.com/h3y6e/memex` — if missing, `ghq get memex`.

## Task Note

Path: `task/YYYY-MM-DD-<slug>.md`. Frontmatter: `title`, `status` (`backlog`→`todo`→`in-progress`→`done`/`canceled`). Sections: Goal, DoD (checklist), Research, Notes.

- Infer slug and title from context — don't ask.
- On session start: search with `anna recall "<text>"`, then read the matching file directly.
- Fill Goal and DoD before substantial work, then set status to `in-progress`.
- The note is the source of truth. Sync after initial plan, each work batch, direction changes, and before final response.
- Evidence before claims — don't mark done until verification is recorded.

## Findings

Record TIL, workarounds, env/tooling quirks, cross-cutting decisions, useful links, and recurring patterns the moment you hit them, not batched at the end — even on single-response tasks.

Write each as a `TIL:` line in the active task note's Notes. With no task note yet, create one for the current work first.

## Graph

Make the Obsidian graph useful with `[[wikilinks]]`; do not treat notes as isolated logs.

- Link concrete context: active project/repo, related task notes, issues/PRs, and ADRs/specs.
- When resuming a task, inspect linked notes/backlinks before broad search; prefer existing pages over new abstract concept nodes.
- Link each `TIL:` line to the project/source pages it concerns.

## Obsidian CLI

The CLI is unstable. If any command errors, **immediately fall back to direct file editing** — do not retry or debug. Prefer direct editing over `obsidian append` for backticks or shell-sensitive content.

## Workflow

The sections above say what to write and when; these are the exact commands.

1. `date +%F` → today's date
2. `anna recall "<query>"` for an existing task; if none, `obsidian create path="task/YYYY-MM-DD-slug.md" template=task`
3. `obsidian property:set path="task/..." name=status value=in-progress`
4. `obsidian task ref=<path:line> toggle` to check off a DoD item
5. `obsidian property:set path="task/..." name=status value=done`
