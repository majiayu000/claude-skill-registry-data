---
name: dbusvn-train
description: Start learning mode, stop and report, or stop and save what was learned. Use for /dbusvn-train.
---

The user invoked /train with arguments: the text the user typed after the command name

If you have neither a `train` tool nor a `DBUSVN/` folder in the project, say that
DBUSVN memory only runs where the repo is installed and stop. Do not search the
filesystem for it.

Use the `train` tool when it exists (OpenCode). Otherwise run the matching command
and show its report verbatim:

```bash
node DBUSVN/scripts/dbusvn-commands.js train yes       # start
node DBUSVN/scripts/dbusvn-commands.js train status    # current state
node DBUSVN/scripts/dbusvn-commands.js train confirm   # stop and report
```

- `yes`: start learning mode, then follow the rules below for the rest of the
  session.
- `save`: save first (see "Saving at stop"), then stop and show the report.
- `confirm`: stop and show the report.
- No argument: show the current state.

## Saving at stop

`/train save` keeps the session's knowledge before it ends. `/train confirm` does
not save anything extra.

1. List what this session learned: the kept titles plus anything you noted but did
   not store.
2. Skip what is already stored: `node DBUSVN/scripts/memory-management/memory.js search "<keyword>"`.
3. Store the rest: `node DBUSVN/scripts/memory-management/memory.js add <file> "<title>" "<body>"`.
   Knowledge goes to `knowledge/`, rules and decisions to `memory/`. One short,
   factual entry per item.
4. Then stop and show the report.

## Learning mode rules

While training is active, evaluate every message the user sends for knowledge worth
keeping. Store only what has lasting value, then record what you did with the
`train` tool (`action: "record"`) when it exists. Without the tool, keep the
counters in `MEMORY_STATE.json` by running the CLI.

Keep and store (via `DBUSVN/scripts/memory-management/memory.js add`):
- durable facts about the user, the project, tools or environment
- explicit preferences, corrections and rules
- decisions with rationale
- reusable workflows and solved errors

Drop and count as skipped:
- greetings, small talk, filler and one-off remarks
- duplicates of something already in memory
- transient state (today's numbers, temporary paths, scratch output)
- secrets, credentials and anything private

Never store junk to look productive. If a message contains nothing worth keeping,
record it only as skipped. Keep each stored entry short and factual.
