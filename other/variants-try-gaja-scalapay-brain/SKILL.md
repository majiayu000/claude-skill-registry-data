---
status: emergent
scope: company
description: "Skill variant: a skill's own memory becomes a proposal"
last-reviewed: 2026-11-22
tags: [skills, learning]
related: []
---

# skill, what a skill learned about itself becomes a proposal about its variants

Skill-private schema for `distil`. Opened at stop 0 when the variant is `skill`, and it is the only variant file the run reads.

Every skill writes a `memory.md`: what it learned, what it refused, what it stopped on. Nothing reads those files back and asks whether the skill itself should change. **This variant is that read**, and its subject is the VARIANT SET: whether a variant should be added, split, merged or retired.

**It never writes the skill.** [[.claude/rules/skill-format.md]] section 4 is explicit: a recurring lesson is PROPOSED through `08-inbox/skills/` and never self-applied. A skill that edits itself from its own notes has no reviewer, and the notes were written by the thing being reviewed.

## The queue

`.claude/skills/{name}/memory.md`, one skill per run, three sections and each answers a different question:

| Section | What it says about the variants |
|---|---|
| `## Learnings` | what the skill discovered it has to do. A learning that applies to ONE situation and not the others is a variant asking to exist |
| `## STOP records` | where it refused. The same STOP firing from one situation over and over is a variant with the wrong gate, or a variant missing |
| `## Rejected patches` | what was already considered and refused, **read before anything is proposed**. Re-proposing a rejected patch is how a gate becomes a queue |

A skill whose `memory.md` carries only its birth line is `STOP: no field record`. It has not run enough to have taught anything.

## The destination, opened whole at stop 0

The skill's own `SKILL.md` and every file in its `variants/` and `schemas/`. **A change already made is not proposed again**, and that is the most frequent finding: a memory row describes a fix that shipped in the same bundle that wrote it.

Then `08-inbox/skills/`, including what is already waiting there, because a proposal filed last month and not yet merged is not a gap.

## The grouping axis, stop 2

Group the rows by WHICH PART OF THE SKILL they are about, never by date and never by topic:

    a stop  ·  a variant  ·  a schema  ·  a gate  ·  the routing between variants

Two rows about the same stop are one candidate whatever they describe. Two rows about two stops are two.

## The gate, stop 3

**Separate RUNS that reproduced it.** One run is an anecdote, two is a pattern, three is a skill that is shaped wrong. A learning written at birth counts as ZERO runs: it is a design note, not field evidence.

**Then the second half of the gate, and it is what makes this variant worth invoking: does it touch the VARIANT SET?**

| Finding | The proposal it earns |
|---|---|
| a stop behaves differently depending on the situation, every run | **split** into variants, or a new variant beside the ones that exist |
| two variants never diverge in any run | **merge** them into one variant taking the difference as input |
| a variant has not been resolved once in the window | **retire** it, and the proposal names the window it was silent for |
| a situation keeps arriving that no variant covers | **add** one, with the queue, the gate and the destination it would declare |
| the row is about a stop and not about a variant | it is still a proposal, and it says so. The variant set is this schema's subject, never its only output |

**A proposal that would change the variant set states the merge test at three levels**, the variation axis of [[.claude/rules/knowledge-format.md]] section 1: different method keeps them apart, same method with different inputs makes sibling variants, same method and same logic makes one variant taking a parameter. A proposal that cannot say which level it is on has not done the work.

## The three verdicts, stop 5

| Verdict | What happens |
|---|---|
| `propose` | a typed `[PROPOSED]` row goes to `08-inbox/skills/`, and the memory rows behind it are stamped |
| `hold` | the rows stay, stamped `held: YYYY-MM-DD`, out of the ranking until the run count moves |
| `reject` | the candidate is written into the skill's own `## Rejected patches` with its reason, so it never returns |

`reject` is the verdict that makes this variant safe to run often: a bad idea judged once is a bad idea that stops costing attention.

## The write and the clearing, stop 6

**Into `08-inbox/skills/{YYYY-MM-DD}-{skill}-{subject}.md`**, one typed row per candidate, naming the skill, the part of it, what the rows said, how many runs reproduced it, and the change proposed. Where the change touches the variant set, the proposal carries the level of the merge test it sits on.

**Clearing is a STAMP and never a removal.** The memory file is the evidence the proposal rests on, and `memory.md` is append-only per [[.claude/rules/skill-format.md]] section 4. A stamped row stays readable and stops being ranked.

## The bundle, stop 7

The proposal and one line in [[log.md]]. **No [[changelog.md]] line**: the FORM moves when the proposal is APPLIED, and applying it is somebody else's act on another day.

## STOP records of this variant

- `STOP: no field record` when the skill's memory carries only design notes from its birth. It has not run enough to have taught anything.
- `STOP: already shipped` when every candidate describes a change the current `SKILL.md` already carries. Reported with the lines that prove it, because that is a healthy outcome and not an empty one.
- `STOP: already rejected` when the candidate matches a row in `## Rejected patches`. Named, with the date and the reason it was refused.
- `STOP: already proposed` when a matching proposal is waiting in `08-inbox/skills/`.

## References

- The contract that forbids self-application and owns `memory.md`: [[.claude/rules/skill-format.md]]
- Where a proposal waits for the human gate: [[08-inbox/CLAUDE.md]]
- The variation axis the merge test reads: [[.claude/rules/knowledge-format.md]]
- The shared stops this variant plugs into: [[.claude/skills/distil/SKILL.md]]
