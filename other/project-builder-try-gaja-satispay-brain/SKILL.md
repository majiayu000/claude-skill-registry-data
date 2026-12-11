---
name: project-builder
description: "Triage the whole todo list into five verdicts and propose at most one project from it: what is STALE and can be ticked, what can be RESOLVED NOW, what belongs to a project that already exists, what earns a NEW PROJECT, and what is BLOCKED on somebody. Writes the personal project folder from the project template only after the operator's explicit yes. Not for: capturing a todo (update, variant todo), executing the plan once it exists (a work session), a company or department project in 05-projects/ (opened by a person), closing a finished project (it moves to the archive folder of 05-projects/CLAUDE.md)."
when_to_use: "'triage the todos', 'look at the todo list', 'what do we do with these todos', 'turn this todo into a project', 'build me a project', 'fai il triage dei todo', 'guarda la lista dei todo', 'trasforma questo todo in un progetto', 'costruiscimi un progetto', '/project-builder'. Fires on the weekly triage day of the desk rhythm, and on demand on one named todo."
goal: "A todo list that got shorter, and at most one new project that somebody approved."
outcome: "12-workspace/02-projects/{slug}/ copied from 05-projects/_TEMPLATE/ after the operator's explicit yes, plus the verdict report in chat. Or a STOP record in .claude/skills/project-builder/memory.md"
inputs:
  required: [todo-list]
  recommended: [desk-projects, recent-log, open-tickets]
tier: personal
validation: outcome-anchored
status: draft
mcps_used: []
feeds_into: [slack]
version: 2
last_updated: 2026-11-22
model: sonnet
---

# project-builder

The reader the todo list never had. It runs over the whole list every time, because the verdict that pays for the run, the stale row, is the one nobody produces by hand. Read-only until the operator answers: nothing is created before the yes.

## How it works

### Stop 0, memory

Read [[.claude/skills/project-builder/memory.md]] first. A row recorded there as `not approved` is not proposed again unless new evidence arrived since the decline, and the report says which evidence.

### Stop 1, read the whole list, never a slice

The desk todo list, `12-workspace/04-memory/remaining-todos.md`, every open row. A triage over the top three never finds a stale one, because a stale row sinks. No file or no open row: `STOP: list empty`.

Also open, because three of the five verdicts depend on them: the projects under `12-workspace/02-projects/` and `05-projects/`, each one's `map.md` and `latest.md`, and the last seven days of [[log.md]].

### Stop 2, one verdict per row

| Verdict | The test | What it produces |
|---|---|---|
| `STALE` | the row describes a world that no longer exists, checked against the record | a proposal to tick it, quoting the evidence that it is done, with its date |
| `RESOLVE NOW` | deterministic, one action, no decision to take | an offer to do it in this session |
| `ADD TO PROJECT` | a project already owns this area | the task handed to [[.claude/skills/update/SKILL.md]], variant `todo`, which lands it in that project's `latest.md` |
| `NEW PROJECT` | it has a beginning, an end and a forcing event | the proposal at stop 3 |
| `BLOCKED` | it waits on a person or on a decision | the blocker named, and nothing else |

`STALE` is evidence, never a guess. A row that merely looks old is `BLOCKED` or left alone, and a row that looks done without a record proving it is `STOP: stale unverified`, asked as a question. Ticking something that was never done is the one failure this skill can cause that nobody would notice.

### Stop 3, one project, and only when a row earns it

At most one proposal per run, ranked by what unblocks the most other rows, and the report says which rows it unblocks. Three proposals in a morning is a list nobody answers. No row passes: `STOP: nothing earns a project`, and the other four verdicts are still the deliverable.

Four fields, none optional, and they are the head of the template's `map.md`:

- **Why now.** The forcing event. No forcing event, no project: the row stays a todo.
- **What it produces.** The artifact, named, and the path it lands in.
- **Done when.** Checkable. A project with no end is a workstream and belongs elsewhere on the desk.
- **First task.** The one that unblocks the rest, the first row of the map's `## Tickets`.

No task breakdown at this stop: the plan is approved first and decomposed after, or the operator approves an estimate instead of a direction.

### Stop 4, chat first

Present the five verdict groups and the one proposal, then wait. A bare "ok" gets one clarifying question, because approving a triage and approving a project are two different answers. A yes given in the request itself holds only when the operator named the project there with its four fields: then nothing is left to approve. A decline is `STOP: not approved`: the verdicts the operator accepted still land, the project does not.

### Stop 5, write what was approved

Copy `05-projects/_TEMPLATE/` to `12-workspace/02-projects/{slug}/`, as [[05-projects/_TEMPLATE/README.md]] says: `map.md` with the four fields in its head and the first task as ticket 1, `latest.md` with today's date and the first next step, `history.md` opened with a `[decision]` line naming who approved it, and the three empty folders. The template's `README.md` is deleted in the copy.

The todo that produced the project stops describing the work and points at the project instead: a todo and a project holding the same work is two places for it to go stale. The ticks and any `RESOLVE NOW` the operator accepted land in the same bundle.

### Stop 6, report and hand over

The counts per verdict, the project path when one was created, and the row count of the list before and after. Hand the proposal to [[.claude/skills/slack/SKILL.md]] in the shape of [[.claude/skills/slack/variants/update.md]], section "THE PLAN".

## Output

`12-workspace/02-projects/{slug}/`, from the template. The verdict report is chat output and never a file: a triage that writes a report nobody reads is a second list to maintain.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | row or project | reason` under `## STOP records` of [[.claude/skills/project-builder/memory.md]]:

- `STOP: list empty`: no open row.
- `STOP: nothing earns a project`: no row passes the stop 3 test.
- `STOP: not approved`: the operator declined. The row and the date are recorded, so the same row is not proposed again without new evidence.
- `STOP: stale unverified`: a row looks done and the record does not prove it.

## References

- Memory, learnings and STOP records: [[.claude/skills/project-builder/memory.md]]
- The project contract, the three files and their class: [[05-projects/CLAUDE.md]]
- The template every project is copied from: [[05-projects/_TEMPLATE/README.md]]
- The desk contract and the todo list: the door of `12-workspace/`
- The writer of a todo, for `ADD TO PROJECT`: [[.claude/skills/update/SKILL.md]]
- The event timeline, the last seven days: [[log.md]]
- The Slack shape for the proposal: [[.claude/skills/slack/variants/update.md]]
