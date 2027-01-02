---
name: dbusvn-redact
description: Mask tokens, keys or local paths in one memory record. Use for /dbusvn-redact.
---

Mask sensitive data in one DBUSVN memory record. Do not print these instructions
back.

1. Arguments: the text the user typed after the command name
2. If the arguments are empty, reply with: "Usage: /redact <file> <title>" and
   stop.
3. When the project has a `DBUSVN/` folder, run
   `node DBUSVN/scripts/memory-management/memory.js redact` with the file and
   title from the arguments, quoting the title when it contains spaces, and show
   the output verbatim. An OpenCode install keeps its data in `%APPDATA%\dbusvn`
   on Windows or `~/.config/dbusvn` elsewhere; use that path instead of `DBUSVN`.
4. Otherwise reply with exactly this sentence and stop:
   "DBUSVN memory needs a local install. This chat has no project files, so run
   it in the repo or in your coding agent."

The command masks matches as `[REDACTED: <kind>]`, saves a backup first and
leaves a clean record unchanged. Never search the filesystem for the script.
