---
name: update-harness-config
visibility: public
category: meta
description: A2MC's version of Claude Code's built-in update-config skill — configure the Claude Code harness through .claude/settings.json and the hooks in .claude/hooks/ safely in this repository. Use it instead of update-config here whenever a hook, a permission rule or an environment variable is added, changed or removed — "add a hook", "add a PreToolUse / PostToolUse / Stop hook", "register a hook in settings.json", "when Claude runs X, do Y", "remind the agent before X", "block X", "allow X without prompting", "set an env var for Claude". Adds what the built-in does not know here — the settings file ships on both sync legs, hooks run under the system python3, a registered hook's filename is an interface, a hook never raises, nothing is written to the system temp, and every harness change carries its own test, a dev log and a version bump.
modes:
  requires_fates: false
  nutrient_pathway: any
  scope: [process]
  summary: "Change .claude/settings.json and .claude/hooks/ safely — read first, merge, stdlib hooks for the system python3, test only that hook, log the change."
gates:                     # the checkers that judge this skill's steps; the field runs nothing
  - tool: tools/check_harness_change_logged.py   # check 28: a changed harness component carries a dev log in the same commit
    when: commit
    blocks: true
    args: --staged
  - tool: tools/check_settings_hook_commands.py   # check 37: a hook command names its hook through the project-directory variable
    when: commit
    blocks: true
    args: --staged
  - tool: tools/generate_skill_graph.py   # check 27: the skill graph is current
    when: commit
    blocks: false
    args: --check
  - tool: tools/harness_query.py   # check 27: no new structural gap against the audit baseline
    when: commit
    blocks: false
    args: "--audit --baseline check"
---

# update-harness-config — change .claude/settings.json and .claude/hooks/ safely

Claude Code ships a generic update-config skill for its settings files. Its mechanics are right, and its reference material is kept below. It does not know this repository: what ships, which Python runs a hook, which names other files depend on, what a change must carry, or where scratch files may go. **In this repository use this skill instead.** For a settings key it does not cover, the built-in skill carries Claude Code's full settings schema.

## Read this first: what is different here

1. **Read before you edit or run anything.** Read `.claude/settings.json` end to end, and every hook you touch end to end. Search where each is used: `git grep -n <hook filename>` (tests, skills, docs, sync scripts). Read its test, and the log of the commit that added it (`git log --format='%h %s' -- <path>`). State its purpose in one line before changing it (`<auto-memory>/feedback_read_a_script_end_to_end_before_running_or_editing`).
2. **Which settings file.**

   | file | scope | in this repository |
   |---|---|---|
   | `.claude/settings.json` | the project | tracked, and it SHIPS: the public sync leg copies it whole, the downstream-project leg merges it into the project's own (keeping the project's entries that do not point into `.claude/hooks/`). So no machine paths, no personal preferences, no secrets; a command names a hook through `${CLAUDE_PROJECT_DIR}` |
   | `.claude/settings.local.json` | you, in this clone | for anything personal. Confirm git ignores it before writing it (`git check-ignore -v .claude/settings.local.json`): in some clones only a personal git config ignores it, not the repository's `.gitignore` |
   | `~/.claude/settings.json` | you, in every project | outside the repository; change it only when asked |

3. **Hooks run under the system `python3`.** `settings.json` starts each hook as `python3 "<hook>"`, and Claude Code runs it with its own PATH, which may not include the A2MC environment. On an HPC login node that `python3` can be as old as 3.6. So a hook uses the standard library only, and 3.6 syntax (no `from __future__ import annotations`, no `:=`, no `dataclasses`). A hook that needs a newer Python for a checker starts the checker itself with `A2MC_PYTHON`, else `~/a2mc_env/bin/python` (the pattern in `.claude/hooks/remind-kg-html.py`, `interpreter()`).
4. **A registered hook's filename is an interface.** `settings.json` names it, and so may tests, skills and docs. A registered command that points at a missing file breaks every call of that event. Never rename or move one; edit its content (`.claude/hooks/block-registered-hook-rename.py` refuses the rename; `<auto-memory>/feedback_registered_hook_filename_is_an_interface`).
5. **A hook never raises, and says what it does in its docstring.** Follow the existing hooks:
   - **name by behaviour:** `block-` or `require-` for one that denies, `remind-` for one that only adds context, `check-` for a Stop check;
   - **docstring:** the event and what it does in its first line; `visibility: public`; WHY (with the log that motivated it); WHAT IT DOES or GATES; OVERRIDE, if it denies; DEGRADES (what happens with no transcript or a missing input); Author;
   - **never raise:** wrap `main()` in `try/except` and exit 0. A hook that crashes is reported and the action goes ahead, so a broken gate passes silently;
   - **deny** with `{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "..."}}`, a reason that names exactly what to do, and a declared override on the command (`<NAME>_OVERRIDE="<why>"`, at least 10 characters, so the reason lands in the transcript; `.claude/hooks/require-run-skill-before-submit.py`);
   - **remind** with `{"hookSpecificOutput": {"hookEventName": "PreToolUse", "additionalContext": "..."}}` (`.claude/hooks/remind-kb-before-source.py`);
   - **evidence from the session:** read the payload's `transcript_path`, count only what comes after the newest `compact_boundary` record (a compaction drops file and skill text from context), skip the hook's own `tool_use_id`, and with no transcript skip that check rather than fail;
   - **state across calls** goes under the repository's `tmp/.harness_governs/`, never the system temp;
   - **cost:** a transcript can be hundreds of MB. Filter lines by substring before `json.loads`, and stay inside the timeout (10 seconds by convention).
