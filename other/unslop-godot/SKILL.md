---
name: unslop-godot
description: >-
  Find and fix the mistakes AI assistants make in Godot code against the project's own Godot version. Use it when debugging a Godot game, checking AI edits, reviewing or unslopping GDScript,
  scenes, resources, shaders and project settings, or assessing a Godot 4 upgrade such as 4.7 to 4.8. Handles pasted errors and symptoms without logs ("the player falls through the floor",
  "a button does nothing", "a sound plays twice", "Alt+Enter stopped working", "it breaks when exported"). Finds Godot 3 leftovers, invented APIs, type errors, delta bugs, missing paths and
  signals, store build problems and silent changes after upgrading. Can compare two releases without editing the project. It repairs existing code. It does not write new features.
license: MIT
metadata:
  version: "0.3.0"
  facts: "4.0-4.8"
  compatibility: Godot 4.0+ projects and GDScript. Needs Node.js 20 or later. A Godot binary is optional for static checks.
allowed-tools: Read Grep Glob Bash(node ${CLAUDE_SKILL_DIR}/scripts/unslop.mjs *)
---

# unslop-godot

Repair existing Godot code. Keep the user's scope and style. You do not write new features. For a review or an upgrade assessment, leave the code unchanged.

`unslop` below means `node "<skill folder>/scripts/unslop.mjs"` from the project directory. The skill folder holds this file (`${CLAUDE_SKILL_DIR}` in Claude Code). Use Node.js 20+ and add `--no-color` for text. With MCP, use the corresponding `unslop_*` tool. Without either, read `references/no-shell-mode.md`.

## 1. Pin the version

On a trusted project, run `unslop version` in the folder with the symptom. Check the target, its source, and the engine actually available. A project can pin a target in `.unslop.toml`. An installed editor alone cannot tell you what versions the game must support.

On unfamiliar code, use a trusted installation of the skill. Start with `unslop scan` or a static upgrade comparison. Read the target from the output. Defer `version`, `doctor` and engine runs until you trust the project and any `godot_path` it sets. Even discovery runs executables with `--version`.

- For a paste, use a temporary directory and the actual file names. Pass the stated target, e.g. `unslop scan --godot 4.3`. If unknown, state that the newest facts are an assumption. Ask for the version when it changes the fix.
- For Godot 3, read `references/godot3-to-4.md`. A port needs a request for one. Skip Godot 4 engine checks.
- For an API question, look it up and answer directly. Check inherited members, arguments and the version that added the name before proposing a replacement.

```
unslop lookup move_and_slide
unslop lookup Control.add_theme_sound_override --godot 4.8
```

## Comparing releases or diagnosing an upgrade

For “can we move to 4.8?” run `unslop upgrade --to 4.8`. If the project already moved from 4.7, run `unslop upgrade --from 4.7 --to 4.8`. Use the actual starting version. With MCP call `unslop_upgrade` with `to` and optionally `from`.

Both passes read today's files. The comparison leaves the project and report history alone. Prioritize new errors, then behavior changes. Separate existing problems and findings that disappear on the new version. Disappearance alone proves no repair. For trusted projects, add `--engine` to compare loads on two copies when both matching stable builds are available. A clean load cannot prove that a callback ran.

Read `references/godot-4.8.md` for migration fixes, 4.8 feature troubleshooting and reproduction steps. For an assessment, finish with the comparison, limits and next checks. For repairs, continue below against the requested target. Keep the original target unless the user requested the upgrade.

## 2. Scan

```
unslop scan
unslop scan --files scripts/player.gd,scripts/enemy.gd
```

Start a repair session with a full scan for the before/after report. Narrow later scans with comma-separated file paths from the project root or `--changed` in git. For a read-only review set `UNSLOP_NO_STATE=1` to skip `.unslop/state.json`. Use `--short` for a long list, `--verbose` for reasons or `--json` for a program. `unslop explain V014` shows a rule and example.

Scan exits 1 on errors by default or an unexplained incomplete parse. Exit 2 means the command failed. Read coverage warnings, especially unreadable scripts and missing plugins. Inspect the code behind `(likely)` or `(context)` findings. JSON confidence levels are high, medium, context and judgment. Keep design judgments advisory.

