---
name: upgrade-template
description: Upgrades an existing project with improvements from the template. Use when the user says "upgrade the template", "sync template changes to a project", "update project X with new skills", or wants to apply template improvements without losing project-specific context. Runs upgrade-template.py which adds new files, asks before it adds anything that can run, and diffs changed ones, never touching project-owned paths.
---

# Upgrade Template

Applies template improvements to an existing project without overwriting project-specific content.

## What It Does

| Status | Meaning |
|--------|---------|
| `ADDED` | New file — does not exist in the project yet. Documentation is copied. New files that can run, and new skills and agents, are listed and added only after you approve them (see "New Files That Need Approval"). |
| `NOT ADDED` | New file that was not approved. Nothing was written. |
| `CHANGED` | File exists in both. Shows a diff. You choose: accept (overwrite) or skip (keep yours). |
| `UNCHANGED` | Identical in both. No action needed. |
| `MERGED` | `.vscode/settings.json`, `.vscode/tasks.json`, `.claude/settings.json` — template keys added, project values kept (see "Merged Files"). |
| `SKIPPED (project-owned)` | Never touched — see list below. |

## New Files That Need Approval

| Group | Paths | Interactive | `--non-interactive` |
|-------|-------|-------------|---------------------|
| Files that can run | `.github/`, `.ai/scripts/`, `.ai/tests/`, `pip.ini`, `pytest.ini`, `requirements-dev.*` | One question for the listed group | Skipped and listed, unless `--allow-new-scripts` is given |
| Skills, agents and instructions | `.ai/skills/`, `.ai/agents/` and other files that steer an agent | One question for the listed group | Added and listed |

The upgrade never runs a script that was not in the project before and was not approved. It always prints the commit of
the template it used. Pin the template with `--ref <tag or commit>` to get the same content again.

Files are copied byte for byte. Line endings of an existing text file are kept. A changed binary file, such as an image,
shows one line instead of a diff.

## Project-Owned Files (Never Touched)

- `.ai/session-context.md` — active session state
- `.ai/project/` — architecture, tech stack, domains
- `.ai/progress/`, `.ai/completed/`, `.ai/plans/` — task tracking
- `.ai/analysis/` — project analysis files
- `.github/copilot-instructions.md` — project-specific Copilot instructions
- `.claude/settings.local.json` — never touched

## Merged Files

These are never copied or diffed as whole files. The script merges the template's shipped configuration into the project's copy (`ADDED`/`MERGED`/`UNCHANGED`/error):

- `.vscode/settings.json` — the fragment `.ai/reference/templates/vscode/settings.json` is merged. Missing keys are added, objects merge key by key, the pinned Copilot keys (`merge-rules.json`) take the template value, and any other conflict keeps the project's value and is reported.
- `.vscode/tasks.json` — the fragment `.ai/reference/templates/vscode/tasks.json` is merged. Tasks merge by `label`; an existing label is kept unchanged.
- `.claude/settings.json` — legacy hook commands listed in `merge-rules.json` are removed, template hook groups are added unless already present, new `deny` and `ask` rules are added, new `allow` rules and directories need your approval, and other keys follow the missing-key / project-wins rule.

Comments and formatting are preserved. Invalid JSON in the project file makes the script write nothing for that file and report an error. A second run changes nothing. If the template ref has no `.vscode` fragments, the `.vscode` merge is skipped and the template's own `.vscode` files are never copied.

## Template Source

The canonical template is always fetched from GitHub — no local clone needed:

```
https://github.com/I-Synergy/AI
```

## Usage

Sources must be `https://` or `git@` URLs, or a local path. `http://` sources are refused.

The script's own file (`.ai/scripts/upgrade-template.py`) is a changed file like any other. Its full diff is
shown, and it is replaced only if you accept it. Non-interactive runs skip it, and dry runs never write it.
The ownership lists are reloaded only after it is written.

### Full upgrade (interactive)

```bash
python .ai/scripts/upgrade-template.py \
  --source https://github.com/I-Synergy/AI \
  --target D:/Projects/MyProject/my-repo
```

### Preview only (no changes)

```bash
python .ai/scripts/upgrade-template.py \
  --source https://github.com/I-Synergy/AI \
  --target D:/Projects/MyProject/my-repo \
  --dry-run
```

