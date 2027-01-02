---
name: perf-buffer-churn
description: "Investigate SQL buffer pool churn, repeated physical rereads, working-set pressure, or falling page life expectancy on SQL Server and Azure SQL. Do not diagnose pressure from memory percentage alone."
---

# Buffer pool churn

1. Follow the [common procedure](../../../troubleshoot/performance/readme.md#common-procedure-and-safety)
   and [churn guide](../../../troubleshoot/performance/readme.md#buffer-pool-churn).
   Establish platform, approved target, incident window and memory scope.
2. Correlate working-set demand, physical rereads, page turnover, PLE trends,
   lazy writes, free-list stalls and user latency over comparable samples.
3. Respect counter types: PLE is a gauge; cumulative rate counters need interval
   deltas. Account for restart/reset, NUMA nodes and OS/platform pressure.
4. Distinguish buffer churn from query-grant queues and healthy high occupancy.
   No universal PLE threshold or Azure memory percentage proves pressure.
5. Propose reducing unnecessary demand or an approved memory/capacity assessment.
   Verify rereads, turnover, IO and latency under representative activity.
6. Report evidence and unknowns using the common format. No agents, cache clears,
   restarts, load reproduction or scaling without separate approval.
