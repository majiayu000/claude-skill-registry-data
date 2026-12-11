---
name: save
description: "Persist content that ALREADY EXISTS in this chat (a query answer, a decision, a conclusion reached talking) to the one page that owns it, quoted back first, with ground fields, the log line and the index entry in the same bundle. The named handle on output routing. Not for: material arriving from outside the chat, a paste, a file, a URL (ingest), a call transcript (process-call), asking the brain something (query, a read), shrinking a page already written (fold), a todo, a seed or a memory row alone (update)."
when_to_use: "'save this', 'persist this decision', 'write that down', 'this conclusion needs writing down', 'salva questo', 'salvalo', 'metti a terra questa risposta', 'questa conclusione va scritta'. Also called by session-end, by fold, and as the handoff at the end of a query answer worth keeping."
goal: "Move a conclusion out of the chat into the one page that owns it."
outcome: "the routed home page, created or updated in place, plus the log.md line and the index.md entry in the same bundle; on the org layer, a typed proposal in 08-inbox/knowledge/{YYYY-MM-DD}-{slug}.md. Default when no route resolves: today's journal 12-workspace/04-memory/sessions/{YYYY-MM}/YYYY-MM-DD.md. Or a STOP record in .claude/skills/save/memory.md"
inputs:
  required: [content-to-persist]
  recommended: [target-home, entity-slug, source-of-the-claim]
tier: shared
validation: verifiable
status: draft
mcps_used: []
feeds_into: []
version: 2
last_updated: 2026-11-22
model: sonnet
---

# save, persist the chat to its page

The reasoning already happened in this conversation, and something in it is worth more than the conversation. `save` writes, `query` reads: a write never hangs off the tail of a read. It carries the write invariants, ground at claim level plus the log line and the index entry in one bundle.

## How it works

### Stop 0, memory

Read [[.claude/skills/save/memory.md]] first: its learnings patch the stops below.

### Stop 1, bound the content and quote it back

Name the content to persist. Nothing in the chat to persist ("salva questo" with nothing before it): `STOP: nothing to save`. Material that came from outside the chat is `ingest`; a transcript is `process-call`.

Split the content into atoms, one truth each. A conclusion that carries two truths, a decision that is also a fact about an account, is two atoms with two homes, written in one bundle. Quote back the exact lines that will land, each with its home, and wait for the operator's ok: the file records a conversation that already happened. When the operator hands the exact lines and approves them in the same message, those lines are the quote-back and the ok, and they are written as given.

### Stop 2, pre-flight with `query`

Hand the atoms to [[.claude/skills/query/SKILL.md]] in PRE-FLIGHT mode. NO GAP: the page that owns the truth is updated in place, never a second page. PARTIAL: that page is enriched. TRUE GAP: a new page at the home of stop 3. Never a blind grep.

### Stop 3, resolve the home

| The atom is | Home | Who writes |
|---|---|---|
| a company decision the operator asked to record | `07-memory/decisions/{YYYY-MM}/YYYY-MM-DD-{slug}.md` | handed to `update`, variant `memory` |
| a memory row, a todo or a content idea | the home of the variant | handed to `update` |
| a fact about an org or a person | the subject's page under `03-entities/` | handed to `sync`, variant `entity` |
| a truth for `01-foundations/` or `02-wiki/` | a typed proposal, `08-inbox/knowledge/{YYYY-MM-DD}-{slug}.md` | this skill, after the operator's ok |
| a working note for one operator | `12-workspace/06-sources/research/YYYY-MM-DD-{slug}.md` | this skill |

State the route taken and why. Two homes fit one atom and the operator does not pick: `STOP: home ambiguous`. A missing page in a free-write home is created; a missing page on the org layer is a proposal, and the canonical file stays untouched until a person applies it, [[08-inbox/CLAUDE.md]]. The proposal is drafted in chat and written only on the operator's ok, so the gate never turns into a queue nobody chose. No route resolves at all: the default is today's journal, `12-workspace/04-memory/sessions/{YYYY-MM}/YYYY-MM-DD.md`, always writable.

### Stop 4, ground each load-bearing claim

The five inline fields of [[.claude/rules/knowledge-format.md]] section 4, written by this skill and never typed by the operator. `source:` is the reopenable pointer the claim rests on, a page, a call summary or a CRM record the chat quoted. A conclusion reasoned in the chat with no such pointer is written `[HYPOTHESIS]` in the text, `trust: candidate`, with `source:` today's journal, so it never reads as an observation. A content with no load-bearing claim at all: `STOP: no load-bearing claim`, and it stays in the chat.

### Stop 5, write the bundle

The page or the proposal, the [[log.md]] line, the [[index.md]] entry for a new page, one transaction. A note on the desk is free-write and owes neither. A proposal then goes through `.claude/hooks/inbox-pr.sh {the file}`. An index that lags is an index nobody trusts.

### Stop 6, deposit close

Link the touched node from inside the sentence that motivates it, an inline wiki-link at claim level, never a link list at the bottom.

## Output

The routed page, each route stated in the reply. The log line, for a write outside the desk: `YYYY-MM-DD | [area or kind/slug] one sentence, what changed -> [[pointer]]`, at most 320 characters.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | content | reason` under `## STOP records` of [[.claude/skills/save/memory.md]]. The content stays in the chat; a silent no-op is the one forbidden ending.

- `STOP: nothing to save`: no content in the chat to persist.
- `STOP: home ambiguous`: one atom fits two homes and the operator does not pick.
- `STOP: no load-bearing claim`: nothing in the content is worth a page.
- `STOP: not approved`: the operator did not ok the quoted lines; nothing written.

## References

- Memory, learnings and STOP records: [[.claude/skills/save/memory.md]]
- The pre-flight: [[.claude/skills/query/SKILL.md]]
- How a truth is written, ground fields, links, supersede: [[.claude/rules/knowledge-format.md]]
- The human gate and its typed row: [[08-inbox/CLAUDE.md]]
- The writer of decisions, memory rows, todos and seeds: [[.claude/skills/update/SKILL.md]]
- The writer of entity pages: [[.claude/skills/sync/SKILL.md]]
- The desk, free-write by geography, and the journal: the door of `12-workspace/`
- The catalog to read before routing: [[index.md]]
- Event line format: [[log.md]]
