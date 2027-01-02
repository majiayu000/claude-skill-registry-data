---
name: dbusvn-review
description: Review active records for duplicates, conflicts, review flags and low confidence. Use for /dbusvn-review.
---

Run the DBUSVN memory review now. Do not print these instructions back.

1. When the project has a `DBUSVN/` folder, run
   `node DBUSVN/scripts/memory-management/memory.js review` and show the output
   verbatim. An OpenCode install keeps its data in `%APPDATA%\dbusvn` on Windows
   or `~/.config/dbusvn` elsewhere; use that path instead of `DBUSVN`.
2. Otherwise reply with exactly this sentence and stop:
   "DBUSVN memory needs a local install. This chat has no project files, so run
   it in the repo or in your coding agent."

The review is report-only. It lists duplicate active titles, active
supersedes/merges conflicts, records marked `status: review` and low-confidence
records across `memory/`, `knowledge/` and `learning/`. Never search the
filesystem for the script.