## 3. Check in the engine

When the engine check is available on a trusted project, use the copy-based runner. Importing can execute project code. Never launch Godot directly on the original project for these checks.

```
unslop check
unslop check --strict
```

Use strict warnings for typed code. Add `--deep` for scene construction and script initialization. Loading and building do not exercise gameplay. Read `references/engine-oracle.md` for mismatched engines and limitations. Report unavailable checks and their reason.

For speed or frame-rate symptoms and after a delta fix, compare at two frame rates and two physics rates with the same actions. Reuse the same input sequence after the repair. Treat unclear physics or real-clock results as inconclusive.

```
unslop probe
unslop probe --scene res://level.tscn --actions move_right:0-2,jump:0.5
```

## When Godot printed a message

Pass the original error or whole log. Add `--project` with the project path for the source line. Fix the earliest cause before chasing follow-on errors. If the decoder says “not recognised”, inspect the named line and verify the API separately.

```
unslop explain "Invalid call. Nonexistent function 'instance' in base 'PackedScene'."
unslop explain --log <file>
```

## When the user only says what they see

Pick the scene, node, input and expected result from the report or project. Trace what connects them in the scene file and the script. Read the matching note under `references/domains/`.

- `physics-movement.md` (falls through, floats, slides), `navigation.md` (wrong path), `math-coordinates.md` (offsets or rotations)
- `input.md` (a key does nothing), `ui.md` (a button does nothing), `signals.md` (happens twice, or a handler never fires)
- `scene-lifecycle.md` (a frozen menu, a node not found, state lost on reload), `gdscript-traps.md` (parse or scope errors)
- `audio.md`, `animation.md`, `graphics.md` (camera jitter, rendering, shaders), `performance.md`
- `saving-files.md` (a save that loads back empty), `resources-data.md`, `multiplayer.md`, `threads-async.md`
- `tool-editor.md` (inspector and plugins), `architecture.md`, `export-platforms.md` (fine in the editor, broken when exported, or a build a store refused)

A clean scan leaves runtime state open. If the cause is still unclear, ask for the smallest missing piece, such as the owning script or the first console error.

## 4. Review what the scan cannot see

For a review, use `references/review-checklist.md` on the requested changes. Consult `references/false-positives.md` before flagging a look-alike. Explicitly identify relevant blind spots such as C#, extensions, dynamically created nodes and names built at runtime. Check plausible fixes against the game's intended behavior.

## 5. Fix

Preview the same scope you mean to edit. For a targeted repair, give both commands the same `--files` or `--only` filter.

```
unslop fix --dry-run
unslop fix --backup
```

- **Auto** covers mechanical patches. Read the diff and keep a backup, especially outside git or on a dirty tree. Avoid `--allow-dirty`.
- **Review** can change behavior. Inspect and apply each relevant change with a reason. Use bulk `--tier review` only if requested.
- **Manual** requires a decision or a structural edit. Resolve it from the request and code when clear. Ask before guessing user intent, such as a new key binding. For a requested missing action see `references/domains/input.md`.

The fixer skips `project.godot`, `addons/`, `.godot/`, `*.import` and `*.uid`. Only edit project settings by hand when the requested repair calls for it. Preserve unrelated work.

## 6. Verify

Repeat the failing check with the same target, scene and inputs. Rescan touched files with `unslop scan --files scripts/player.gd` and run the full scan for cross-file changes. Recheck in Godot when available. For migrations, repeat the comparison and inspect any errors common to both releases. A regression needs a correction or rollback. `unslop restore --list` lists backups. Inspect the affected files before using `unslop restore <stamp>` so later user edits survive.

## 7. Report

For a repair session, `unslop report` summarizes the changes and ends the session. Give the user the cause, location, change, evidence and remaining decisions. Name the Godot version and distinguish a static scan, engine load and observed gameplay. Keep an assessment read-only and report it directly.

## Setup and references

- `unslop doctor` checks installation problems. `unslop facts` lists covered versions. `unslop init --dry-run` previews optional editor hooks. Set up hooks only on request. Leave unrelated findings from a hook alone.
- `references/slop-catalog.md` lists the rules. Search `references/version-cheatsheet.md` for API changes and `references/godot3-renames.md` for direct renames.
