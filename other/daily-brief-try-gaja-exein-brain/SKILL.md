---
name: daily-brief
description: "Brief the operator on the day, on command: today's calls from the Calendar with three lines each and the hand-off to research/meeting-prep for the full brief, yesterday's calls nobody processed, the deals with a next step due or stalled, the replies waiting in the Mail, the todos due, and the signals that fired since the last working day, with the three actions that unblock the most on top. Read-only except one section of today's journal. Not for: opening a session (session-start), the full brief before one call (research/meeting-prep), the health of every open deal (pipeline-review), the number for the period (forecast), capturing a todo (update/todo)."
when_to_use: "'cosa ho oggi?', 'brief della giornata', 'dammi il daily brief', 'com'e' la mia giornata?', 'cosa devo fare oggi?', 'quali call ho oggi?', 'chi aspetta una mia risposta?', 'riepilogo del mattino', '/daily-brief'."
goal: "The operator reads one screen and knows what to do first today."
outcome: "chat brief, and a ## Daily brief section appended to 12-workspace/04-memory/sessions/{YYYY-MM}/{YYYY-MM-DD}.md. Or a STOP record in .claude/skills/daily-brief/memory.md"
inputs:
  required: []
  recommended: [calendar-access, crm-access, mail-access, remaining-todos, entity-pages]
tier: personal
validation: outcome-anchored
status: draft
mcps_used: [calendar, crm, mail]
feeds_into: [research, process-call]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# daily-brief, the operator's day on one screen

Every panel reads one source at the moment it runs, every number comes from a command, and a panel with nothing to say does not print. The screen is in the operator's language; the journal section is in English.

## How it works

### Stop 0, memory, the day, the panels

1. Read [[.claude/skills/daily-brief/memory.md]]: its learnings patch the stops below.
2. Resolve the day by script, once:

       python3 .claude/skills/daily-brief/scripts/day.py dates

   It prints today, the weekday token, `fri-last`, yesterday and `window-from`, the previous working day, so a Monday reads back to Friday.
3. The panels and their order are the default below. When the desk file `12-workspace/04-memory/command-center.md` exists, its order and selection win.
4. **The operator's own domain**, read from `12-workspace/USER.md` or the Mail account, separates a call with a third party from an internal block.

### Stop 1, today's calls

From the Calendar, today's events with an attendee outside the operator's domain, at most 8, in time order. Per call, three lines:

1. **Who**: the account, the people with their seat from `org-chart.md` or their person page under `03-entities/`, a new name said as new.
2. **Where it stands**: § State of the entity page (its `As of` date included), the deal stage from the CRM.
3. **What to get out of it**: the `Waiting for:` line of § State, else the next step agreed in the newest call summary of `09-sources/call-summaries/`.

Then one line: `research`, variant `meeting-prep`, for the full brief of the call that matters most, [[.claude/skills/research/SKILL.md]]. An account with no entity page says so and is never filled in.

**Yesterday's calls nobody processed**: yesterday's external events with no summary dated that day in `09-sources/call-summaries/`, at most 5, each handed to [[.claude/skills/process-call/SKILL.md]].

### Stop 2, the deals to move

From the CRM, read-only, the open deals with their owner, stage, value, close date, last activity and the emails of their people, into `deals.csv`; the Calendar events from today on with those people into `events.csv`, both in a temporary folder outside the repository.

    python3 .claude/skills/daily-brief/scripts/day.py deals deals.csv events.csv

It lists the deals due (an event today or tomorrow), stalled (nothing booked, quiet for 14 days) or past their close date. At most 5, the largest first. The next step lives in the calendar per [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]]; when that page names a stage threshold for staleness, it replaces the 14 days. Only the operator's own deals unless asked for the team.

### Stop 3, the replies waiting

From the Mail, the threads since `window-from` whose last message is from someone outside the operator's domain and has no reply. People with an entity page or a CRM record first, newsletters and notifications out. At most 5, the oldest first, each with who, the subject, and how many days it has waited.

### Stop 4, the todos due

    python3 .claude/skills/daily-brief/scripts/day.py todos 12-workspace/04-memory/remaining-todos.md

Every open P0 with its age, a P0 older than 14 days flagged (the door of `12-workspace/`, § The todo list), and every row whose text names a date on or before today. At most 5. Missing file: the panel is silent.

### Stop 5, the signals that fired

    python3 .claude/skills/daily-brief/scripts/day.py signals 03-entities --since <window-from>

The `[signal]` rows dated since the previous working day, on account and person pages. Rank them by the heat [[02-wiki/02-demand-generation/01-context/02-signals/signal-library.md]] gives the signal's row, hot first; a signal the library does not list prints as `unrated`. At most 5, each handed to `research`, variant `signal`.

### Stop 6, focus, then the screen

**Focus**: three lines, what unblocks the most, never what is merely loudest: a call within two hours with no brief, a P0 past its date, the reply that has waited longest from an open deal, a stalled deal closing this month.

Print in this order: Focus, Calls, Deals, Replies, Todos, Signals. A panel whose source did not answer or held nothing does not print; one closing line names the silent panels and why (`Mail [UNAVAILABLE]`, `no signal since 2026-11-20`).

A panel read against a page still empty (a signal library with no rows, a deal record with no stages) prints its generic form, and the screen ends on one line: `Sharper with: <the page>`.

### Stop 7, the journal

Append to today's journal, `12-workspace/04-memory/sessions/{YYYY-MM}/{YYYY-MM-DD}.md`, the section in Output, in English. The journal missing: create it as [[.claude/skills/session-start/SKILL.md]] does at its stop 1. A second brief on the same day appends a second section with its time and leaves the first.

## Output

Declared home: the chat screen, and the section `## Daily brief, HH:MM` appended to today's journal in `12-workspace/04-memory/sessions/`. The journal is the day's record on the desk, so tomorrow's brief and the next session read what today's brief saw.

```markdown
## Daily brief, HH:MM
**Focus:** <the three actions, one line each>
**Calls:** <N today, each: time, account, the next step sought>. Unprocessed: <the calls of yesterday with no summary>
**Deals:** <deal, why, one line each>
**Replies:** <who, days waiting>
**Todos:** <title, due or age>
**Signals:** <subject, signal, source>
**Silent:** <panels with no source or nothing to say, and why>
```

**STOP record**, a dated row `YYYY-MM-DD | reason` under `## STOP records` of the memory:

- `no source`: Calendar, CRM and Mail all unreachable and no todo file. The brief says what to connect, [[.claude/tools/connections.md]], and writes no journal section.

## References

- Memory, learnings and STOP records: [[.claude/skills/daily-brief/memory.md]]
- The script of every count: [[.claude/skills/daily-brief/scripts/day.py]]
- The panel specification: [[.claude/skills/daily-brief/schemas/command-center.md]]
- The day journal and its template: [[.claude/skills/session-start/SKILL.md]]
- The todo list, its priorities and the 14-day flag: the door of `12-workspace/`
- Where the next step of a deal lives: [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]]
- The heat of each signal: [[02-wiki/02-demand-generation/01-context/02-signals/signal-library.md]]
- Entity pages, § State and the timeline: [[03-entities/CLAUDE.md]]
- The full brief of one call: [[.claude/skills/research/SKILL.md]]
- A call to process: [[.claude/skills/process-call/SKILL.md]]
- The Calendar, CRM and Mail roles: [[.claude/tools/connections.md]]
