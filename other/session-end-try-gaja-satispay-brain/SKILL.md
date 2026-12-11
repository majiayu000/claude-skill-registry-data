---
name: session-end
description: "Close a session with one weight and no other: fill this session's block in the day journal, route its decisions by scope, tick what closed, carry forward what the next session needs, and commit as a safety net. Every close is light, the last of the day included, and speaks only for its own block. Not for: opening a session (session-start), the day's context (daily-brief, on command), capturing an operator correction or an account decision (written at the moment they happen, never queued for a close), persisting a document drafted in chat (save), compacting a page on its own (fold)."
when_to_use: "'chiudo qui', 'task chiuso', 'abbiamo finito', 'basta per oggi', 'chiudiamo la giornata', 'a domani', 'we are done', '/session-end', or the end of one task inside a fresh chat. Every one of these closes the same way, so an ambiguous trigger needs no question. Not a trigger: 'buongiorno claude' (session-start), 'salva questo' (save)."
goal: "Persist what this session produced, hand the next one what it needs, and leave nothing uncommitted."
outcome: "12-workspace/04-memory/sessions/{YYYY-MM}/{YYYY-MM-DD}.md, the journal of the day the session opened, its block filled and closed, plus the carryover appended to the next day's journal. Or a STOP record in chat and in .claude/skills/session-end/memory.md"
inputs:
  required: [operator-slug, session-evidence]
  recommended: [day-journal, workstream, touched-project, company-memory, desk-memory]
tier: shared
validation: verifiable
status: active
mcps_used: []
feeds_into: [save, fold, update/memory, distil/mistakes]
version: 4
last_updated: 2026-11-22
model: sonnet
---

# session-end

One weight: every close is light. Several chats run at once by design, so a close speaks only for its own block and never for the day. The day's context is [[.claude/skills/daily-brief/SKILL.md]], run on command.

## How it works

### Stop 0, memory, operator and the block

- Read [[.claude/skills/session-end/memory.md]] first: its learnings patch the stops below.
- `cat .operator`. Missing: ask who is working. Unanswered: `STOP: no operator resolved`, nothing written.
- `DESK` is `12-workspace`. `JOURNAL` is `$DESK/04-memory/sessions/{the month}/{the day this session OPENED}.md`. The journal is the day the session started, never the wall clock: a session opened at 23:40 and closed at 00:20 belongs to the day it opened.
- Locate this session's block by its workstream in the heading. Absent because the session opened without `session-start`: create the journal as `session-start` does at its stop 1, then run `.claude/skills/session-start/scripts/claim-session.sh <workstream>`, the only thing that may pick a number. Neither possible: `STOP: block not found`, nothing hand-written.
- Two blocks carry the workstream: `STOP: ambiguous block`, both named. The block already reads `closed`: `STOP: already closed`, a close never overwrites a close.

### Stop 1, compile from evidence only

Read back what happened: files written, decisions taken, todos moved, open loops left. Never speculate, never credit work with no artifact. No artifact and no decision: `STOP: nothing to close`. The block is still closed through the script of stop 4, `Done` reading none with the reason, and no gate is shown, because nothing else is proposed.

Four fields, and the compile asks nothing: `Done`, `Decisions`, `Carries`, and `SOP candidate` when the session produced one. `SOP candidate` is the one lane for a reusable procedure that emerged mid-task, which no reading of the conversations finds later, since a procedure is seen only by the one who walked it: a candidate named here carries `trust: trusted`. A session that produced none omits the field.

### Stop 2, route decisions by scope

The filter is the scope, not "is this a decision". Every decision has exactly one home:

| Scope | Home | When |
|---|---|---|
| account or deal (a discount, a next step, an objection handled) | `03-entities/org/{slug}/history.md`, one `[action]` row with inline ground | written at the moment it was taken. Here you only verify it landed |
| project | that project's `history.md` (`05-projects/{slug}/`, the desk twin or the client twin) | this pass |
| company (a hire, a name, a fundraise, a policy) | named in the block's `Decisions`. A file at `07-memory/decisions/{YYYY-MM}/YYYY-MM-DD-{slug}.md`, through `save`, only when the operator asks for it in chat | never initiated by the close |
| workspace (a skill, the structure, a name) | the journal, plus a typed row in `08-inbox/{skills,structural,policy}/` when it asks for a change | this pass |

Worked case: "1k discount agreed for account X" is account-scoped, it is a row in that account's `history.md` and goes no further. The same call read as "our discount policy changes" is company-scoped: it is named in `Decisions`, and its decision file is written when the operator asks for it. Same sentence, different scope, different home.

### Stop 3, count the caps, then one write gate

**The caps, one line and no proposal.** Open the section `Caps` of [[07-memory/CLAUDE.md]] and count the rows of each surface this session wrote into. That file owns the numbers, this skill never restates them. Report the count against the cap and name the drainer, `distil` variant `mistakes` for the Mistakes log and `fold` for anything else over its cap. Report, never propose a move. A surface under its cap prints nothing.

**The gate.** Present every proposed write as one numbered list: the journal block, the decisions by scope, the memory rows, the todos ticked, the carryover, the log and index lines. One line per item. Then wait.

    approve all · approve 1,3,7 · skip all · show diff N

Default-deny: a bare "ok" gets one clarifying question, it is never read as approve all. `skip all` still writes the journal block, because that is the container and not a proposal: `STOP: gate refused` for the rest.

