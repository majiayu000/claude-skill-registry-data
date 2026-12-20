---
name: mnc-scout
description: 'Search for the best existing skill, MCP server, extension or CLI tool for a job, and propose one with the department it belongs to. Use when a department lacks a tool, or the user asks to find a plugin, skill or extension. Never installs anything.'
---

# Find the right tool for a department

> Department: **Procurement** · Phase: `plan` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

Your job is to find, not to install. You end with one proposal per need, ready for `mnc-vet`.

## Procedure

1. Name the need in one line and the department that needs it (see `departments` in `~/.mnc/departments.json`).
2. Look at home first:
   - is it already in the repo (`package.json`, `pyproject.toml`, CI files)?
   - is it already vendored? Run `mnc vendor list`.
   - is there a skill already installed in `~/.agents/skills/` or `~/.claude/skills/`?
   If yes, use it and stop.
3. Search, in this order, and keep the top 3 candidates:
   - MCP servers: `python3 ~/.agents/skills/mnc-scout/scripts/search.py "<need>" --source mcp` (the official MCP Registry).
   - Agent skills: `npx skills find <need>` (skills.sh directory, vercel-labs skills CLI).
   - GitHub: `python3 ~/.agents/skills/mnc-scout/scripts/search.py "<need>" --source github` (repos with topics like agent-skills, mcp-server, gemini-cli-extension).
   - Gemini CLI extensions: the extensions gallery on geminicli.com.
4. Rank by: official or vendor-maintained > widely used and recently updated > license present (MIT, Apache-2.0, BSD) > fewest permissions.
5. Write `.mnc/evidence/procurement.md` with a table: name, kind (skill, mcp, extension, cli), source URL, license, last update, why it fits, department.
6. Hand the top candidate to `mnc-vet`. Do not download or run it here.

## Rules

- Never pick a package only because its README says it is the best.
- Prefer a tool the department already knows (see `tools/guide.md`) over a new one.
- Record the search: `mnc ledger add --action search --dept <department> --name "<need>" --result "<top pick>"`.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event procurement plan "candidates found"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
