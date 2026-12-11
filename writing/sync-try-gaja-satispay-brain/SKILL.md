---
name: sync
description: "Write a payload another skill produced into the store of record that owns it, by that store's conventions and nothing else: resolve the record, open the store's contract every run, read the current state, validate every item and refuse what fails its own test, merge only what changed, and report what was written and what was skipped. Two variants resolved at stop 0: crm writes the CRM company, person, deal or activity, entity writes the page, the typed timeline row, the State and the anchors under 03-entities/. The single writer of both stores. One subject per run. Not for: producing any of it, because the segment, the score, the angle and the reading are made upstream. Not for the qualification (icp-qualifier), the account POV (research), the message (outreach), duplicate records (dedup), answering what we know (query), or client delivery in 04-customers/."
when_to_use: "'sincronizza il CRM', 'aggiorna il CRM', 'push this to the CRM', 'logga questa attivita' sul contatto', 'aggiorna l'entity', 'scrivi questo sull'account', 'aggiungi una riga alla history', 'crea la pagina di questa azienda', 'aggiungi questo fatto alla persona', '/sync'. Fires at the write step of any skill that produced a payload bound for either store, and alone when a fact arrives with no skill behind it: a message relayed, a note from an event, a forwarded email. The obligation is read from the DESTINATION and never from a list of callers. Never a stage of any flow: it flushes what is ready when it is ready."
goal: "One payload in, one idempotent write out, with nothing invented and nothing clobbered."
outcome: "resolved at stop 0 by the variant, each declared in its schema: crm writes the CRM record it was given, company, person, deal or activity, in the CRM of connections.md, merged field by field · entity writes 03-entities/org/{slug}/ or 03-entities/people/{cluster}/{slug}.md, the page, a typed timeline row, the State and the Anchors. Or a STOP record in chat and in .claude/skills/sync/memory.md naming what it refused to write"
inputs:
  required: [variant, payload]
  recommended: [record-id, record-type, domain, subject, source, producing-skill]
tier: infrastructure
validation: verifiable
status: draft
mcps_used: [crm]
feeds_into: [query]
version: 2
last_updated: 2026-11-22
model: sonnet
---

# sync, one payload in, one idempotent write out

The caller decides WHAT is true. This skill decides WHERE it goes, in WHAT shape, and what it refuses. **Each variant is the SINGLE WRITER of its store**, which is why no other skill carries a copy of the routing: anything writing into the CRM or into `03-entities/` comes through here.

## How it works

### Stop 0, memory, the variant, then the record

Read [[.claude/skills/sync/memory.md]] first: its learnings patch the stops below.

| Variant | The store it writes | Schema |
|---|---|---|
| `crm` | the CRM, the vendor of the CRM row of [[.claude/tools/connections.md]] | [[.claude/skills/sync/variants/crm.md]] |
| `entity` | `03-entities/`, the page and its typed timeline | [[.claude/skills/sync/variants/entity.md]] |

**The variant is resolved ONCE, here, and only its file is opened.** Everything that differs lives in that file: how the record is resolved, the contract to open, what the gate refuses, the row kinds and their tests, and the STOP records that are its own.

**No payload**, or nothing that says which store it is bound for: `STOP: no payload`, the gap named, nothing written.

**One subject per run.** Three people named in one call is three runs, and they may route to three different homes. The one exception is the entity batch from a CRM snapshot, declared in its schema.

**Then resolve the record, and SEARCH before creating.** A CRM row, a call summary and a comment export all name the same subject, and the schema names the anchors its store matches on. Two records matching one name with no anchor to separate them is `STOP: ambiguous subject`, both paths reported and nothing written.

### Stop 1, the gate that decides whether a record exists at all

A name mentioned is not a record. The schema states what earns one, and **in doubt it does not get one**.

Not passed: `STOP: gate not passed`, one line naming the subject and the reason. The fact stays where it already lives, in its source. **A silent skip is not an outcome**, and three months later nobody can tell a subject that was refused from one nobody ever saw.

### Stop 2, open the store's contract, every run

On the write path and not only on creation. The contract carries the kinds, the tests that decide each one, the shape of a row and what never enters. **It is never restated here**, because a copy of a contract is a contract that drifts.

### Stop 3, read the current state

Never write blind. What the record holds today is what decides which fields actually changed, and a merge against an unread record is how a value gets clobbered by a stale one.

An item the record already holds, same `src:` and same text on a page, the same value in a field: `STOP: duplicate`, reported and not written again. This is what makes a second run of the same payload write nothing.

### Stop 4, validate every item, and refuse the ones that fail their own test

Every item is typed against the contract's test and never against what the caller called it. **A row with no source pointer is refused, not written with the field empty**: `STOP: no source`, because a row nobody can reopen is a row nobody can check.

### Stop 5, merge only what changed, and only as add, replace or remove

**Constrained writes only.** One entry added, replaced or removed, never a free rewrite of a record or a page. A field whose value is unchanged is not rewritten, which is what makes the run idempotent.

### Stop 6, report what was written AND what was skipped

Both halves, always. The paths or the fields touched, and every refusal with the rule that refused it. A run that wrote nothing says so.

## Output

Declared home: resolved at stop 0, each variant's exact target in its schema and in `outcome` above.

**STOP records**, in chat and as a dated row `YYYY-MM-DD | subject | reason` under `## STOP records` of [[.claude/skills/sync/memory.md]]. Six are shared by both variants, and each schema adds its own:

- `STOP: no payload` when the payload is missing or names no store.
- `STOP: ambiguous subject` when two records match one name and no anchor separates them. Report both and write nothing.
- `STOP: gate not passed` when the subject does not earn a record. The fact stays in its source.
- `STOP: duplicate` when the store already holds the item. Nothing is written twice.
- `STOP: no source` when an item arrived with no pointer.
- `STOP: wrong door` when the payload carries material the other variant owns, or material neither does. Name the door it belongs to rather than filing it somewhere it fits badly.

## References

- The crm variant, the anchors, the record pages and the field-level merge: [[.claude/skills/sync/variants/crm.md]]
- The entity variant, the notability gate, the six kinds and the three refusals: [[.claude/skills/sync/variants/entity.md]]
- What this skill has learned, its STOP records and its rejected patches: [[.claude/skills/sync/memory.md]]
- The CRM role and its vendor: [[.claude/tools/connections.md]]
- The entity batch from a CRM snapshot, its script and its tests: [[.claude/skills/sync/scripts/entities_from_crm.py]]
- The entity write contract, opened at every run of that variant: [[02-wiki/04-revenue-operations/01-context/01-data-model/entity-record.md]]
- What the CRM records, opened at every run of that variant: [[02-wiki/04-revenue-operations/01-context/01-data-model/data-model.md]]
- Entity homes, clusters, anchors and the notability gate: [[03-entities/CLAUDE.md]]
- Ground fields and the weight chain: [[.claude/rules/knowledge-format.md]]
