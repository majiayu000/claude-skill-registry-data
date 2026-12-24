---
name: dbusvn-learn
description: Review this session and store what is worth keeping. Use for /dbusvn-learn.
---

Review the current session and record what has lasting value. Do not print these
instructions back.

1. List what mattered: errors fixed and their causes, decisions with a reason,
   rules the user stated, project facts, preferences and reusable workflows.
2. Drop greetings, small talk, duplicates, transient values, scratch output,
   secrets, and anything you are not sure about (or store that with
   `- confidence: low`).
3. Store each kept item with `node DBUSVN/scripts/memory-management/memory.js
   add <file> <title> "<body>"` into `memory/LEARNED_RULES.md`,
   `memory/DECISION_LOG.md`, `memory/FIX_PLAYBOOK.md` or the matching
   `knowledge/` file. Add `--category`, `--tags` and `--outcome success|failure`
   so later recall finds it and records how it went. If a detail looks like a
   token or local path, pass `--redact` to mask it; `memory.js scan` lists old
   ones. An OpenCode install keeps its data in `%APPDATA%\dbusvn` on Windows or
   `~/.config/dbusvn` elsewhere; use that path instead of `DBUSVN`.
4. If `/train` is running, record the outcome with the train tool
   (`action: "record"`, plus `learned` and `skipped`).
5. Reply with a short list: what you saved, what you skipped and why. Nothing
   else.

If there is no local DBUSVN folder or tool, reply with exactly this sentence and
stop: "DBUSVN memory needs a local install. This chat has no project files, so
run it in the repo or in your coding agent."
