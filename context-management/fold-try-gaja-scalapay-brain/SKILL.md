---
name: fold
description: "Compact a surface EXTRACTIVELY down to its cap: keep the real lines, shed the rest, never paraphrase and never write a summary sentence that was not already there, proven by a script. Runs on MEMORY.md over its caps, a long desk journal, a page that grew past reading weight. Shows the candidate first and writes on the ok, or in place when an unattended caller says so. Not for: auditing a surface for contradictions, stale claims or drift (brain-lint), writing a page from a source (ingest), persisting chat content that has no page yet (save), improving prose, since fold has no style opinion."
when_to_use: "'compact this', 'shorten this file', 'fold the memory', 'this file is too long', 'shrink this without losing anything real', 'compatta', 'accorcia questo file', 'fai il fold della memoria', 'questo file e' troppo lungo', '/fold'. Called by session-end (fold over memory) when a surface passes its cap."
goal: "Shrink a surface to its cap without introducing one sentence that was not in it."
outcome: "the target surface rewritten in place, every surviving line verbatim; the shed rows appended to the archive the surface's door names (07-memory/archive/{section}-archive.md, 12-workspace/04-memory/archive/), elsewhere left to git. Default target: 07-memory/MEMORY.md. Or a STOP record in .claude/skills/fold/memory.md"
inputs:
  required: [target-surface]
  recommended: [cap, reason-for-folding, in-place]
tier: shared
validation: verifiable
status: draft
mcps_used: []
feeds_into: [save]
version: 2
last_updated: 2026-11-22
model: sonnet
---

# fold, extractive compaction

The content is right, the volume is wrong. `fold` pulls real lines and invents none: a line is never edited into a shorter line, because an edited line is a paraphrase wearing the original's clothes. It shortens the file; `brain-lint` audits it and shortens nothing.

## How it works

### Stop 0, memory and the target

Read [[.claude/skills/fold/memory.md]] first: its learnings patch the stops below. No target named: the default is [[07-memory/MEMORY.md]]. The target does not exist: `STOP: no target`.

### Stop 1, the cap is the trigger

The trigger is the cap, never a ratio: a ratio and a cap can disagree, and the cap is the one the surface already carries. Read it from the surface's door: for memory, the section "Caps" of [[07-memory/CLAUDE.md]]. A surface whose door declares no cap takes the one the caller names, in lines per section or for the file. No cap declared and none named: ask once, then `STOP: no cap`. Every section already at or under its cap: `STOP: under cap`, and the file stays byte-identical.

### Stop 2, read the whole target

Never an excerpt. A line dropped because it fell outside the read window is a line lost with no record.

### Stop 3, sort every line

Three buckets: survives verbatim, sheds, duplicate of a surviving line. No fourth bucket. In each section over its cap, lines shed in this order until it sits at the cap:

1. a duplicate of a surviving line;
2. a row already internalized: superseded, retired, or a rule a check now enforces, which the surface's door says leaves first;
3. the oldest, by its `observed` ground field or the date on the row.

A surviving claim keeps the ground comment above it, so the fold costs no provenance. Order and section structure stay: `fold` changes the length of a surface, never its shape, and a section that empties keeps its heading with the marker `_(empty)_`. When reaching the cap would shed a row the operator marked as kept, or two rows tie on the last slot: `STOP: nothing sheds cleanly`, naming them.

### Stop 4, show the candidate, then write

Report before writing: N lines in, M lines out, each shed line and its reason, the archive it moves to. Then wait for the operator's ok, because the file records a decision the operator saw. The one exception: a caller that passes `in-place` explicitly, the operator in the request or an unattended caller such as `session-end` at a close, gets the write without the wait, and the report lands in the reply or in that caller's record. Declined: `STOP: not approved`, nothing written.

### Stop 5, write and prove it

- Rewrite the surface in place with the surviving lines.
- The shed rows go where the surface's door says: for company memory, the archive file of the section, per [[07-memory/archive/README.md]], each row carrying the date it left, and the live section keeps one cross-link line to it. A surface whose door names no archive keeps no copy: git holds the original, and the report names the file and the last commit it can be read from.
- Run `python3 .claude/skills/fold/scripts/verbatim.py <the surface> --allow <the archive path>`. Every output line must already be in the input: a new line is a failure, never a matter of taste. A failure restores the original and reports the line.
- Hand the bundle to [[.claude/skills/save/SKILL.md]] for the [[log.md]] line when the fold moved rows to an archive.

## Output

The target surface, rewritten in place, and the archive file that received the shed rows. The run report in chat: lines in and out per section, the cap of each, the shed lines with their reason, the verbatim check's last line.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | surface | reason` under `## STOP records` of [[.claude/skills/fold/memory.md]]. The file stays byte-identical:

- `STOP: no target`: the surface named does not exist.
- `STOP: no cap`: no cap declared and none named.
- `STOP: under cap`: every section already sits at or under its cap.
- `STOP: nothing sheds cleanly`: the cap cannot be reached without a kept row or a tie the operator must break.
- `STOP: not approved`: the operator declined the candidate.

## References

- Memory, learnings and STOP records: [[.claude/skills/fold/memory.md]]
- The memory caps and what leaves first: [[07-memory/CLAUDE.md]]
- Where shed memory rows rest, and the cross-link: [[07-memory/archive/README.md]]
- Ground fields kept with their line: [[.claude/rules/knowledge-format.md]]
- The extractive check: [[.claude/skills/fold/scripts/verbatim.py]]
- The writer of the log line: [[.claude/skills/save/SKILL.md]]
