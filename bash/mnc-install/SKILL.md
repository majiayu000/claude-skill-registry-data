---
name: mnc-install
description: 'Install a vetted skill, MCP server or extension into the right MNC department, pinned and recorded in the lockfile and ledger. Only after the user says yes. Use after mnc-vet.'
---

# Install a vetted tool into its department

> Department: **Procurement** · Phase: `plan` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

Installs go under the department that will use them, so each department keeps its own toolbox and the ledger shows who uses what.

## Before you start

- You need the user's explicit yes in this conversation, to this exact package and commit. A yes for one package is not a yes for another.
- You need a vet report with verdict recommend or recommend with limits.

## Procedure

1. Install with the vendor command. It clones at the pinned commit, re-runs the scan, copies the files to `~/.mnc/vendor/<department>/<name>/`, hashes them and writes the lockfile and ledger:
   ```bash
   mnc vendor add <git-url> --ref <commit-sha> --dept <department> --kind skill --approved
   ```
   Use `--subdir <path>` when the skill lives in a folder of the repo, and `--name <name>` to override the folder name.
2. What happens by kind:
   - **skill**: linked into `~/.agents/skills/<name>` (and `~/.claude/skills/<name>` when that folder exists), so every agent sees it.
   - **mcp**: nothing is added to agent configs automatically. The command prints the config snippet; show it to the user and add it to the workspace config only after their yes. New MCP servers load on the next session.
   - **extension** (Gemini CLI): the command prints `gemini extensions install <url> --ref <sha>`; the user runs it or says yes for you to run it. Extensions load on the next session.
3. Tell the user: what was installed, where, for which department, and whether a restart is needed.
4. Add a line to the department's section of `.mnc/memory/do.md`: "use <name> for <job>".

## Removing

`mnc vendor remove <name>` deletes the vendored copy, its links and its lockfile entry, and writes a ledger line. Run it when `mnc-retro` shows a tool unused for 30 days, after asking the user.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event procurement plan "tool installed"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
