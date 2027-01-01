---
name: runtime-performance
description: Profile application startup, rendering, network, database, memory and background work to find and verify runtime speedups under normal and adverse conditions.
license: MIT
metadata:
  author: ArnavBallinCode
---

# Investigate runtime performance

Treat a 10× speedup as a hypothesis. State what would count, such as time to first usable screen for a large account. Never invent a prior finding or imply that a win must exist. Agree on the workload, investigation budget and stopping point.

Use a local test environment with synthetic data by default. Require specific user authorization for external access, production profiling, uploads, paid resources, destructive actions, delegation or scheduled follow-ups. If parallel investigation is approved, divide paths among independent reviewers with a shared baseline. A single session can cover the same paths in sequence.

## Locate and test a bottleneck

1. Record the revision, build mode, hardware, dataset, network conditions, cache state and exact reproduction. Measure the user-visible operation repeatedly. Report sample size, median and spread. Separate cold and warm runs.
2. Trace the critical path through startup, rendering, requests, queries, memory pressure and background work. Use profiles, spans or counters to quantify each candidate's contribution. Estimate the best possible end-to-end gain from removing that work before proposing a fix. If measurements are missing, return the instrumentation plan and gaps.
3. When implementation is requested, isolate each supported change in its own patch. Give concurrent implementers separate authorized worktrees. Compare equivalent builds with the same inputs and repeated trials. Check correctness, resource consumption and responsiveness with large accounts, slow networks, older devices and dropped connections. Mark simulated or unavailable conditions.
4. Calculate speedup as baseline duration divided by new duration for the same operation. Show the component and whole-operation results separately. Revisit medium- and high-risk changes for a narrower fix, test or rollback. Remeasure after revisions.

For a requested ongoing hunt, agree on a check-in interval (for example, every one to two hours) and an end time. Review evidence and unexplored paths at each check-in. If progress stalls, record rejected hypotheses and try a different path. Stop when the agreed coverage or budget is reached, including when no gain survives.

Keep a running table of findings, evidence, risks, mitigations and status. Rate impact and risk separately as high, medium or low. Put large, low-risk gains first. Prepare one local PR draft per verified win with `10WH (10x Win Hunt)` at the top of the description. Push, open or merge only with explicit authorization for each action and target.
