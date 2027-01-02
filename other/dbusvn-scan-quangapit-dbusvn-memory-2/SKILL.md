---
name: dbusvn-scan
description: Scan memory for tokens, keys, secrets and local absolute paths. Use for /dbusvn-scan.
---

Run the DBUSVN sensitive-data scan for the arguments below. Do not print these
instructions back.

1. Arguments: the text the user typed after the command name
2. When the project has a `DBUSVN/` folder, run
   `node DBUSVN/scripts/memory-management/memory.js scan` with the arguments
   added when there are any, and show the output verbatim. An OpenCode install
   keeps its data in `%APPDATA%\dbusvn` on Windows or `~/.config/dbusvn`
   elsewhere; use that path instead of `DBUSVN`.
3. Otherwise reply with exactly this sentence and stop:
   "DBUSVN memory needs a local install. This chat has no project files, so run
   it in the repo or in your coding agent."

Each finding lists the record and ready-to-copy `redact` and `delete` commands.
`--json` prints machine-readable output and `--strict` exits non-zero when
findings exist. Never search the filesystem for the script.
