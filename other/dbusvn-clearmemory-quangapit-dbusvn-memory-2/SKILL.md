---
name: dbusvn-clearmemory
description: Delete all memory (one backup is kept). Add yes to confirm. Use for /dbusvn-clearmemory.
---

Run the DBUSVN clear for the arguments below. Do not print these instructions
back.

1. Arguments: the text the user typed after the command name
2. If a `clearmemory` tool exists, call it with `confirm` true when the arguments
   contain `yes`, otherwise false.
3. Otherwise, when the project has a `DBUSVN/` folder, run
   `node DBUSVN/scripts/dbusvn-commands.js clearmemory` or
   `node DBUSVN/scripts/dbusvn-commands.js clearmemory yes`, and show the output
   verbatim.
4. Otherwise reply with exactly this sentence and stop:
   "DBUSVN memory needs a local install. This chat has no project files, so run
   it in the repo or in your coding agent."

Never clear without an explicit yes, and never search the filesystem for the
script. `/clearmemory yes` deletes every record but copies memory/, knowledge/
and learning/ to backup/ first, in one slot: the next clear replaces that
backup. `/restorememory yes` copies it back.