6. **Scratch files go under the repository's `tmp/`.** Never `/tmp`, `/scratch`, `/dev/shm`, `$SCRATCH` or `$TMPDIR` (a site rule on NERSC systems, and this repository's everywhere). The built-in skill's proof step writes `/tmp/claude-hook-check.txt`; here the same marker file goes under the repository's `tmp/` (recipe step 8).
7. **Test only the hook, with its own scratch folder.** One test file per hook, `tests/test_<hook>_hook.py`. It runs the REAL hook as a subprocess with `python3` and `PATH=/usr/bin:/bin`, as the harness does, and includes controls that must FAIL, plus a broken payload that must exit 0 and print nothing. Run only that file: `~/a2mc_env/bin/python -m pytest tests/test_<hook>_hook.py --basetemp=tmp/pytest_<hook>`. Never run the whole suite to check one hook: the suite's shared scratch folder is wiped by every session that starts, and concurrent runs of it once erased this clone's `core.hooksPath`.
8. **Every harness change carries its record.** In the same commit:
   - a development log, where the repository keeps them (`memory/dev_logs*/`; pre-commit refuses a harness change without one, `tools/check_harness_change_logged.py`);
   - a version bump (the `CLAUDE.md` status line, `README.md`, the changelog in `memory/a2mc_development_history.md`);
   - the harness graphs regenerated (`tools/generate_harness_graph.py`, with and without `--overview`, and `tools/generate_skill_graph.py`).

   Before editing a file, `python3 tools/harness_query.py --touches <path>` lists the checks that govern it.

## Recipe: add a hook

1. **Decide** the event, the matcher and the behaviour (deny, remind or record), and check nothing already does it: `jq '.hooks' .claude/settings.json`, then read every hook on that event and matcher end to end.
2. **Copy the closest precedent's structure**, after reading it and its test end to end.
3. **Write** `.claude/hooks/<prefix>-<what>.py`: standard library, 3.6 syntax, the docstring of item 5.
4. **Pipe-test it raw under the system Python**, once with a payload that should trigger it and once with one that should not:
   ```bash
   echo '{"tool_name":"Bash","tool_input":{"command":"ls"},"session_id":"t"}' \
     | env PATH=/usr/bin:/bin python3 .claude/hooks/<hook>.py; echo "exit $?"
   ```
   Check the exit code AND the output. Fix and repeat until both are right.
5. **Register it** by appending to the event and matcher's group in `.claude/settings.json`, never replacing an array: `{"type": "command", "command": "python3 \"${CLAUDE_PROJECT_DIR}/.claude/hooks/<hook>.py\"", "timeout": 10}`. A new matcher gets its own group. Easiest: copy an existing entry from `.claude/settings.json` and change only the hook's filename. Pre-commit check 37 (`tools/check_settings_hook_commands.py`) refuses a hook command that names its hook any other way.
6. **Validate the JSON** every time, because a malformed `settings.json` silently disables every setting in it:
   ```bash
   jq -e '.hooks.PreToolUse[] | select(.matcher == "Bash") | .hooks[] | .command' .claude/settings.json
   ```
   Exit 0 and your command listed: correct. Exit 4: the matcher did not match. Exit 5: malformed JSON or wrong nesting.
