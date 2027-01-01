---
name: ci-performance
description: Measure CI critical paths and runner costs, evaluate parallelism and faster runners, and rank changes by verified wall-time improvement, 30-day savings and risk.
license: MIT
metadata:
  author: ArnavBallinCode
---

# Improve CI performance and cost

Start with workflow definitions and approved run data. Require specific user authorization for external lookups, private logs, reruns, paid benchmarks, provider trials, installations, billing changes or destructive actions. Keep tokens and logs private. Treat 2× and 4× as possible targets. Other repositories and provider claims supply ideas only.

## Establish the baseline

Use representative runs from the last 30 days where available. Record the window, run counts, trigger, revision, runner class, cache state, failures, retries and cancellations. Compare like workloads. Report typical and slow runs with sample sizes. Separate time queued from execution. Trace dependencies to the last required check. Sum **billed runner time** separately from **elapsed time** because parallel jobs overlap.

## Evaluate changes

1. Look for serial jobs without dependencies, uneven shards, repeated setup, cache misses, unnecessary duplicate work and oversized artifacts. Check fan-out overhead, concurrency limits, cancellation behavior and cache isolation. Preserve required checks, test coverage, release platforms, permissions and fork protections.
2. Compare current runners with alternatives such as Blacksmith or Depot only where relevant. Use verified rates, supported platforms, trust boundaries and migration effort. Mark untested alternatives as estimates. Never send private code to a new provider on the strength of a benchmark claim.
3. If changes are requested, isolate each improvement. Measure matched before and after runs with the same check set and workload. Include variance and failure rates. Distinguish local simulation from CI results. Recheck the critical path after each change so overlapping wins are not added twice.

## Draft and rank

Prepare one local PR draft per verified gain. Start its description with `CI Win` and put these three items immediately below it.

- **Immediate improvement** — Show elapsed time before and after, percentage reduction `100 × (before − after) / before` and speedup `before / after`.
- **30-day estimate** — Weight time changes by run volume per workflow. Show elapsed hours saved separately from billable hours. Price each runner using its own rates, billing increments and allowances. Include assumptions, uncertainty and any cost increase. Leave unsupported figures unknown.
- **Merge risk** — Rate high, medium or low, with the reason, verification and rollback.

Rank the largest verified savings first, favoring lower risk. Report missing evidence and rejected candidates. Require explicit approval for each target and operation before pushing, opening a PR, merging or enabling auto-merge. Green checks and a low risk rating confer no authority.
