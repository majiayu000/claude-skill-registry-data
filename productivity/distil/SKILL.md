---
name: distil
description: "Distil an accumulating queue into the rule it has earned: open the destination as it stands, collect what piled up, group what says the same thing, apply the gate the variant declares, write only what the operator confirms, and stamp or clear the source so what stays open is what has not gone up yet. Four variants resolved at stop 0: learning counts the field episodes of 06-learning each month and writes what recurs across organisations onto the kind's wiki page, voice turns a correction that recurs into a rule the next draft is written against, mistakes gives every row of the operator's Mistakes log a destiny and proves the check exists before it goes, skill reads a skill's own memory and proposes whether its variants should change. Not for: capturing the row in the first place (update, call-mining, the write skills), promoting a lesson into 01-foundations/ (the operator's quarterly pass), applying a proposal to a skill, which no skill does to itself, compacting a page (fold), or auditing the repo (brain-lint)."
when_to_use: "'distilla', 'fai il check mensile dei learning', 'conta le obiezioni del mese', 'distilla la voce', 'cosa ricorre nelle mie correzioni', 'drena il mistakes log', 'aggiorna USER.md dai miei errori', 'cosa ha imparato questa skill su se stessa', 'questa skill ha bisogno di una variante nuova?', 'leggi la memory di X', '/distil'. Fires as stop 3 of the weekly learning-chain SOP, and on demand. Never mid-task: every variant rewrites a file another skill or session loads at its first stop."
goal: "What recurred often enough to be a rule becomes one, and the queue is left holding only what has not."
outcome: "resolved at stop 0 by the variant, each declared in its file: learning writes the kind's wiki page named in the kinds table of 06-learning/CLAUDE.md and stamps the rows it counted in their files under 06-learning/{group}/{kind}/ · voice writes 12-workspace/01-workstreams/gtm/01-knowledge/voice.md or 12-workspace/01-workstreams/content/01-knowledge/voice.md · mistakes writes 12-workspace/USER.md and 12-workspace/04-memory/MEMORY.md, plus proposals in 08-inbox/skills/ · skill writes a proposal in 08-inbox/skills/{YYYY-MM-DD}-{skill}-{subject}.md and never the skill itself. Or a STOP record in .claude/skills/distil/memory.md"
inputs:
  required: [variant]
  recommended: [window, kind, channel]
tier: shared
validation: verifiable
status: draft
mcps_used: []
feeds_into: []
version: 2
last_updated: 2026-11-22
model: sonnet
---

# distil, what recurs becomes a rule

One correction is an edit, one anecdote is a story, one row in a log is a bad afternoon. This skill reads the pile back and asks which of them has happened often enough, or been proved solid enough, to stop being an instance and become a rule. Nothing is copied: a row that exists in two places can disagree with itself.

## How it works

### Stop 0, memory, the variant, then the destination

- Read [[.claude/skills/distil/memory.md]] first: its learnings patch the stops below.
- Resolve the variant, once, and open only its file. Every difference between the variants lives there: the queue, the destination, the grouping axis, the gate, the three verdict names, what clearing the source means, and its own STOP records.

| Variant | The queue it reads | File |
|---|---|---|
| `learning` | the month files of `06-learning/`, kind by kind | [[.claude/skills/distil/variants/learning.md]] |
| `voice` | the delta files on the desk, one per channel | [[.claude/skills/distil/variants/voice.md]] |
| `mistakes` | the operator's Mistakes log | [[.claude/skills/distil/variants/mistakes.md]] |
| `skill` | one skill's own `memory.md`, its subject the variant set | [[.claude/skills/distil/variants/skill.md]] |

- The request names no queue and the question goes unanswered: `STOP: variant unresolved`, nothing written.
- Then open the destination the variant names, whole, before reading a single candidate. A rule already written is not written again: a candidate that sharpens an existing line edits that line and raises its count. The destination cannot be read: `STOP: destination unreadable`.

