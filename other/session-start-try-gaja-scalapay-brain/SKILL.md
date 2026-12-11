---
name: session-start
description: "Open a work session against the day journal, the same light way at every open: sync the repo, claim a numbered session block by script so parallel chats never take the same number, apply what the operator approved on GitHub, read the operator's rules, the desk memory, the company state and today's rhythm rows, and brief in at most eight lines. Read-only everywhere except the day journal. Not for: closing a session (session-end), the day's context and the command center (daily-brief, on command), answering a knowledge question (query), landing a source in the brain (ingest), capturing a todo mid-session (update, variant todo)."
when_to_use: "'buongiorno claude', 'buongiorno', 'apriamo', 'riprendiamo', 'ripartiamo da X', 'nuovo task', 'good morning claude', '/session-start', or the first message of a fresh chat that starts real work. Fires many times a day by design, one fresh chat per task, several chats at once. Not a trigger: 'chiudo qui' (session-end), 'fammi il brief della giornata' (daily-brief), 'cosa sappiamo di X?' (query)."
goal: "Sync the repo, claim a block nobody else can take, and load only what every message needs."
outcome: "12-workspace/04-memory/sessions/{YYYY-MM}/{YYYY-MM-DD}.md, the day journal, created when missing and carrying one claimed session block for this chat. Or a STOP record in chat and in .claude/skills/session-start/memory.md"
inputs:
  required: [operator-slug]
  recommended: [workstream, desk-memory, day-journal, company-memory, objectives, rhythm]
tier: shared
validation: verifiable
status: active
mcps_used: []
feeds_into: [session-end]
version: 6
last_updated: 2026-11-22
---

# session-start

Every open runs the same stops, the first of the day and the fifth alike, and writes one thing: this chat's block in the day journal. The day's context and the command center belong to [[.claude/skills/daily-brief/SKILL.md]], run on command.

## How it works

### Stop 0, memory, operator and sync

- Read [[.claude/skills/session-start/memory.md]] first: its learnings patch the stops below.
- `cat .operator`. Missing: this machine has not been set up, so `STOP: no operator resolved` and run part B of [[QUICKSTART.md]] with the operator. Never guess the name.
- This chat already claimed a block, the open asked twice: `STOP: already open`, naming the block. No second claim.
- A knowledge question or a single lookup is not an open: `STOP: not a session open`, route to `query`, write nothing.
- `git fetch origin`, then report how many commits `origin/main` is ahead and which files moved. A clean working tree integrates them with `git merge --ff-only origin/main`; a dirty one says so and leaves them. Never `pull` and never stash: parallel chats hold dirty files. A refused fetch: `STOP: sync refused`, with the remote's words, and the open continues on the local state.

### Stop 1, the journal

`TODAY` is `date +%F`, resolved once at open and kept when the session crosses midnight. `JOURNAL` is `12-workspace/04-memory/sessions/{YYYY-MM}/{TODAY}.md`.

Journal missing: write the frontmatter, `# Day {TODAY}` and `sessions: 0` from the template in Output. Journal present: leave it as it is.

### Stop 2, claim

    .claude/skills/session-start/scripts/claim-session.sh <workstream>

`<workstream>` is a short kebab-case name for the session's subject, taken from the first message. A first message that names no subject claims `open-{HHMM}`, unique to the minute, and the scope asked at stop 5 goes in `Scope`. A subject that a block still `open` today already carries, from another chat: `STOP: workstream taken`, naming that block, and the operator says whether this chat claims it with a `-2` suffix or under another name, because two blocks with one workstream are a close nobody can resolve.

The script numbers the block under a lock. Then fill `Scope` and `Opened` in that block and nothing else. A session edits only the block carrying its own workstream. Exit 2: `STOP: claim failed`, with the reason verbatim. Never write a block by hand.

Claiming a ticket, or any file another operator could claim: commit and push the claim at once, as its own bundle through `.claude/hooks/git-bundle.sh bundle`.

### Stop 3, apply what the operator approved

    .claude/hooks/apply-merged-proposals.sh

Report each proposal applied and each `TO APPLY` line. Nothing applied and nothing waiting prints nothing. A `TO APPLY` line is applied by a working session, never by this stop.

