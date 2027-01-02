---
name: perf-cpu-missing-index
description: "Investigate high SQL CPU caused by avoidable scans or a missing index. Use for CPU-heavy scans, excessive logical reads, or evaluating missing-index suggestions on SQL Server and Azure SQL."
---

# High CPU: missing index

1. Read the [common procedure and platform collection](../../../troubleshoot/performance/readme.md#common-procedure-and-safety)
   and [scenario](../../../troubleshoot/performance/readme.md#high-cpu-missing-index).
   Confirm the approved target and incident window. No agent or workload execution.
2. Establish engine CPU and interval query contributions. Use approved Query
   Store history or a private plan/query capture when the metadata snapshot
   cannot identify the query. Missing evidence is not a diagnosis.
3. Correlate scan cost, frequency, reads, predicates, estimates and existing indexes.
   A scan or missing-index hint alone does not justify an index.
4. Propose one evidence-supported index only with approval, including write,
   storage, maintenance, and online/resumable support considerations.
5. Compare correctness, CPU, reads, latency and writes under comparable workload.
   Use the guide's report format; label unknowns. Keep captures and secrets private.