### Stop 4, write, in this order

1. `$JOURNAL`, through the script and never by hand:

        .claude/skills/session-end/scripts/close-session.sh <workstream> <body-file> [YYYY-MM-DD]

   The third argument is the day the session opened, required whenever that is not today: without it the script reads the wall clock and refuses with `journal absent`. It takes the journal lock, finds the block carrying that workstream, fills it and flips `Status` to `closed`. It refuses when no block carries the workstream, when more than one does, when the block is already closed, or when the body does not start at `**Done:**`. `Scope` and `Opened` belong to the session that opened the block and are never touched. `Done` groups under bold area headings past five items. Exit 2: `STOP: close refused`, the reason verbatim.
2. Every memory row goes through `update`, variant `memory`, never straight into the file: that skill owns the level, the shape, the caps and the dedup, and refuses a near-duplicate.
3. Project decisions, per stop 2.
4. `$DESK/04-memory/remaining-todos.md`: a close only TICKS a row the session provably closed and never adds one. A todo is captured by `update`, variant `todo`, the moment it appears.
5. Any touched project's `latest.md`. A session that leaves it stale has not closed.
6. **The carryover forward, at every close.** Create `$DESK/04-memory/sessions/{the month of the next day}/{the next day}.md` when it does not exist, with frontmatter, `sessions: 0` and a `## Carryover in` section, the month folder too when the next day crosses into one. Append to that section, never overwrite it: several chats close on the same day and each adds its own lines, each naming its journal and session. The next `session-start` reads them at open.
7. **The safety net**, which catches what the bundles missed:

        .claude/hooks/git-bundle.sh net "session {N}, {workstream}: {one line}"

   Every bundle written during the session is committed when it lands, through `bundle` mode; this step exists because a chat open for days that commits only at its close is days of work with no copy. `net` stages everything and prints the file list before committing: read it and report it, since it carries what parallel chats left in the working tree. The script merges `origin` before it pushes; on a refused push it prints what the remote said and opens a pull request from a `session/` branch. Never name a cause it did not print.

### Stop 5, deposit

A [[log.md]] line and an [[index.md]] entry ship in the same bundle as any page written here, and a [[changelog.md]] line joins them when the session moved the FORM of the system. Both timeline lines are written by the script, never by hand:

    .claude/hooks/timeline-append.py log       "YYYY-MM-DD | [tag] ... -> {pointer}"
    .claude/hooks/timeline-append.py changelog "YYYY-MM-DD | [surface] ... | why -> {detail}"

The `{...}` stand for the wiki-link each line carries. The script computes the position, refuses a line over its cap or holding an em-dash, and keeps the era range of [[changelog.md]] current. Close in chat with the file list, the counts and the block number this session filled.

## Output

Declared home: `$DESK/04-memory/sessions/{the month}/{the day this session opened}.md`, the block filled in place, never appended a second time:

```markdown
## Session N, HH:MM, {workstream}
**Status:** closed
**Scope:** [one line]
**Opened:** [sources, each a wiki-link with the full path]
**Done:** [bullets, one line each, artifact-linked. Bold area headings past five]
**Decisions:** [scope, home, one line each, or "none"]
**Carries:** [what the next session needs, at most 5 lines, or "none"]
**SOP candidate:** [one line, omitted when the session produced none]
```

There is no `## Day close` block: a journal whose last block is `closed` is a finished day. The block is written in English whatever language the block above it uses. Every path in it is a wiki-link with the full path, `[[05-projects/{slug}/latest.md]]` for one, never a backtick: `backtick-should-be-link` walks the journal.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | workstream | reason` under `## STOP records` of [[.claude/skills/session-end/memory.md]]:

- `no operator resolved`: `.operator` is missing and the question went unanswered. Nothing written.
- `nothing to close`: no artifact and no decision. The block records the empty session.
- `block not found`: no block carries the workstream and the claim cannot run. Nothing hand-written.
- `ambiguous block`: two blocks carry the workstream, both named.
- `already closed`: the block is closed already.
- `gate refused`: the operator answered `skip all`. The block is written, the rest dropped with the reason.
- `close refused`: `close-session.sh` exited 2, its reason verbatim.

## References

- Memory, learnings and STOP records: [[.claude/skills/session-end/memory.md]]
- The only writer of a block's close: [[.claude/skills/session-end/scripts/close-session.sh]]
- The journal template and the claim script: [[.claude/skills/session-start/SKILL.md]], [[.claude/skills/session-start/scripts/claim-session.sh]]
- Company memory, the caps and the decision files: [[07-memory/CLAUDE.md]]
- The writer of memory rows and todos: [[.claude/skills/update/SKILL.md]]
- The company decision file, when asked: [[.claude/skills/save/SKILL.md]]
- The drainers named at stop 3: [[.claude/skills/distil/SKILL.md]], [[.claude/skills/fold/SKILL.md]]
- The entity timeline and its typed rows: [[03-entities/CLAUDE.md]]
- A project's `latest.md` and `history.md`: [[05-projects/CLAUDE.md]]
- The typed inbox row: [[08-inbox/CLAUDE.md]]
- The safety net: [[.claude/hooks/git-bundle.sh]]
- The timeline writer: [[.claude/hooks/timeline-append.py]]
- The desk contract, the journal and the todo list: the door of `12-workspace/`
- The day's context: [[.claude/skills/daily-brief/SKILL.md]]
