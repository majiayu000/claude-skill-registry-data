---
name: dbusvn-cleanr
description: Remove duplicate, outdated and low-value records. Add scan for a report only. Use for /dbusvn-cleanr.
---

Run the DBUSVN cleanup for the arguments below. Do not print these instructions
back.

1. Arguments: the text the user typed after the command name
2. If a `cleanr` tool exists, call it with `dryRun` true when the arguments
   contain `scan`, otherwise call it with no arguments.
3. Otherwise, when the project has a `DBUSVN/` folder, run
   `node DBUSVN/scripts/dbusvn-commands.js cleanr`, or
   `node DBUSVN/scripts/dbusvn-commands.js cleanr scan` for the report only, and
   show the output verbatim.
4. Otherwise reply with exactly this sentence and stop:
   "DBUSVN memory needs a local install. This chat has no project files, so run
   it in the repo or in your coding agent."

`/cleanr` runs by itself, with no `yes`. It archives duplicates, outdated and
low-value records in `memory/ARCHIVE.md`; their text is kept, never deleted. The
only thing dropped is an empty template stub. `/cleanr scan` reports without
changing anything. Never search the filesystem for the script.