### Skills only (fastest — just adds new skills)

```bash
python .ai/scripts/upgrade-template.py \
  --source https://github.com/I-Synergy/AI \
  --target D:/Projects/MyProject/my-repo \
  --skills-only
```

### Non-interactive (CI/scripted)

Adds new documentation, skills and agents, skips changed files, and lists new workflows and scripts without adding them.
Add `--allow-new-scripts` only after a person has read that list, and together with `--ref`.

```bash
python .ai/scripts/upgrade-template.py \
  --source https://github.com/I-Synergy/AI \
  --target D:/Projects/MyProject/my-repo \
  --non-interactive
```

## What Gets Synced

| Path | Behaviour |
|------|-----------|
| `AGENTS.md` | Copied if the project has none; diffed if changed in target |
| `.ai/skills/` | New skill dirs copied; changed skills diffed |
| `.ai/patterns/` | New pattern files copied; changed diffed |
| `.ai/reference/templates/` | New templates copied; changed diffed |
| `.ai/reference/critical-rules.md` | Diffed if changed |
| `.ai/reference/forbidden-tech.md` | Diffed if changed |
| `.ai/reference/tokens.md`, `glossary.md`, `naming-conventions.md`, `copilot-integration.md`, `session-management.md` | Diffed if changed |
| `.ai/checklists/` | New checklists copied; changed diffed |
| `.ai/tests/` | New test scripts added after approval; changed diffed |
| `.ai/scripts/` | New scripts added after approval (including this one); changed diffed |
| `.claude/settings.json` | Merged, never copied over. `ADDED` (new file): created from template, `enabledPlugins` excluded. `MERGED` (existing file): legacy hook commands removed, template hooks and permission entries added, other keys added when missing, project values kept (including `enabledPlugins`). |
| `.vscode/settings.json`, `.vscode/tasks.json` | Merged from `.ai/reference/templates/vscode/` (see "Merged Files"). Not template-owned, so an accepted diff never overwrites the project's file. |

## Migrating from CLAUDE.md, REASONIX.md, or DEEPSEEK.md

If your project has a legacy CLAUDE.md, REASONIX.md, or DEEPSEEK.md from an earlier template version, the upgrade script will NOT touch these files — they remain untouched so you don't lose project-specific customizations.

**To complete the migration:**

1. After upgrading, review any project-specific content in the old file (CLAUDE.md, etc.)
2. Merge custom sections into the new `AGENTS.md` (the master file for all AI clients)
3. Delete the old file once migration is complete
4. Run `python .ai/scripts/sync-platforms.py` to synchronize all skills

**Example:** If your CLAUDE.md has custom agent definitions or work-type mappings, copy those sections into AGENTS.md, adapt them to the new structure, then delete the old file.

For help migrating old `.claude/` layouts, `.reasonix/`, or other client-specific folders, use: `python .ai/scripts/migrate-to-ai.py`

The migration deletes an old file only when the new location holds the same bytes. A file that differs is listed as
`CONFLICT`, both copies stay, and the script ends with exit code 1. Links are listed and never followed. Without
`--apply` it is a dry run, which shows the same conflicts and changes nothing.

## After Upgrade

The script automatically runs `sync-platforms.py` and `sync-agents.py` in the target project after every upgrade,
syncing all skills to Claude Code and GitHub Copilot targets. Any `.reasonix/` junctions left over from
earlier template versions are removed.

## Running This as Claude

**Source is always the GitHub template repo. Target is always the current working directory.**
Do not ask the user for either — derive them automatically.

1. Run a dry-run first and show the output:

```bash
python .ai/scripts/upgrade-template.py \
  --source https://github.com/I-Synergy/AI \
  --target . \
  --dry-run
```

2. Ask the user to confirm before applying changes.
3. Show the user the list of new files that can run, and ask about it separately.
4. Run without `--dry-run`. `--non-interactive` does not apply all changes: it skips every changed file. Use it only when
   the user wants the new files alone, and add `--allow-new-scripts` only when the user approved the listed scripts:

```bash
python .ai/scripts/upgrade-template.py \
  --source https://github.com/I-Synergy/AI \
  --target .
```