7. **Write its test** (item 7) and run only that file.
8. **Prove it fires in this session**, for a `PreToolUse` or `PostToolUse` hook on a tool you can call now: temporarily prefix its command with `echo "$(date) hook fired" >> "${CLAUDE_PROJECT_DIR}/tmp/hook-fired.txt"; `, call the tool, read the file, then remove the prefix and the file, whether the proof passed or not. If it did not fire but steps 4 and 6 passed, the settings watcher has not reloaded: the user opens `/hooks` once, or restarts.
9. **Record it** (item 8), commit by explicit path, and tell the user it is live, or that it needs `/hooks` or a restart.

## Recipe: change or remove a hook

- **Change:** read it, its test and its callers; edit the content, never the filename; run its test; record it.
- **Remove:** take its entry out of `settings.json` and delete the file in the SAME commit (a registered command pointing at a missing file breaks every call of that event); then prune its test and every mention `git grep -n <hook filename>` finds; record it.

## Recipe: permissions and environment variables

Merge into existing arrays; never replace them. Remember that `.claude/settings.json` ships: a permission or variable set there applies to every downstream user, so anything personal goes into `.claude/settings.local.json`, and nothing secret goes into either tracked file.

```json
{ "permissions": { "allow": ["Bash(git status)", "Bash(npm *)"] } }
```

Rule syntax: an exact command `"Bash(npm run test)"`; a prefix `"Bash(git *)"`; a tool alone `"Read"`; file paths use `Edit(path)` for every file-writing tool and `Read(path)` for reads.

## Reference (from the built-in update-config)

**Hook structure:**

```json
{ "hooks": { "<Event>": [ { "matcher": "Bash|Edit", "hooks": [ { "type": "command", "command": "...", "timeout": 10 } ] } ] } }
```

**Events** this repository uses or may: `PreToolUse` (before a tool, can deny), `PostToolUse` (after a tool succeeds), `PostToolUseFailure`, `Stop` (when the turn ends), `SessionStart`, `UserPromptSubmit`, `PreCompact`, `PostCompact`, `Notification`, `PermissionRequest`. Tool matchers name tools: `Bash`, `Read`, `Write`, `Edit`, `NotebookEdit`, `Agent`.

**Input on stdin:** `session_id`, `tool_name`, `tool_input`, `tool_response` (PostToolUse only), and, as the hooks here use them, `transcript_path` and `tool_use_id`.

**Output (JSON on stdout):** `systemMessage` (shown to the user), `continue` and `stopReason`, `suppressOutput`, `decision` and `reason` (PostToolUse, Stop, UserPromptSubmit), and `hookSpecificOutput` with `hookEventName` plus `additionalContext` (text injected for the model), `permissionDecision` (`allow`, `deny` or `ask`; PreToolUse) with `permissionDecisionReason`, or `updatedInput` (PreToolUse). The hooks here exit 0 and speak only through this JSON.

**Per-hook fields:** `timeout` in seconds; `if` (permission-rule syntax, e.g. `"Bash(git *)"`) to start the hook only for matching calls; `onFailure` (`continue`, the default, or `block`).

**Hook types:** `command` (the only type used here), `prompt` and `agent`.

## Footguns

- **Replacing an array instead of merging** into it: every existing hook in that group is gone.
- **A hook written for a newer Python** than the system one: it fails to load, the failure is reported, and the action goes ahead as if the hook did not exist.
- **A hook that raises** behaves the same way: a gate that crashes is a gate that passes.
- **Running the test suite to check a hook**, rather than the hook's own test with its own scratch folder.
- **A machine path or a secret in `.claude/settings.json`**: it ships.
- **A malformed `settings.json`** disables every setting in it, silently. Validate with `jq` after every edit.
- **Renaming a registered hook.**

## Cross-references

- **Claude Code's built-in update-config:** the generic version, and the full settings schema.
- **`add-skill`** when a new hook comes with a skill describing it, and **`refine-skill`** when a change touches an existing skill.
- **Precedent hooks:** `.claude/hooks/require-run-skill-before-submit.py` (deny on evidence from the transcript), `.claude/hooks/remind-kb-before-source.py` (a once-per-session reminder with state under `tmp/`), `.claude/hooks/remind-kg-html.py` (starting a newer Python for a checker), `.claude/hooks/block-registered-hook-rename.py` (the filename rule).
- **Tools:** `tools/harness_query.py` (what governs a path), `tools/check_harness_change_logged.py` (the record a harness change owes), `tools/check_settings_hook_commands.py` (the form of a hook command, check 37), `tools/generate_harness_graph.py`.

## Notes

- **Branch fit:** generic. The repository-specific facts above are read from this repository's files: the sync legs' INCLUDE lists, `.claude/settings.json`, the hooks.

