---
name: perf-read-io
description: "Investigate slow SQL physical reads, high read latency, data IOPS limits, or PAGEIOLATCH waits on SQL Server and Azure SQL. Distinguish storage IO from in-memory PAGELATCH contention."
---

# Physical read IO

1. Read the [common procedure](../../../troubleshoot/performance/readme.md#common-procedure-and-safety)
   and [IO guide](../../../troubleshoot/performance/readme.md#physical-read-io).
   Confirm target, platform, file scope and approved collection.
2. Take comparable timestamped file IO samples; reject restart/reset deltas.
   Calculate per-file read latency as delta(read stall ms) / delta(read count)
   only when read count increased. Calculate IOPS and bytes/sec over elapsed time.
3. Correlate PAGEIOLATCH, physical reads, query read demand, working set and
   platform limits. PAGELATCH is a different in-memory contention symptom.
4. Do not diagnose storage from one wait name or lifetime average. Weight
   aggregate latency by read counts; zero reads mean no interval latency sample.
5. Recommend read reduction or an owner-approved capacity/storage investigation.
   Validate IO, throughput and latency with comparable cache/workload conditions.
6. Use the common report format. No agents, load generation, cache clearing,
   scaling or production captures in the repository.
