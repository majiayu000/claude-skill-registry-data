---
name: dedup
description: "Find the records that are the same subject twice, prove it on an ANCHOR rather than on a name, and fold the loser into the survivor so nothing is lost and nothing is silently overwritten. Two variants resolved at stop 0: crm folds duplicate CRM companies, people and deals, entity folds duplicate pages under 03-entities/. Reports every candidate pair with the anchor behind it and takes one verdict per pair from the operator: nothing is merged on the skill's own judgment. Not for: writing a payload into either store, which is sync. Not for deciding whether a subject earns a record at all, which is the gate inside sync. Not for empty or wrong field values inside one record (crm-hygiene). Not for auditing the repo against its rules (brain-lint)."
when_to_use: "'ci sono duplicati', 'trova i duplicati', 'questa azienda c'e' due volte', 'unisci questi due record', 'pulisci gli orfani', 'dedup del CRM', 'unisci queste due pagine', '/dedup'. Fires after any bulk import or enrichment that CREATES records, which is the moment duplicates are made, on two records somebody already suspects are one subject, and on the cadence in the desk RHYTHM.md. Never fires by itself: it folds records the operator reads."
goal: "Two records of one subject become one, with the fold recorded and nothing thrown away."
outcome: "resolved at stop 0 by the variant: crm folds the CRM records through sync/crm and writes the fold record to 12-workspace/01-workstreams/gtm/04-hygiene/{YYYY-MM-DD}-dedup.md · entity folds the pages under 03-entities/ through sync/entity and writes the same record. Or a STOP record in chat and in .claude/skills/dedup/memory.md"
inputs:
  required: [variant]
  recommended: [scope, since, anchor-field]
tier: infrastructure
validation: verifiable
status: draft
mcps_used: [crm]
feeds_into: [sync]
version: 2
last_updated: 2026-11-22
model: sonnet
---

# dedup, two records of one subject become one

**A duplicate is two half-histories**, and whichever one the next skill happens to read is the one that decides what we think we know. This skill never merges on its own judgment: it proves, it proposes, and the operator gives one verdict per pair.

## How it works

### Stop 0, memory, the variant, then the scope

Read [[.claude/skills/dedup/memory.md]] first: its learnings patch the stops below, and its STOP records say which pairs were already refused.

| Variant | The store it folds | Schema |
|---|---|---|
| `crm` | the CRM companies, people and deals | [[.claude/skills/dedup/variants/crm.md]] |
| `entity` | pages under `03-entities/` | [[.claude/skills/dedup/variants/entity.md]] |

**The variant is resolved ONCE, here, and only its file is opened.** The schema declares the anchors that variant trusts, what a fold moves, and the STOP records that are its own. A request that names neither store: `STOP: variant unresolved`, ask which.

Then the SCOPE, and it is never "everything". A bulk pass over a whole store produces a list nobody reads. The scope is a window, a source, or a named pair. A request naming a whole store: `STOP: scope too wide`, ask for a window, a source or a pair.

### Stop 1, generate candidates on the ANCHOR, never on the name

**A name is not an identity.** Two companies can share a name, one company writes its name four ways, and a person changes theirs. The anchors the variant trusts are in its schema, and a candidate pair with no shared anchor is not a candidate: it is a guess.

A pair matching ONLY on a name goes to its own bucket, `NAME-ONLY`, reported and never merged: `STOP: no anchor` when the operator asked to merge it. Forcing it is how two real companies become one record nobody can split again.

### Stop 2, prove the pair, and say how sure you are

For each candidate: the anchor that matched, what the two records disagree about, and what each one holds that the other does not. **The disagreement is the useful half of the output**: two records agreeing on everything are cheap to fold, and two disagreeing on a field that decides a verdict are the reason this skill exists.

### Stop 3, choose the survivor, on a rule and not on a feeling

The schema declares the rule its store uses. It never depends on which record was created first, because an import is not evidence of anything. The rule does not separate the two and the operator does not choose: `STOP: survivor unresolved`.

### Stop 4, present, one screen, one verdict per pair

Per pair: the anchor, the survivor with its reason, what would be folded in, and what would be LOST if the fold went the other way. Never present the raw records.

| Verdict | What happens |
|---|---|
| `fold` | the loser's unique fields move to the survivor, the loser is archived or deleted per the variant, and the fold is recorded |
| `keep both` | the pair is stamped `distinct: YYYY-MM-DD` in the fold record so it is not proposed again |
| `defer` | nothing is written, the pair returns on the next run |

Every candidate already stamped distinct in an earlier fold record: `STOP: nothing to fold`.

### Stop 5, fold, and write the record of the fold FIRST

**The fold record is written before anything is merged**, for the same reason `capture` writes its log before emptying a note: after the fold, the only copy of what the loser held is the record of it.

Then the fold itself, handed to `sync` so the store's own contract and its field-level merge apply. This skill never writes to a store directly.

### Stop 6, report

Pairs read, folded, kept distinct, deferred and `NAME-ONLY`. The path of the fold record. **A run that folded nothing says so**, because a clean store is a result.

## Output

Declared home: `12-workspace/01-workstreams/gtm/04-hygiene/{YYYY-MM-DD}-dedup.md`, dated because hygiene runs ACCUMULATE and the previous one is what says which pairs were already judged distinct. One section per pair: the anchor, the survivor and its reason, what moved, what the loser held, the verdict.

**STOP records**, in chat and as a dated row `YYYY-MM-DD | pair or scope | reason` under `## STOP records` of [[.claude/skills/dedup/memory.md]]:

- `STOP: variant unresolved` when the request names neither the CRM nor the entity pages.
- `STOP: no anchor` when the requested pair shares no anchor. Reported as `NAME-ONLY` and never merged.
- `STOP: scope too wide` when the request names a whole store.
- `STOP: nothing to fold` when every candidate was already stamped distinct.
- `STOP: survivor unresolved` when the rule does not separate the two and the operator does not choose.

## References

- The crm variant, its anchors and what a fold moves: [[.claude/skills/dedup/variants/crm.md]]
- The entity variant, its anchors and the readers of a folded path: [[.claude/skills/dedup/variants/entity.md]]
- What this skill has learned, its STOP records and its rejected patches: [[.claude/skills/dedup/memory.md]]
- The skill that performs every write into either store: [[.claude/skills/sync/SKILL.md]]
