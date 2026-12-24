---
name: dbusvn-search
description: Search memory and get the relevant records first. Use for /dbusvn-search.
---

Search the DBUSVN memory for the arguments below. Do not print these
instructions back.

1. Arguments: the text the user typed after the command name
2. If a `search` tool exists, call it with `query` set to the arguments.
3. Otherwise, when the project has a `DBUSVN/` folder, run
   `node DBUSVN/scripts/dbusvn-commands.js search "<arguments>"` and show the
   output verbatim. An OpenCode install keeps its data in `%APPDATA%\dbusvn` on
   Windows or `~/.config/dbusvn` elsewhere; use that path instead.
4. Otherwise reply with exactly this sentence and stop:
   "DBUSVN memory needs a local install. This chat has no project files, so run
   it in the repo or in your coding agent."

Matching is word based and reads `- tags:` as well as title and body, so a
record saved as "connection to the database" comes back for "database
connection". Never search the filesystem for the script.
