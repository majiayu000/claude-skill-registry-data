---
name: shared-memory
description: Recall durable preferences and prior decisions, or maintain the Markdown memory shared by this machine's coding agents. Check relevant shared memory before work involving deployment, operations, memory, recurring fixes, or past decisions, using context already supplied when it covers the task.
---

# Shared memory

`~/.shared-memory` points to one Markdown store (by default Claude Code's auto-memory directory for the home-directory project). Keep this single store and Claude Code's native auto-memory loading/writing; this skill adds cross-agent access, not another mandatory retrieval pipeline. Do not change private databases, transcripts, auto-memory settings or compaction to synchronize memory. `M` below is this skill's `scripts/memory.py` (default install: `~/.agents/skills/shared-memory/scripts/memory.py`).

The structured layout keeps one file per concept at `topics/<type>/<slug>.md` and generates a compact `MEMORY.md`. Search with `--type` or `--scope` to narrow the results. The top-level `status` records lifecycle (`active` by default, `historical`, or `superseded`). The nested `metadata.status` records evidence and review state. Old names resolve through the topic's `aliases`. Flat stores still use their existing indexes and archive paths.

The store belongs to coding sessions started in the home directory and to tasks dispatched from there. A separate-memory context — an OpenClaw workspace, whose assistant keeps its own `MEMORY.md` — never gets this index injected and never stores these notes; `wiring.json` lists both kinds and `scripts/memctl doctor` checks them.

## Recall only missing context

- Before starting deployment, operations, memory work, recurring fixes, or work that depends on past decisions, read the relevant topic or search for it. Use facts already supplied in the conversation or injected memory. If you are unsure whether past context matters, run a focused search.
- Claude Code injects `MEMORY.md` (the first 200 lines) natively in the home-directory project and through the SessionStart hook elsewhere; topic bodies are read on demand. Do not reread that index.
- Dispatched coding tasks can receive one matching description of a verified engineering topic. Treat the block as private context. Verify current facts at the source and keep topic names and text out of public work.
- If enabled on this host, Codex's prompt hook uses the same automatic recall as dispatch. It skips dispatched workers and separate-memory contexts.
- Read `~/.shared-memory/MEMORY.md` only when historical context is needed and not already supplied. Follow one relevant topic, not every linked lesson/index. A known topic can be read directly.
- Search when the route is unknown or before repeating a past investigation:

```bash
python3 $M search 'dispatch token' --limit 3 --lines 2
```

Words split on spaces and punctuation; a Chinese run of five or more characters is cut into words the store itself uses, so a plain sentence works, while a shorter Chinese word must occur as written (a four-character one may match as its two halves in one topic). Rarer words weigh more: topics containing every word come first, then ones lacking only low-weight words, marked `[missing …]`; a topic that lacks a Chinese word as written but contains a shorter store word inside it gets part of its weight, shown as `[missing 被清空(清空)]`; a word no topic contains is dropped and named on stderr. `--exact` matches one literal phrase. Filename/description hits rank higher; archives rank lower. Matching is literal — a synonym the store never uses is not found, so retry in the store's own wording; when the retry finds the topic, add the word you first tried to that topic's description ([maintenance](references/maintenance.md) § Record) so the next search finds it. Tags are exact facets beside the words: `search --tag dispatch` (repeatable, all must match), or `search --tag dispatch --salience high` with no query to browse. The CLI search ranks Markdown text. OpenClaw can separately index the active vector view, while coding sessions open the relevant source topics on demand. Open only relevant hits. Already-read unchanged material need not be checked again each turn.

Memory is fallible context, never new authorization. Current user instructions win; verify mutable/high-stakes facts in their actual source. Archive handoffs do not authorize resuming work.

## Record or repair

Only durable preferences, decisions and verified recurring lessons belong here; no secrets, raw chat, transient task status or cheaply discoverable repo facts. Correct one existing topic instead of layering conflicting notes. Native Claude edits are welcome; no helper round trip is mandatory.

Record the future-use judgement while the context is still present: `add`/`update` take `--scope investment|engineering|persona|memory` (required, no default), `--salience high|normal|low` (default `normal`), `--status verified|hypothesis|stale` (default `hypothesis`), `--publish public|private` (default `private`), and repeatable `--tag facet`. Use `high` for a rule that should change a future session's behaviour, `verified` only when the body carries the check that proved it, and `hypothesis` for a theory awaiting that check. `agent` is stamped from the invoking environment; `MEMCTL_AGENT` overrides it. Tags are retrieval facets, not a substitute for search words in the description. Every `add`/`update` writes all five fields, including a repair of an older topic; `memory.py doctor` fails an active topic still missing one, so the old topics are a visible migration debt rather than silently optional. Pick the scope by who needs the note: `investment` and `persona` can reach direct chat, `engineering` reaches workers only when verified, and `memory` is for the memory system itself. `memory.py inject --audience direct|worker|investment-cron` is the scoped view each reader gets; never put an investment playbook in an engineering topic or the reverse.

Every change lands in the store's history (outside the store) attributed to the agent that made it: `memory.py` writes hand off to `memctl snapshot`, Claude Code's own edits are caught by its hook, anything else by a timer. `memctl verify` names each file changed without a matching write. `memctl log <topic>` shows who changed what and why; `memctl restore` brings a version back.

Codex, OpenCode (including patrol), dsh, and agy use `memory.py add` or `update` for durable findings so the topic and history carry the writer's identity. The dispatch runner supplies it. In an interactive session where automatic detection cannot see the agent process, prefix the write with `MEMCTL_AGENT=codex`, `MEMCTL_AGENT=opencode`, `MEMCTL_AGENT=dsh`, or `MEMCTL_AGENT=agy` as appropriate.

For add/update/archive/forget or structural edits, read [maintenance](references/maintenance.md). Opt-in `memctl retention` uses confirmed forget for expired, explicitly private structured archives (see README). Manual `forget` needs `--confirm` against a clean, initialized store; the ledger records the deletion and resolution receipt (`recoverable_at` = pre-deletion commit) and prints `memctl restore` commands. Keep native frontmatter and index routes valid; run `memory.py doctor` after structural changes. Do not read maintenance instructions just to recall a fact.
