---
name: content-audit
description: Compares what a game design document promises with what a UEFN project actually contains, finding announced modes, levels, characters, items or mechanics that are missing or only partially built. Use before a milestone review or when the design and the island have drifted apart.
---

# Design-to-content audit

## Result

A gap table: promised feature, current state in the island, evidence, impact and the smallest next action. It separates missing content from missing documentation and does not count a placeholder as delivered.

## When to use

- A milestone claims a feature complete but nobody can point to it in the level.
- A design document lists modes, maps, enemies or rewards that may never have been built.
- A republish changed the island and the docs were not updated with it.
- A reviewer needs to know whether a task is done or only written down.

**When not to use:** checking one asset's budget (use `asset-optimization`), reviewing the quality of a design document (use `game-design-review`), or verifying a single Verse change (use `tester`).

## Workflow

1. Choose the source of truth for this audit: the design document, the roadmap or the island. State which one wins on conflict.
2. Extract a flat list of promised items: modes, areas, mechanics, characters, items, UI screens, audio and rewards.
3. For each item, find the concrete place in the level, asset folder or Verse file where it lives. No place means not implemented.
4. Mark each item as delivered, partial, placeholder, removed without note or undocumented.
5. Check whether a partial item still blocks the core loop. A missing optional skin is not the same as a missing spawn rule.
6. Check multiplayer promises: a mode that exists only in solo counts as partial.
7. Compare with the task list and note items that were built but never written down.
8. Rank gaps by player impact, not by document order. Return at most ten.
9. For each gap, write the next action and the owner skill: build, wire, test, document or delete from the plan.
10. Re-run the audit after fixes and attach the before and after counts to the verdict.

## Errors (symptom, cause, remedy)

- **Everything is complete:** placeholders were counted as delivered. Define what delivered means before auditing.
- **Audit lists prose, not evidence:** items were not tied to a level, asset or file. Add the exact location.
- **Docs and island disagree with no owner:** no source of truth was chosen. Ask the owner before changing either side.
- **Missing optional content outranks a broken loop:** ranking followed document order. Rank by player impact.
- **Built work is invisible:** updates were never documented. Record it instead of rebuilding it.

## See also

`game-design-review`, `review-all-gdds`, `asset-audit`, `tester`, `playtester`
