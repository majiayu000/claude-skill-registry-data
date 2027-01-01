---
name: principle-sequence-verifiable-units
description: For multi-step work or stacked PRs, verify each small unit before the next.
disable-model-invocation: true
---

# Sequence work into verifiable units

Order work as small units that each end in a state you can check, and advance only when the current one is green. In a sweep, migration, or run of similar edits, run the per-unit check even when a tool does the edits.

Deliver in the order that proves the work: the failing test before the fix, the subtraction before the reshape, setup every later unit uses (CI, tests, shared types) right after it, the baseline before the treatment. Each commit is small, single-purpose, and lands on its own.
