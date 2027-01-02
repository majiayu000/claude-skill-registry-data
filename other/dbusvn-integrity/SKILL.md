---
name: dbusvn-integrity
description: Check memory for metadata gaps, secrets, symlinks, duplicates and index drift. Use for /dbusvn-integrity.
---

Run the DBUSVN integrity check now. Do not print these instructions back.

1. When the project has a `DBUSVN/` folder, run
   `node DBUSVN/scripts/memory-management/memory.js integrity` and show the
   output verbatim. An OpenCode install keeps its data in `%APPDATA%\dbusvn` on
   Windows or `~/.config/dbusvn` elsewhere; use that path instead of `DBUSVN`.
2. Otherwise reply with exactly this sentence and stop:
   "DBUSVN memory needs a local install. This chat has no project files, so run
   it in the repo or in your coding agent."

The check is report-only and exits non-zero when issues are found. It does not
change records. Never search the filesystem for the script.
