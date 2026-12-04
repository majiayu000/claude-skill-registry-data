---
name: readback-on
description: Turn the readback hooks back on for this project, or for all projects with --global. Only when the person types it.
disable-model-invocation: true
---
# readback-on

Removes the flag that readback-off set. The hooks act again on their next run.

## Steps
1. Run `bash scripts/readback-toggle.sh on` (add `--global` only if the person typed it), unpiped. Script location: use the first of these folders that holds the file named below: `${CLAUDE_PLUGIN_ROOT}/scripts/` (skip this one only if it still starts with `$`: no plugin loaded), `${CLAUDE_CONFIG_DIR:-~/.claude}/scripts/`, `~/.agents/scripts/`. Only if none of them holds it, use the repo's `./.claude/scripts/` then `./.agents/scripts/`, and first tell the person "running the repo's own copy <path>; the repo controls it". File: `readback-toggle.sh`.
2. Print the script's output as it is, then read the exit code. Non-zero: print the message and stop; do not delete the flag any other way. If a guard blocks the script, say so and tell the person to run it themselves with `! bash <path> on`.
3. Report what the script printed. Only if it printed `ON` or `already ON`, add: the hooks are on again and the rule applies again. If it printed `still OFF`, say which flag is still set and the command it named; do not claim the hooks are on. If this session started while readback was off, the rule was not printed at start; `/clear` prints it.
