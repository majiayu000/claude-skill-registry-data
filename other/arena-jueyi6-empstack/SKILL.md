---
name: arena
description: Run competing candidates on one task, then graft the best parts of each into one result.
disable-model-invocation: true
---

# Arena

## Frame

1. State the deliverable each runner produces.
   - The work is improving one measurable number against a target → the **Hillclimb** playbook instead.
2. Write 3-6 gradeable criteria, each with the bar that counts as passing. Runners see only the task.

## Seat

Seat the runners as a panel per `../empstack/references/panels.md`, more than two for several design directions. Without a git worktree, a runner's output goes to `.empstack/arena/<slug>/candidate-<n>/`. Seat n's brief carries `Switch: arena runners <n>`.

## Spawn

Spawn all runners in one message as `general-purpose`. Each brief has the task, its own output path, and what to return: the deliverable and a short rationale naming the alternatives it rejected.

- A runner returns nothing → go on without it and note the dropout.

## Judge

1. Pick a model at least as strong as yours, since a hook refuses a weaker judge, and from a family other than yours and the runners' when one qualifies. Give it a lens no runner had. It scores each candidate, by path label, on each criterion and recommends a base.
2. Spawn it as soon as every runner has reported, and go straight to Synthesize without waiting. Its brief says not to edit files and carries `Switch: arena cross-judge`.
   - The judge fails → go on without it.

## Synthesize

1. Read every candidate end to end and score it on each criterion.
2. Compare with the judge's scores once it reports. If it is still running, wait for its notification, never poll. On disagreement, read both rationales before deciding.
3. Pick as base the candidate a future maintainer can extend most easily without breaking invariants. When two feel tied, take the cleaner boundary or smaller API.
4. Go through every candidate, the base included, and mark what to keep and what in the base to replace. A shape several runners reached on their own is the strongest keep.
5. Graft the kept pieces into the base by hand (**converge-on-the-target**) so one mental model holds.
   - The pieces will not fit one model → graft the set that does, and list the rest in the Report as options.

## Verify

Verify the result like any other output (**prove-it-works**).

- A problem the arena missed → a candidate caught it: go back to Synthesize and mark again. No candidate did: add it as a criterion and go on to Decide.

## Decide

1. Score the result on the criteria, beside the last round's scores if there was one. Criteria may be added, never swapped out.
2. Every criterion passes → Report.
3. A criterion regressed → revert to the previous result and count the round as no improvement.
4. Some improved and none regressed → another round from Seat: the result is the new base, the failing criteria are the task, one or two runners go, and each brief lists what was tried and failed.
5. Nothing improved, or two extra rounds have run → stop. Report the best result so far, each round's scores and what blocks it, then ask the user.

## Report

One synthesized deliverable and a short note with the base and why, the judge's verdict or that none ran, each graft and its source, what was rejected and why, each round's scores when more than one ran, any convergence or dropouts, and the verification result.
