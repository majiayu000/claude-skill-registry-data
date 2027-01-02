---
name: perf-blocking
description: "Investigate SQL lock blocking, low-CPU slow requests, head blockers, or sleeping sessions with open transactions on SQL Server and Azure SQL. Use for incident diagnosis, not automatic session termination."
---

# Blocking

1. Read the [common procedure](../../../troubleshoot/performance/readme.md#common-procedure-and-safety)
   and [blocking guide](../../../troubleshoot/performance/readme.md#blocking).
   Confirm platform, target, incident time and monitoring visibility.
2. Capture requests and open-transaction sessions with the approved platform path.
   Follow blocker IDs to the head; correlate login time and request start time.
3. Include sleeping open-transaction sessions and possible cross-database owners.
   Negative blocker IDs are engine states, not session IDs to terminate.
4. Request private transaction, application and lock evidence if the chain is
   incomplete. Do not infer that no visible blocker means no blocking.
5. Coordinate transaction completion with its owner. Kill/rollback and isolation
   changes require explicit approval; account for rollback and correctness risks.
6. Verify waits, chain clearance, transaction state and application latency.
   Use the common report format. Do not run agents or contention reproductions.
