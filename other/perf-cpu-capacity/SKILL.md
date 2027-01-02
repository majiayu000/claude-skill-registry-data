---
name: perf-cpu-capacity
description: "Investigate SQL CPU saturation from concurrent demand or insufficient compute despite efficient plans. Use to distinguish tuning opportunities from SQL Server or Azure SQL capacity pressure."
---

# High CPU: compute capacity

1. Read the [common procedure](../../../troubleshoot/performance/readme.md#common-procedure-and-safety)
   and [capacity scenario](../../../troubleshoot/performance/readme.md#high-cpu-compute-capacity).
   Obtain approved read-only evidence; no deployment or workload generation.
2. Align CPU, throughput, latency, concurrency and runnable-work measurements
   with the incident. Distinguish engine CPU from host CPU and tier-relative limits.
3. Rule out avoidable query work, regressions, blocking and background/host demand.
   Efficient individual plans alone do not prove capacity is the root cause.
4. Propose demand reduction or a capacity change with explicit cost/disruption
   approval. Never scale resources as a diagnostic side effect.
5. Compare the same workload's throughput, latency and CPU, accounting for changed
   capacity denominators. Report evidence, alternatives, gaps and verification
   using the common report format; keep captures private.
