---
name: principle-separate-before-serializing-shared-state
description: When parallel actors share a write target, separate them first.
disable-model-invocation: true
---

# Separate Before Serializing Shared State

When actors might write the same file, branch, key, or object, find out whether they need one shared object or are publishing independent facts. Default to giving each actor its own file, key, branch, or state directory, and merge only where the state is read. Two workers writing their own field into one `state.json` is still shared mutation.

Serialize only when one shared write target is a real invariant, and do it in structure: a lockfile, a single writer, sequential phases, compare-and-swap. Instructions are not concurrency control. Treat "we need a lock" as a smell to check first.
