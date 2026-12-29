---
name: fresh-context
description: Rechecks a changing fact before resuming work, answering a status question or acting on a saved plan. Use when a handoff or cached result could be stale.
why: A correct answer about an old revision can produce a wrong decision today.
---

# Fresh Context

Write down the claim that matters and what would disprove it. Use a handoff to locate the original source. Keep its timestamp separate from when you checked it.

1. Match the account, object, revision and time window to the request. Read the current record and relevant events since the last checkpoint, using only authorized sources.
2. Compare like with like. A newer summary can describe an older event. Prefer direct evidence of the relevant event, then explain conflicts or gaps.
3. If the source is unavailable, say what you last verified and what remains unknown. Avoid repeating a side effect to find out whether it happened.
4. Immediately before a consequential action, recheck any fact that could invalidate the decision. If it changed, reassess only the affected steps.

Report the current finding, its source and revision, what changed since handoff and the next check.

## Example

A ticket says build 42 shipped. The deployment log shows build 41 serving traffic and 42 still staging. Report 41 as live. Confirm the target environment and release event before attributing a production result to 42.

Optional: try the [stale-check exercise](examples/stale-check.md) before reading its answer.