### Stop 1, collect the candidates, skip what is stamped

Every row in the queue that carries no stamp of an earlier verdict. A row stamped `held:` is skipped unless what the stamp waits on has moved since its date, which keeps a declined row from arriving again every week. Every row already stamped: `STOP: queue empty`.

A row whose provenance resolves to nothing is reported as unresolvable and stays: it cannot be weighed, so it cannot be ranked.

### Stop 2, group on what the variant says is the same thing

Two rows saying the same thing in different words are one candidate. It is a judgment pass and no regex reaches it, which is why the variant states the axis rather than the words. Counts of grouped rows are unioned, never summed.

### Stop 3, the gate the variant declares

Each variant answers one question before anything leaves the queue: how many distinct subjects reproduced it, or whether the mechanism that would enforce it exists. The unit of the count is the variant's and never the row: the same subject repeating itself counts once. The count is derived at run time and stored nowhere, so it cannot go stale. Nothing clears the gate on a promise: a check that is planned or obvious enforces nothing. No candidate clears it: `STOP: nothing recurs`, with the counts and the reasons printed.

### Stop 4, compact, then present

A brief scoped to this run, at most one screen, never the raw rows in bulk. Ordered by the variant's rank, what reproduced most first. Per candidate: the rule as it would be written, the count or the proof, the dates, and the evidence underneath. In the same output: what was opened, what was skipped and why, how many rows were unresolvable, how many groups reached the gate.

### Stop 5, the operator's verdict

One verdict per candidate, never per file and never per batch. The three names are the variant's and they mean the same three things: it goes up, it waits stamped with the date, or it is judged once and never returns.

### Stop 6, write, then stamp or clear the source

Write into the destination in the shape that destination already uses, then stamp or clear the source of exactly what landed, as the variant says. Provenance is carried forward and never minted: a destination inside the four folders of [[.claude/rules/knowledge-format.md]] section 4 takes the ground marker its variant names, built only from the pointers the rows already carry; a row that arrived without a `source:` gains none here.

### Stop 7, the bundle

The destination, the source files and one line in [[log.md]] ship together through [[.claude/hooks/git-bundle.sh]], per [[CLAUDE.md]] constitutional 6. The desk is git-ignored, so on a desk-only write what enters git is the log line and any inbox proposal. A [[changelog.md]] line ships only when the form moved, which for this skill means a check was built in the same bundle.

## Output

Resolved at stop 0: each variant's exact paths are in its file and in `outcome` above. `python3 .claude/skills/distil/scripts/log-state.py` reports the row count of the Mistakes log against the cap its header declares.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | variant | reason` under `## STOP records` of [[.claude/skills/distil/memory.md]]. Shared by every variant, each variant file adding its own:

- `variant unresolved`: the request names no queue; nothing written.
- `queue empty`: every row in the resolved queue is already stamped.
- `nothing recurs`: no candidate cleared the gate, or the operator sent none up; the counts printed.
- `destination unreadable`: the file stop 0 must open cannot be read. Writing into a file this run has not seen duplicates what is already there.

## References

- The four variants, one file each: [[.claude/skills/distil/variants/learning.md]], [[.claude/skills/distil/variants/voice.md]], [[.claude/skills/distil/variants/mistakes.md]], [[.claude/skills/distil/variants/skill.md]]
- The company tier, its kinds, their wiki pages, its lifecycle and its decay: [[06-learning/CLAUDE.md]]
- Provenance at claim level and the four folders it binds: [[.claude/rules/knowledge-format.md]]
- The skill that writes a correction the moment it happens: [[.claude/skills/update/SKILL.md]]
- Where a mechanism proposal waits for the human gate: [[08-inbox/CLAUDE.md]]
- The Mistakes log counter: [[.claude/skills/distil/scripts/log-state.py]]
- The cadence that calls this skill: `12-workspace/RHYTHM.md`
- Memory, learnings and STOP records: [[.claude/skills/distil/memory.md]]
