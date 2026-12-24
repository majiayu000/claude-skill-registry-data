---
name: dbusvn-restore
description: Restore memory from the backup /clearmemory kept. Add yes to replace current records. Use for /dbusvn-restore.
---

Run the DBUSVN restore for the arguments below. Do not print these instructions
back.

1. Arguments: the text the user typed after the command name
2. If a `restorememory` tool exists, call it with `confirm` true when the
   arguments contain `yes`, otherwise false.
3. Otherwise, when the project has a `DBUSVN/` folder, run
   `node DBUSVN/scripts/dbusvn-commands.js restore` or
   `node DBUSVN/scripts/dbusvn-commands.js restore yes`, and show the output
   verbatim.
4. Otherwise reply with exactly this sentence and stop:
   "DBUSVN memory needs a local install. This chat has no project files, so run
   it in the repo or in your coding agent."

Without a yes, show the preview only: the restore replaces every record in
memory with the backup, and nothing keeps the records it replaces.

Never search the filesystem for the script.
