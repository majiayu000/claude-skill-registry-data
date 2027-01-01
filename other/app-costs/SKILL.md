---
name: app-costs
description: Audit application spending and user wait time across database access, caching, payloads, logs and background jobs. Verify proposed savings against workload and pricing evidence.
license: MIT
metadata:
  author: ArnavBallinCode
---

# Reduce application costs and latency

Start with local code and approved measurements. Require explicit permission for each external system, account, data range and operation, including read-only access to dashboards or invoices. If rates or usage are missing, ask early for a redacted export or scoped access. Continue with observable units and leave monetary savings unknown. Keep customer data, credentials and billing details private.

## Trace cost to a user action

1. Follow a representative request or job from trigger to completion. Count database round trips, rows and fields read, cache hits, bytes transferred, log volume, retries and idle jobs. Match repeated work to traffic volume and user-visible latency. Distinguish the critical path from work paid for off that path.
2. Record the period, sample, workload, service tier and applicable marginal rates. Compare a unit change per request with the number of eligible requests. Account for minimum charges, free allowances, retries and new costs such as cache storage or invalidations. Separate observed usage, modeled savings and verified invoice changes.
3. Before implementing anything, have an authorized independent reviewer try to disprove each proposal. Check stale reads, tenant isolation, loss of diagnostics, missed jobs, shifted costs and worst-case load. Without an independent reviewer, document counterexamples yourself and flag the missing review. Drop unsupported ideas.

## Verify one change at a time

If implementation is in scope, give each surviving change its own small patch and, when authorized, its own worker. Require separate approval for the exact billing, authentication, migration, data deletion or other destructive change. Compare equivalent before and after requests with cold and warm caches. Check result quality, errors, query counts, latency distribution and cost units. Include a rollback.

For an extended search, revisit database trips with a fresh reviewer when available and authorized. Stop after two consecutive rounds with no viable new change or at the agreed budget, whichever comes first.

Rank verified gains by savings, user impact and risk. Draft one PR per gain with the measurements and assumptions. Get specific authorization for each push, PR, CI watch, public reply and merge. For an approved watch, track checks and review findings to resolution or the agreed handoff. Report outstanding blockers. Low risk alone never authorizes merging.
