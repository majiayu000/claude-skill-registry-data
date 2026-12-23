---
name: use-memory-mechanism
description: Use to start or resume work referencing the memory mechanism — find or create a work chunk for this repo, read prior handoff notes, log decisions/gotchas during work, and leave a handoff note before finishing. Trigger when the user says "start work", "resume work", "log a task", "handoff", "what was I doing", or before beginning a fresh implementation session.
---

# UseMemoryMechanism — conventions for persisting handoffs between sessions

Agents need somewhere to keep work items and handoff notes that outlives a
session and is visible from every machine and cloud container that works on
the repo. This kit does not pick that place for you. The environment
variable `AGENT_TECHNIQUES_MEMORY_MECHANISM` names the mechanism, and a guide
for it in this kit's `guides/<name>-workflow.md` gives the exact commands.

## Choosing where to look

1. If `AGENT_TECHNIQUES_MEMORY_MECHANISM` is set and its guide exists, read
   the guide and use its commands for the operations below.
2. If the repo hosts agent cores (`cores/` and `board/` exist), the board is
   the shared handoff channel: use the `agent-core` skill
   (`board-post.sh --kind handoff`).
3. Otherwise there is no shared mechanism. Say so once, and put the handoff
   note in your final message to the user (and in the commit message or PR
   body when you commit). Do not invent a local-only store: a note that only
   one machine can read is not a handoff.

Whatever is used must persist across sessions and machines, support work
items with a status (open / in progress / done), and accept notes on them.

## Operations

- **Find or start work.** List open work items for this repo; if none fits,
  create one before writing code and mark it in progress.
- **Read prior handoffs.** Before anything else in a resumed session, read
  the notes on the item and its parent. They are the last agent's (or your
  own past session's) notes.
- **Log as you go.** Add `decision:` and `gotcha:` notes as they happen.
- **Hand off before finishing.** Always, even mid-task:
  `handoff: done=<...>, next=<...>, traps=<...>`. Mark the item done when it is.

## Reference design/plan docs in handoffs

If the work went through the superpowers `brainstorming`/`writing-plans`
skills, they wrote a design or plan under `docs/superpowers/specs/` or
`docs/superpowers/plans/`. Point to it in the handoff
(`..., docs=docs/superpowers/plans/<file>.md`) so a resuming agent does not
have to rediscover it.

## Convention

Prefix notes with `handoff:`, `decision:`, or `gotcha:` — nothing else. This
lets future agents `grep` for the kind of context they need instead of
reading everything.
