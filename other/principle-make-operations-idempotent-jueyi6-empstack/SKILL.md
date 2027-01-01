---
name: principle-make-operations-idempotent
description: For steps that retry after crashes, make every rerun reach one end state.
disable-model-invocation: true
---

# Make Operations Idempotent

Every state-changing operation must reach the correct state however many times it runs and wherever the previous run stopped.

- Derive each step from the state that exists, not from what the previous run meant to do: read it, compare it to the goal, apply only the difference.
- Anything a run leaves behind (a lock, a temporary file, a half-written record, a claimed job) must be recognizable as stale by the next run, by evidence that holds wherever the previous run could have stopped. Write to a temporary path and rename it into place.
- Check two cases: it runs twice, and the previous run crashed at each possible point. If the outcome depends on what was left behind, add a reconciliation step.