### Stop 4, read

Six sources, in one bounded command. Every path and every section name is fixed, so the read is deterministic and [[.claude/mods/register.ts]] attaches it as context at the open: where that block arrived, this stop opens nothing and the brief is written from it.

| # | Source | What |
|---|---|---|
| 1 | `12-workspace/USER.md` | section `How to talk to the operator` |
| 2 | `12-workspace/04-memory/MEMORY.md` | whole |
| 3 | `$JOURNAL` | `## Carryover in` and every `## Session` block |
| 4 | [[07-memory/MEMORY.md]] | sections `Current state`, `Strategic priorities`, `Open strategic questions` |
| 5 | [[10-data/objectives.md]] | sections `North star`, `Company objectives` |
| 6 | `12-workspace/RHYTHM.md` | the rows whose `Day` matches today |

Rows 4 to 6 tell the open where the company is going. Today's calendar, the todos and the department objectives stay with `daily-brief`.

`Day` takes `mon` to `sun`, `daily`, which matches every day, and `fri-last`, which matches a Friday whose date plus seven days falls in the next month. A filter that knows only the weekdays drops the last two without saying so.

### Stop 5, brief

At most eight lines, in the operator's language:

- the claimed session number and how many sessions the day holds
- the other sessions still `open`, with their workstream
- the carryover lines that bear on this session's scope
- the proposals applied and the `TO APPLY` lines
- one Mistakes log row, only when its trigger matches the scope
- the company question or the objective the session's scope moves, when it moves one
- today's rhythm rows, only when the day carries any

Then ask for the scope when the first message did not name it, and wait. What was read at open is a snapshot: re-read a file from disk before a write depends on it. Close by naming the files opened and the one file written.

## Output

Declared home: `12-workspace/04-memory/sessions/{YYYY-MM}/{TODAY}.md`. The claim script creates the month folder.

```markdown
---
status: emergent
scope: personal
description: "Session journal YYYY-MM-DD"
last-reviewed: YYYY-MM-DD
tags: [session-journal, memory]
related: []
---

# Day YYYY-MM-DD

sessions: N

## Carryover in
[appended by every close of the previous day, one group per session, each naming its journal and session. Omitted when empty]

## Session N, HH:MM, {workstream}
**Status:** open | closed
**Scope:** [one line]
**Opened:** [what was read, each a wiki-link with the full path]
**Done:** [session-end]
**Decisions:** [session-end, routed by scope]
**Carries:** [session-end, what the next session needs]
**SOP candidate:** [session-end, omitted when the session produced none]
```

The file is written in English. Append only: never overwrite a block, never rewrite another session's lines. The claim script owns `sessions: N`.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | workstream | reason` under `## STOP records` of [[.claude/skills/session-start/memory.md]]:

- `no operator resolved`: `.operator` is missing. The operator is sent to part B of [[QUICKSTART.md]]. Nothing is written.
- `already open`: this chat holds a claimed block. Nothing is claimed twice.
- `workstream taken`: the subject is carried by a block still open in another chat, named.
- `claim failed`: the script exited 2, its reason verbatim.
- `not a session open`: the request is a knowledge question or a single lookup. Routed to `query`, nothing written.
- `sync refused`: `git fetch` failed, the remote's words quoted. The open continues on the local state.

## References

- Memory, learnings and STOP records: [[.claude/skills/session-start/memory.md]]
- The claim script: [[.claude/skills/session-start/scripts/claim-session.sh]]
- The applier of approved proposals: [[.claude/hooks/apply-merged-proposals.sh]]
- The bundle that pushes a claim: [[.claude/hooks/git-bundle.sh]]
- The reader that attaches stop 4 at the open: [[.claude/mods/register.ts]]
- Machine setup, part B: [[QUICKSTART.md]]
- Company state read at stop 4: [[07-memory/MEMORY.md]]
- Objectives read at stop 4: [[10-data/objectives.md]]
- Desk contract, the journal, the desk memory and `USER.md`: the door of `12-workspace/`
- The day's context and the command center: [[.claude/skills/daily-brief/SKILL.md]]
- Paired closer: [[.claude/skills/session-end/SKILL.md]]
