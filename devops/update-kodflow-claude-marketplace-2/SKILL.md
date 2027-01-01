---
name: update
description: Compare a project's devcontainer with the official template, then update it.
  Keeps and names every file changed in the project. Infrastructure projects are also compared
  with their own template; ~/.claude (documents, templates, quality scripts) on request. Use
  when to sync a project's devcontainer with the upstream template — checking what drifted,
  or applying the update.
metadata:
  short-description: Compare a project's devcontainer with the official template, then update
    it
  generated-from: plugins/*/skills/update
  argument-hint: '[--check] [--component plugins|hooks|lifecycle|docs|...] [--target project|home|all]'
---
> Paths below are rooted at `${CODEX_HOME:-$HOME/.codex}/plugins/cache/kodflow/kodflow-devops/0.0.0-rebc7b72a1977`, where Codex installs this plugin. If that directory is missing, the plugin root is the directory two levels above this SKILL.md.


# Update - DevContainer Environment Update

the arguments

One script does the work. Run it from the project; never retype it, never copy a
template file by hand.

```bash
bash "${CODEX_HOME:-$HOME/.codex}/plugins/cache/kodflow/kodflow-devops/0.0.0-rebc7b72a1977"/skills/update/scripts/update.sh --check
```

| Option | Effect |
|--------|--------|
| `--check` | Compare, write nothing |
| `--component NAME[,NAME]` | These components only. The version file is then left alone |
| `--target project\|home\|all` | The project (default), `~/.claude`, or both. On a host, `--check` alone shows both |
| `--replace NAME[,NAME]` | Take the template's version of the files changed here, for these components. In a repository, only a file with no uncommitted change; elsewhere, after a copy in the `backups/` folder that the script prints |
| `--diff` | Print the difference of every file changed here. Only with `--check` does the run write nothing |
| `--fix-features` | Repair the features (see below); updates no file from the template. Refused with `--check` |
| `--help` | Print the options and the component names |

Exit code: 0 up to date or updated, 10 something differs (`--check`), 1 error.

## Steps

1. `--help` in the arguments: run the script with `--help`, show its output, stop.
2. Run `--check` with the user's `--component` and `--target`. Show one table:
   target, component, state, files. Then every file the script named (changed,
   newer, read-only, removed here), the `devcontainer.json` difference and the
   warnings. The user asked for `--check`,
   or nothing differs: stop here. (Plugins are not compared; without
   `--component` or with `--component plugins`, go on to refresh them.)
3. Ask with AskUserQuestion, in one call, only what applies:
   - a component says `local-changes`: keep the files (recommended) or take the
     template's, per component. Offer `--check --diff --component NAME` to look first;
   - rows of `~/.claude` differ and the user gave no `--target`: refresh it too?
4. Run the script without `--check`, with the same options, `--replace` for the
   components the user gave up, `--target all` if they said yes to `~/.claude`.
5. Report what the script printed, and only that: the ticks, the files kept, the
   parts not updated, the retired items with the command that removes each (run
   none unasked). A run that exits 1 is incomplete: name what failed, never call it
   a success.
6. End with: `To check the hooks: /audit --dimension hooks`.

| State | Meaning |
|-------|---------|
| `same` | Nothing to do |
| `absent` | The project has none of these files: they will be added |
| `differs` | Files are missing here (`removed here, will be added back` names those deleted since the last run), or the template moved and nobody changed them: they will be added or refreshed |
| `local-changes` | Changed here, or never written by this script: kept and named |
| `not-compared` | A merge is impossible, or a link takes the folder or the file out of the project (the reason follows): nothing written |

On its first run in a project the script has no record of what it wrote, so every
file that differs reads `local-changes`.

Three kinds of files stay whatever is asked, `--replace` included, and are named:
a document with a later date here, a read-only file, a file that a link takes out
of the project.

## Writing in the project

If the main thread may not write in this repository (kodflow-hooks refuses with
[motif:root], or the session context says that code in a repository goes to a
subagent, in whatever language), do not retry. Hand the exact text, the file names
and the commands to the running subagent of the epic, or dispatch one (model
sonnet, effort low) with its own worktree. The text goes in the pull request of the
change it explains; only a text with no change under way gets its own. Otherwise
write directly, on a branch.

Commit `.template-version` and `.template-files` (in `.devcontainer/`) with the
update: the second lists the checksums of what the script wrote, and tells the next
run which files nobody changed. `~/.claude/` holds the same two files for the home
target: leave them there.

## Components

| Component | Path | Rule |
|-----------|------|------|
| `plugins` | kodflow marketplace | The enabled ones are refreshed; none is installed |
| `hooks` | `.devcontainer/images/.claude/scripts/`, `~/.claude/scripts/` | Quality scripts of the git pre-commit gate |
| `lifecycle` | `.devcontainer/hooks/lifecycle/` | `*.local.sh` is never touched |
| `image-hooks` | `.devcontainer/images/hooks/` | Same |
| `shared-utils` | `.devcontainer/hooks/shared/utils.sh` | |
| `p10k` | `.devcontainer/images/.p10k.zsh` | |
| `settings` | `.devcontainer/images/.claude/settings.json` | `~/.claude/settings.json` is never written |
| `compose` | `.devcontainer/docker-compose.yml` | The `devcontainer` service comes from the template; everything else of the project (services, volumes, networks, secrets, configs, `name`, `x-*`) is merged over it (needs `yq`). A volume or network that both define keeps the project's value and is named; a file with YAML anchors is kept whole |
| `mcp-template`, `mcp-fragments` | `.devcontainer/images/` | |
| `features` | `.devcontainer/features/` | |
| `docs` | `.devcontainer/images/.claude/docs/`, `~/.claude/docs/` | Same rule as every file: refreshed when nobody changed it here. Never replaced when its `verified` date is later here; `learned/` never touched. The index is rebuilt with the template's `reindex.py` |
| `templates` | `.devcontainer/images/.claude/templates/`, `~/.claude/templates/` | |
| `devcontainer` | `.devcontainer/devcontainer.json` | `devcontainer.local.json` is merged over the template (needs `node`). Without it, a file that differs is kept and its difference printed |
| `dockerfile` | `.devcontainer/Dockerfile` | |
| `vscode` | `.vscode/settings.json` | Missing keys are added; the project's values win |

To follow the template and keep one's own features, extensions or variables: move
them to `.devcontainer/devcontainer.local.json`, then `--replace devcontainer`.
Offer to write that file from the printed difference.

**Infrastructure projects** (`modules/`, `stacks/` or `ansible/` at the root,
detected, no option) are also compared with `kodflow/infrastructure-template`:
`modules`, `stacks`, `ansible`, `packer`, `ci`, `tests`. That template ships none of
these folders today: the script says `infrastructure-template ships no component,
nothing to sync` and writes nothing. Anything under `inventory/` or `docs/`, and
`terragrunt.hcl`, `.env*`, `CLAUDE.md`, `AGENTS.md`, `README.md`, `Makefile`, is
never written: an absent one is reported.

## Published features

The script compares each `ghcr.io/kodflow/devcontainer-features/*` version with the
template's, and counts those it could not read as `unknown`: say how many.

- **In a project**, a feature pinned `:1` is resolved again at each rebuild. If one
  looks outdated after an update, tell the user to run "Dev Containers: Rebuild
  Without Cache": a plain rebuild reuses the cached layer. `--fix-features`
  refreshes the caches first, but it empties the Docker build cache of the whole
  machine and deletes `~/.devcontainer/features` (left alone when the home folder is
  itself a project) and `~/.cache/devcontainer-cli/features`: run it only after a yes
  to a question that names all three.
- **In the template repository**, whose files the script leaves alone, `changed
  since version X` means a forgotten version bump: the registry keeps the old code.
  Propose the repair. On a yes: create the branch
  `chore/bump-stale-features-<date>`, run `--fix-features` (it bumps and stages),
  commit, push, open the pull request with the forge MCP, else `gh`.
