---
name: show-setup
description: Use when the user asks which MCP servers, skills, plugins, hooks or instruction files (CLAUDE.md, AGENTS.md) Claude Code, Codex or Cursor load, where one comes from, why one loads twice, or wants to turn one on or off or remove it.
---

Kitden shows what Claude Code, Codex and Cursor load on this computer, where each item comes
from, and what loads twice. Its command `kitden show` changes no settings and prints JSON.

1. Run it in the project's folder, or add `--project PATH`:
   - `kitden show setup`: a short summary: what each client loads, by kind, and what needs
     attention, such as skills your last chat cut.
   - `kitden show setup --client CLIENT`: what one client loads (`claude_code`, `codex`,
     `cursor`).
   - `kitden show findings`: a summary of problems, such as an item that loads twice. Add
     `--client CLIENT` for every finding of one client.
   - `kitden show item NAME`: every place a name is set, which one loads, and `why`.
   - `kitden show projects`: each project once (a git worktree is part of its main checkout).
2. If `kitden` is not found or the command fails as unknown, follow the kitden `install` skill.
3. Do not edit client settings files to change the setup. Run `kitden open` and send the user to
   the page: it previews, backs up and can undo every change.
