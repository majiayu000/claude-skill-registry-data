---
name: review-all-gdds
description: Cross-checks several UEFN design documents for contradictions, conflicting rules, dominant strategies, dependency gaps and drift from the island's core pillars. Use when individual documents look fine but the project feels inconsistent or a change may have stale another system.
---

# Cross-document design review

## Result

A conflict matrix, not a rewrite: which two documents disagree, which rule wins today, what player behaviour each one encourages and what decision is needed. It ends with a small list of owner decisions, not anonymous edits.

## When to use

- Several design documents were written by different people or at different times.
- A change to one system may have left another system's document stale.
- A review finds that two mechanics promise opposite experiences.
- A milestone asks whether the design is coherent before building more.

**When not to use:** reviewing a single document in depth (use `game-design-review`), checking promised content against the island (use `content-audit`), or auditing code architecture (use Verse skills).

## Workflow

1. List the documents in scope and mark each as source, derived or historical. Historical ones are evidence, not rules.
2. Extract the core pillars: the few experiences the island must deliver. Ask the owner if they are not written.
3. Compare rules pairwise for the same subject: player movement, rewards, failure, teams, progression, UI and audio.
4. For every conflict, name the player behaviour each rule encourages. Conflicts are real when behaviours oppose each other.
5. Check dependencies: a document that assumes a system not defined elsewhere is a gap, not a detail.
6. Look for dominant strategies created by combining two otherwise reasonable rules.
7. Flag drift from the pillars: features that are internally consistent but move the island away from its promise.
8. Rank findings by player impact and by how many documents they affect.
9. Return one decision per conflict with options and a recommended owner, but do not silently choose for the owner.
10. After the decision, name which documents must be updated and re-run the check.

## Errors (symptom, cause, remedy)

- **Review lists typos, not conflicts:** no pairwise comparison was done. Compare rules by subject.
- **Every document is marked source:** no authority order was set. Ask which document wins on each subject.
- **Conflict found but no behaviour:** the review stayed abstract. State what each rule makes the player do.
- **Historical docs treated as active:** stale rules reappear. Mark them historical before comparing.
- **Documents fixed but island unchanged:** decisions were not pushed into Verse and devices. Pair with `content-audit`.

## See also

`game-design-review`, `content-audit`, `balance-check`, `art-bible`, `uefn-agent-discipline`
