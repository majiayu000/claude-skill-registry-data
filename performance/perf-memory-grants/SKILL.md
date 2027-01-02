---
name: perf-memory-grants
description: "Investigate RESOURCE_SEMAPHORE waits, queued query memory grants, oversized grants, or sort/hash spills on SQL Server and Azure SQL. Distinguish query workspace memory from buffer pool pressure."
---

# Query memory grants

1. Read the [common procedure](../../../troubleshoot/performance/readme.md#common-procedure-and-safety)
   and [memory grant guide](../../../troubleshoot/performance/readme.md#memory-grants).
   Confirm approved target, platform, permissions and sample interval.
2. Compare requested, required, granted, used and maximum-used KB by session and
   request. Separate waiting grants, running queries, compilation waits and spills.
3. Obtain approved private plan evidence for estimates, row width, sorts, hashes
   and spills. In-flight usage is not final peak usage; spills need independent
   evidence. Do not infer workspace pressure from buffer pool occupancy.
4. Evaluate estimates, access paths, concurrency and platform limits. Check actual
   version/compatibility/configuration eligibility before suggesting feedback.
5. Changes to indexes, compatibility or grant controls need explicit approval.
   Verify waits, spills, throughput, correctness and latency across comparable
   executions, including feedback behavior where eligible.
6. Report using the common format. Do not invoke agents, replay loads, clear
   cache, or persist sensitive plans/text in this repository.
