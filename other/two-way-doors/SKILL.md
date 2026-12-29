---
name: two-way-doors
description: Separates reversible steps from actions with lasting effects before a change, migration or retry. Use when the rollback or authority to proceed is unclear.
why: Restoring local state can leave an external effect in place.
---

# Two Way Doors

Break the request into effects. For each, identify the target, authority, current state, recovery method and evidence that recovery worked.

* A reversible step has a known starting point and a practical way to restore it. Check that restoration would preserve other people's changes. If execution is already authorized, capture the checkpoint and verify the result after the step.
* For a lasting effect, name what would persist after rollback. Keep preparation separate. Before acting, check the permission for that specific effect and the final version.
* For an unknown outcome, read the destination or receipt before retrying. If the record is unavailable or cannot identify this attempt, keep the outcome unknown. Do not retry while it could duplicate an effect. Continue unrelated work.

Return a short sequence showing what can proceed, what needs a decision and the observation that would settle each unknown. An easy rollback never substitutes for permission.

## Example

Rebuilding an unpublished search index is reversible if the previous index can be selected again. An alert sent when the index changes still reaches subscribers. Prepare and compare the new index privately. Check the alert settings before any authorized switch.
