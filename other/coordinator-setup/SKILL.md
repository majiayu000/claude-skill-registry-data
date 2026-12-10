---
name: coordinator-setup
description: Inspect this machine and configure or customize Coordinator's external config (~/.config/coordinator/config.json and instructions.md).
disable-model-invocation: true
---

# Coordinator Setup

Help the user configure Coordinator for their computer and workflow, or change their settings later. All personal settings live outside the Coordinator repo in `~/.config/coordinator/` (or `COORDINATOR_CONFIG` when set) so repo updates never overwrite them.

The helper CLI is `../coordinator/scripts/config_ctl.py` relative to this skill's folder (or `~/.claude/skills/coordinator/scripts/config_ctl.py` once linked). Never hand-edit `config.json` without validating through `config_ctl.py`: invalid keys or types stop Coordinator scripts.

## 1. Detect what is installed

Run:

```sh
python3 ~/.claude/skills/coordinator/scripts/config_ctl.py --detect
```

Summarize in a few short lines:
- Machine OS and Python version
- Base tools (`claude`, `git`, `python3`)
- Session runtime (`hc` and `Herdr.app` — required for full `/coordinator` sessions today; `fleet-sweep`, `backlog_check.py`, and `config_ctl.py` work standalone without Herdr)
- Optional integration tools (`gh` login status for PR and issue watching, `tmux`, `inbox` plugin, `Vignette`)
- Whether `~/.config/coordinator/config.json` and `instructions.md` exist and pass validation
- Whether the `compact` SessionStart hook and `watcher_check.py` scheduler are installed

If a required tool is missing (`claude`, `git`, `python3`, or `hc`/`Herdr.app` when they want `/coordinator` sessions), show the user how to install it and wait for them to confirm before moving on.

## 2. Ask what to customize

Skip anything already settled unless the user asked to change it. Ask concise questions about only the relevant choices:

1. **Runtime and Herdr enhancements**: Keep `"auto"` (which selects `"herdr"`). Ask whether to auto-split the `inbox` side pane (`herdr.split_inbox`) and pin coordinators in the sidebar (`herdr.pin_coordinator`), and offer the Coordinator Herdr layout from `SETUP.md` if not installed yet.
2. **Folders and limits**: Default `notes_dir` (`~/.config/coordinator/backlogs`), `worktree_template` (`<parent>/worktrees/<repo>/<name>`), `max_working_delegates` (`3`), `max_global_working_delegates` (`4`), `max_asks` (`5`), and `idle_hours` (`24`).
3. **Identity and asks check**: Ask for the first-person name or pronouns they want `user_names` to track when checking notes (`backlog_check.py`), and any recurring ask phrases (`open_ask_patterns`).
4. **Delegate flags and integrations**: Common `delegate_claude_args` such as `["--autocompact", "300000"]`, `delegate_env`, `github` (`auto` / `on` / `off`), `inbox` (`auto` / `on` / `off`), or domain-specific overrides under `domains.<name>`.
5. **Personal workflow rules (`instructions.md`)**: Ask if they want standing plain-English rules in `~/.config/coordinator/instructions.md` (for example branch prefixes, Graphite / Linear / Jira habits, or test rules). Coordinator loads this file on start and resume and passes its path to new delegates.
6. **Optional automation**: Ask before adding the `compact` SessionStart hook in `~/.claude/settings.json` or the `watcher_check.py --send` scheduler from `SETUP.md`.

## 3. Preview, apply, and verify

For typed settings in `config.json`:

1. Run `--set KEY=VALUE ... --dry-run` (or `--unset KEY ... --dry-run`) first and show the user the diff. Dotted keys work, such as `herdr.split_inbox=false` or `domains.writing.github=off`. Only write keys that differ from defaults.
2. Wait for the user's yes, then run `config_ctl.py --set ...` without `--dry-run`.
3. Write or update `~/.config/coordinator/instructions.md` cleanly if they chose standing prose rules.
4. Always run:

```sh
python3 ~/.claude/skills/coordinator/scripts/config_ctl.py --check
```

Report what changed, what stayed at default, and how to run `/coordinator <domain>`.

## Ongoing customization

When the user asks to change a preference later ("raise my delegate cap to 5", "turn off GitHub for my writing domain", "tell delegates to use `gt create`"), route typed settings through `config_ctl.py --set` and standing prose rules into `instructions.md`, then confirm with `--check`.
