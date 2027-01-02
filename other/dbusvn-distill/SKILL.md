---
name: dbusvn-distill
description: Preview or merge near-duplicate records into one distilled entry. Use for /dbusvn-distill.
---

Run DBUSVN knowledge distillation for the arguments below. Do not print these
instructions back.

1. Arguments: the text the user typed after the command name
2. When the project has a `DBUSVN/` folder, run
   `node DBUSVN/scripts/memory-management/memory.js distill` with the arguments
   added when there are any. When the arguments contain `yes`, add `--yes`
   instead of the word `yes`. Show the output verbatim. An OpenCode install
   keeps its data in `%APPDATA%\dbusvn` on Windows or `~/.config/dbusvn`
   elsewhere; use that path instead of `DBUSVN`.
3. Otherwise reply with exactly this sentence and stop:
   "DBUSVN memory needs a local install. This chat has no project files, so run
   it in the repo or in your coding agent."

The default preview changes nothing. `--yes` merges clusters, keeps every unique
detail, marks copies `status: superseded` and saves a backup first. `--file
<path>` limits the scope and `--threshold <0..1>` changes similarity. Never
search the filesystem for the script.
