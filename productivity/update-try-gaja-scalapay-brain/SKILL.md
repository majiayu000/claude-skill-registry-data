---
name: update
description: "Land one item in the single home that owns it, in that home's shape, without writing it twice: resolve the target, read the shape it declares, search it before writing, refine a near match instead of adding a second row, write, and report the state the target carries. Three variants resolved at stop 0: todo routes a task to a client engagement, a project or the operator's list, seed lands a content idea in the month it came from, memory writes a company or operator memory row at the level the fact belongs to. Invoked at the write step of any skill whose outcome lands in one of these homes. Not for: draining a capture surface (capture, which hands its rows here), compacting a page (fold), turning many instances into a rule (distil), a page from a source (ingest), a document drafted in chat (save), proposing a project from the todo list (project-builder), a proposal in 08-inbox/."
when_to_use: "'/todo', 'add a todo', 'note that', 'next step is', 'save this idea', 'add this to the seeds', 'remember that', 'write this to memory', 'log this mistake', 'record the decision', 'aggiungi todo', 'segnati che', 'segna questa idea', 'aggiungi un seed', 'aggiorna la memoria', 'logga questo errore', 'registra la decisione', '/update'. Fires the moment the operator says one, mid-task, and from capture handing over a drained row."
goal: "One item, one home, one row, in the shape that home already uses."
outcome: "resolved at stop 0 by the variant, each declared in its file: todo writes 04-customers/{slug}/management/latest.md section Open, a project's latest.md Next step block, or 12-workspace/04-memory/remaining-todos.md · seed writes 12-workspace/05-inbox/{YYYY-MM}-seeds.md · memory writes 07-memory/MEMORY.md, 12-workspace/04-memory/MEMORY.md, an archive file beside either, or 07-memory/decisions/{YYYY-MM}/YYYY-MM-DD-{slug}.md. Or a STOP record in .claude/skills/update/memory.md"
inputs:
  required: [variant, content]
  recommended: [project, owner, due, source-pointer, source-date, scope, target-section]
audience: internal
tier: shared
validation: verifiable
status: draft
mcps_used: []
feeds_into: [distil, fold, session-end]
version: 2
last_updated: 2026-11-22
model: sonnet
---

# update, one item, one home

An item written in three places is an item nobody trusts. This skill picks one home and makes the second write of the same thing an edit of the first, never a duplicate. Which skills call it is read from the destination, never from a list of callers: a caller keeps its own stops and runs this path for its write step only.

## How it works

### Stop 0, memory, the variant, then the target inside it

Read [[.claude/skills/update/memory.md]] first: its learnings patch the stops below.

| Variant | What it lands | File |
|---|---|---|
| `todo` | a task, in a client engagement, a project or the operator's list | [[.claude/skills/update/variants/todo.md]] |
| `seed` | a content idea, in the month the material came from | [[.claude/skills/update/variants/seed.md]] |
| `memory` | a memory row or a decision, at the level the fact belongs to | [[.claude/skills/update/variants/memory.md]] |

Resolve the variant once and open only that file. Everything that differs lives there: the target ladder, the shape, the gate, what a near match means, the confirmation line and its own STOP records. The stops below are the same for all three.

Then resolve the target inside the variant, by the ladder its file declares. Two homes fit and the operator does not pick one: `STOP: target unresolved`. Never write to both, because two homes is the failure this skill exists to prevent.

### Stop 1, read the shape the target declares

The shape is read from the target's own contract, never assumed: a project's `latest.md` holds one next step, a memory section has its own row format, the seed file has four columns.

An entry that does not fit the shape does not belong in that section. The detail goes to the archive beside it and the compact entry links it. Where the target's shape has no home for the item, stop and say so rather than inventing a file.

### Stop 2, search the target before writing

Read the resolved target and look for a near match: the same observation or the same task, whatever words carry it. On a hit, print `already tracked` with the existing entry and let the operator choose refine or add. A refinement sharpens the entry that exists and never writes a second row beside it.

### Stop 3, the gate the variant declares

Each variant answers one question before the write, and its file owns it: how many rows one caller may add, what a second write of the same fact does, or what a correction owes beyond the row itself. Nothing is written until it is answered.

### Stop 4, write in the shape the home uses

One call, one item. Three tasks in one request are three writes with three confirmations, each with its own routing decision. Every entry is written in English, the language of the files, even when the operator spoke another language; only a quotation of the operator's own words keeps theirs.

### Stop 5, confirm, carrying the state the target holds

One line: variant, target, the entry, and the state the variant says that target carries, a cap count or a freshness check.

    update/memory | {operator} Mistakes log [14/25] | "Check the record before stating a state" + case in archive

## Output

The home the variant resolves, each path declared in its file and in `outcome`.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | variant | target | reason` under `## STOP records` of [[.claude/skills/update/memory.md]]. Four are shared by every variant, and each variant file adds its own:

- `STOP: variant unresolved`: the request fits no variant and the question goes unanswered.
- `STOP: target unresolved`: the item could belong to two homes and the operator does not pick. Nothing is written.
- `STOP: does not fit the shape`: the content cannot be compressed to the target's format and the operator declines to move the detail to an archive.
- `STOP: already tracked`: the entry duplicates one that exists and no refinement was chosen.

## References

- The todo variant, its ladder and the project and customer shapes: [[.claude/skills/update/variants/todo.md]]
- The seed variant, the month of the source and the cap per caller: [[.claude/skills/update/variants/seed.md]]
- The memory variant, the two levels, the caps and the dual write: [[.claude/skills/update/variants/memory.md]]
- Memory, learnings and STOP records: [[.claude/skills/update/memory.md]]
