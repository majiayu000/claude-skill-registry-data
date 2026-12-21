---
name: update
description: Updates the installed CatKit plugin to the latest version after you agree, and says what changed and that a restart is needed.
disable-model-invocation: true
---

1. Run `node "${CLAUDE_PLUGIN_ROOT}/scripts/update.mjs"`. It changes nothing: it shows the installed version, the latest on
   GitHub and what each newer version changed. If you are up to date, say so and stop.
2. If an update is available, show the changes in a few lines (what is new, anything that changes how a command behaves) and say
   what the update does: it runs two `claude plugin` commands that change files in the owner's Claude plugin folder, not in any
   project, and it needs a restart afterwards. **Ask yes or no.** Never update without the yes.
3. After a yes, run `node "${CLAUDE_PLUGIN_ROOT}/scripts/update.mjs" --apply` and show the result. If it says the `claude`
   program was not found, or a command failed, give the commands it lists for the owner to run in a terminal; do not retry
   in another way.
4. Say that the owner must restart Claude Code to load the new version (VS Code: "Developer: Reload Window", then a new chat),
   and that this chat keeps the old one. After the restart, suggest `/catkit:version` to confirm it, and `/catkit:kit-check`
   in each project to see which copied files differ from the new templates. Files copied into a project never change by
   themselves; take over only what the owner wants.

It sends nothing about the owner or a project: it reads two public files from the CatKit repository, then runs the plugin
commands.
