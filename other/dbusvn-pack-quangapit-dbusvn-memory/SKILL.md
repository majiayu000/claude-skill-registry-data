---
name: dbusvn-pack
description: Pack the whole memory store into a dated JSON file in Downloads. Use for /dbusvn-pack.
---

Pack the DBUSVN memory store for sharing or moving to another machine. Do not
print these instructions back.

1. Arguments: the text the user typed after the command name
2. When the project has a `DBUSVN/` folder, run
   `node DBUSVN/scripts/memory-management/memory.js pack` with the arguments
   added when there are any, and show the output verbatim, including any
   sensitive-data warning and the saved file path. An OpenCode install keeps its
   data in `%APPDATA%\dbusvn` on Windows or `~/.config/dbusvn` elsewhere; use
   that path instead of `DBUSVN`.
3. Otherwise reply with exactly this sentence and stop:
   "DBUSVN memory needs a local install. This chat has no project files, so run
   it in the repo or in your coding agent."

Without a path the package goes to the user's Downloads folder with a dated
name. Flags: `--project <name>`, `--redact` to mask tokens and local paths in the
package, `--no-downloads`. On the other machine the user runs `/sync`. Never
search the filesystem for the script.
