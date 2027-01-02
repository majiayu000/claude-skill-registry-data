---
name: dbusvn-sync
description: Update memory from the newest shared pack in Downloads. Use for /dbusvn-sync.
---

Update DBUSVN memory from a shared package. Do not print these instructions back.

1. Arguments: the text the user typed after the command name
2. When the project has a `DBUSVN/` folder, run
   `node DBUSVN/scripts/memory-management/memory.js sync` with the arguments
   added when there are any, and show the output verbatim, including every
   conflict line. An OpenCode install keeps its data in `%APPDATA%\dbusvn` on
   Windows or `~/.config/dbusvn` elsewhere; use that path instead of `DBUSVN`.
3. Otherwise reply with exactly this sentence and stop:
   "DBUSVN memory needs a local install. This chat has no project files, so run
   it in the repo or in your coding agent."

With no arguments it picks the newest `dbusvn-pack-*.json` in the user's
Downloads folder, adds new records and keeps local copies on conflicts; a backup
is saved first. Flags: `--prefer incoming`, `--dry-run`, `--redact`,
`--project <name>`. Never search the filesystem for the script.
