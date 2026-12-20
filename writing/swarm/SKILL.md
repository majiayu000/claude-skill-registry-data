---
name: swarm
description: Use when deciding whether to split work across agents, assigning parallel tasks, resuming a stopped worker or verifying the combined result.
license: MIT
---

# Coordinate a swarm

Use the fewest people or agents that can prove the outcome. This skill can plan a split even when nobody may start. It grants no permission to delegate, spend, publish or merge. Apply `safety-overrides` throughout.

## Choose the shape

- **One owner** for one reproducer, a small edit, or a chain in which each result defines the next interface. Use a fresh reviewer where required.
- **Parallel readers** for independent questions about the same files. Assign one question and one piece of evidence to each. Keep one writer.
- **Parallel writers** only for independently testable slices with stable interfaces, disjoint write sets and enough isolated capacity. Settle a shared contract first. Give shared generated output to one integrator after the inputs settle.

Read the `writing-plans` task list and the applicable `owner-decisions`. Check the live work list, existing checkouts, owners and pending reports. Reuse an existing assignment. If another coordinator controls the same work, reconcile ownership before starting. Keep held tasks out of the wave.

## Check one proposed wave

For each writer list literal repository-relative files or directories, including tests, snapshots and generated files. Use the same resource name wherever two tasks need exclusive use of a fixture, port or heavy runner. Use an empty write list for a reader. For example, two changes can share an agreed export format while using different fixtures.

```json
[
  {"owner":"export","writes":["src/export","tests/export"],"exclusive":["sample-store"]},
  {"owner":"preview","writes":["ui/preview","tests/preview"],"exclusive":["browser"]},
  {"owner":"review","writes":[]}
]
```

When available, pipe the array to `python <this-skill>/scripts/check_wave.py` on standard input. It reads only the declaration. Exit 0 means no declared overlap, 1 lists conflicts and 2 rejects invalid input. Use forward slashes, no globs or trailing slash. Names compare without case and with Unicode normalization. A directory claims all descendants.

Resolve collisions by narrowing ownership or running in sequence. Check actual paths for aliases and links. Search each consumer for changed exports, types and formats even after exit 0. For example, if preview still parses the old column order, settle the format and test a shared example before splitting. Without the helper, compare each pair by hand.

## Give each worker a bounded brief

Confirm delegation is allowed, the workspace and starting revision match, the assigned identity and model are permitted, and capacity and cost limits hold. Verify required separation between coordinator, workers and reviewer. If a required check is unknown, hold that assignment. Never change accounts or spend to clear it.

```text
Task and owner | approved outcome and decision IDs | exclusions and holds
Base revision | isolated workspace | allowed writes | read-only dependencies
Input contract and example | expected result | failure that must be caught
Checks and expected output | unavailable checks | shared resources
Stop conditions | allowed handoff (patch, commit or draft) | report destination
```

Start only the unblocked tasks. Keep active writers in separate workspaces. Workers must preserve others' work and stop at a safe boundary on scope, identity, capacity, contract or base drift. Save the private patch or revision, changed paths, commands, outcomes and first unfinished step. On resume verify the checkpoint, remaining authority and live ownership. A missing report or elapsed deadline proves nothing. A changed final byte needs fresh checks.

## Prove the combination

1. Compare each returned diff with its brief. Record the exact base and result, failures, skips and reasons. Reject unintended files. Keep source work intact.
2. Have one integrator combine the pinned results in dependency order in isolation. Regenerate shared files once from the combined inputs. If either merge order is promised, compare both results. Record the combined revision or tree and how to undo the change.
3. Run the acceptance example across the boundary, affected suites and whole-tree guards on that exact result. Compare failures with the same checks on the base. A clean merge proves only that the text applied.
4. Have an independent reviewer check the combined diff, assumptions and evidence. Use `verification-before-completion` and `code-review`. One-way doors require a human plus `interrogate`. Report what passed, what remains blocked, who owns it and what resumes it. Recheck authority and live checks before any separately permitted handoff. Default to a draft PR and human merge.
