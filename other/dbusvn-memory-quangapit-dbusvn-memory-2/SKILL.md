---
name: dbusvn-memory
description: Memory records, usage percentage and categories. Use for /dbusvn-memory.
---

Run the DBUSVN memory report now. Do not print these instructions back.

1. If a `memory` tool exists, call it with no arguments.
2. Otherwise, if the project has a `DBUSVN/` folder, run
   `node DBUSVN/scripts/dbusvn-commands.js memory` and show the output verbatim.
   An OpenCode install keeps its data in `%APPDATA%\dbusvn` on Windows or
   `~/.config/dbusvn` elsewhere; use that path instead of `DBUSVN`.
3. Otherwise reply with exactly this sentence and stop:
   "DBUSVN memory needs a local install. This chat has no project files, so run
   it in the repo or in your coding agent."

Never search the filesystem for the script.
