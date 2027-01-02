---
name: perf-deadlocks
description: "Diagnose SQL deadlock error 1205 using existing deadlock graphs, transaction access order, and resource dependencies on SQL Server and Azure SQL."
---

# Deadlocks

1. Follow the [common procedure](../../../troubleshoot/performance/readme.md#common-procedure-and-safety)
   and [deadlock guide](../../../troubleshoot/performance/readme.md#deadlocks).
   Confirm platform, incident window, target and approved private capture.
2. Obtain an existing deadlock graph and correlate application errors. An active
   request snapshot cannot reconstruct an already resolved deadlock.
3. Identify participants, victim, resources, lock modes, access order, isolation
   and transaction boundaries. Opposite table order is only one possible cause.
4. If graphs are unavailable, report the gap. Proposing new Extended Events
   collection requires overhead, scope, retention and cleanup approval.
5. Propose a cause-specific change with approval. Validate correctness and
   deadlock rate under representative concurrency over an agreed window.
   Retries alone are not a root-cause fix.
6. Use the common report format. Do not run agents, generate deadlocks, terminate
   sessions or save raw graphs in this public repository.
