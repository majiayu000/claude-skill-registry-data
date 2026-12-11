---
name: capture
description: "Drain the two Apple Notes on the operator's phone, remaining-todos and content-seeds, and hand every line to the skill that owns it, losing nothing in the move: read the notes by name through osascript, write the capture log first, hand tasks to update variant todo and ideas to update variant seed, mark each line handed over, and only then empty the marked lines. macOS only. Not for: deciding where a todo lands or writing a seed into the seed file, which is update. Not for a document too big to be a fragment, which goes to 12-workspace/06-sources/raw/ for ingest. Not for turning a todo into a project, which is project-builder."
when_to_use: "'svuota le note', 'prendi i todo dal telefono', 'drena le note', 'scarica le note del telefono', 'cosa ho segnato sul telefono', 'leggi remaining-todos', 'empty the notes', '/capture'. Fires on the day the desk RHYTHM.md gives it, and on demand whenever the notes have grown. First stop of the productivity chain."
goal: "Every line captured away from the laptop reaches the one surface that owns it, and nothing is lost in the move."
outcome: "12-workspace/05-inbox/archive/{YYYY-MM}-captures.md, one row per drained line with its destination, written before anything is handed over or emptied. Or a STOP record in .claude/skills/capture/memory.md"
inputs:
  required: [macos]
  recommended: [note-remaining-todos, note-content-seeds]
tier: personal
validation: verifiable
status: draft
mcps_used: []
feeds_into: [update]
version: 2
last_updated: 2026-11-22
model: sonnet
---

# capture, a surface drained and nothing lost

Two notes on the phone are the capture surface for everything caught away from the laptop. This skill is the only thing that reads them and the only thing that empties them, and it writes nothing else but the capture log: where each line lands is decided by `update`.

## How it works

### Stop 0, memory and the platform gate

- Read [[.claude/skills/capture/memory.md]] first: its learnings patch the stops below.
- Then the gate:

      osascript -e 'tell application "Notes" to return name of every note'

`osascript` exists on macOS and nowhere else. A missing command or a non-zero exit is `STOP: not macOS`, reported once and never worked around: there is no fallback, and inventing one would read a surface that is not the capture surface.

### Stop 1, resolve the two notes by name

`remaining-todos` and `content-seeds`, exactly. A third note is invisible to this skill, which keeps the capture surface from becoming a second inbox.

    osascript -e 'tell application "Notes" to return body of note "remaining-todos"'

The body returns as HTML. Strip the tags, keep the line breaks, and drop the first line when it repeats the note title, which Apple Notes writes into the body as an `<h1>`.

Either note missing: `STOP: note absent`, naming which one and the exact name to create.

### Stop 2, split the lines and read the marker

The marker is the prefix `[drained YYYY-MM-DD] `, written on a line once its handover landed. A line already carrying it is skipped: it went through an earlier run that stopped before stop 5, and its row is already in the capture log. Every line marked or the notes empty: `STOP: nothing captured`, a normal outcome.

### Stop 3, write the capture log first

`12-workspace/05-inbox/archive/{YYYY-MM}-captures.md`, one row per line about to be drained: the date, the note it came from, the line verbatim, and the destination it is about to reach. A line already in this month's log with the same text and the same note is a duplicate: it is not logged twice, it is handed over once.

This stop runs before anything is handed over and before anything is emptied: the note is the only copy until this file exists, and Apple Notes has no undo a script can reach. The log cannot be written: `STOP: log unwritten`, and nothing is handed over or emptied.

### Stop 4, hand over, then mark

- Every line from `remaining-todos` to [[.claude/skills/update/SKILL.md]], variant `todo`, which resolves its home. This skill never does.
- Every line from `content-seeds` to [[.claude/skills/update/SKILL.md]], variant `seed`, which looks it up and expands a near match rather than adding a second row.
- A line that is neither a task nor an idea, or could be both: `STOP: ambiguous line`, handed to neither, named in the report and left on the note, unmarked, for the operator to say which.

Each line whose handover landed gets the marker on the note. A handover that fails leaves the line unmarked, so it is drained again on the next run: `STOP: handover refused`, naming the lines.

### Stop 5, empty the marked lines

Re-read the body now, because a note that gained a line while the run was in flight keeps it. Remove only the marked lines, and keep the title:

    osascript -e 'tell application "Notes" to set body of note "remaining-todos" to "<h1>remaining-todos</h1>"'

That command is the shape of the write when every line was drained; with lines left, the body written back is the title plus those lines. A note emptied to a blank body loses the name this skill resolves it by.

### Stop 6, report

The counts per note, the destinations, the lines left on a note and why, and the capture log path.

## Output

`12-workspace/05-inbox/archive/{YYYY-MM}-captures.md`, append-only, beside the spent seeds: this folder holds what left the inbox and what it became.

    | date | note | line | destination |
    |---|---|---|---|
    | YYYY-MM-DD | remaining-todos | the line verbatim | update/todo |

**STOP record**, in chat and as a dated row `YYYY-MM-DD | note | reason` under `## STOP records` of [[.claude/skills/capture/memory.md]]:

- `not macOS`: `osascript` is unavailable; nothing opens after stop 0.
- `note absent`: a note does not exist; the exact name to create given.
- `nothing captured`: both notes hold only marked lines or none. Normal, and recorded.
- `log unwritten`: the capture log cannot be written; nothing handed over, nothing emptied.
- `handover refused`: `update` returned its own STOP on some lines; they stay on the note, unmarked.
- `ambiguous line`: a line that is neither a task nor an idea, or both; left on the note, unmarked.

## References

- Where a task and an idea go: [[.claude/skills/update/SKILL.md]]
- The chain this skill opens: [[.claude/sops/productivity-chain.md]]
- The desk, its inbox and where seeds land: the door of `12-workspace/`
- The cadence: `12-workspace/RHYTHM.md`
- Memory, learnings and STOP records: [[.claude/skills/capture/memory.md]]
