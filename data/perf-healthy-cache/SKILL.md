---
name: perf-healthy-cache
description: "Assess whether high SQL memory usage is a healthy full buffer pool rather than pressure. Use when cache stays full but CPU, rereads, churn and user latency do not indicate an incident."
---

# Full but healthy cache

1. Read the [common procedure](../../../troubleshoot/performance/readme.md#common-procedure-and-safety)
   and [healthy-cache guide](../../../troubleshoot/performance/readme.md#full-but-healthy-cache).
   Confirm platform, target, reported incident and approved evidence scope.
2. Compare occupancy with turnover, physical rereads, grant queues, CPU, IO and
   application latency over the relevant window. Use product-appropriate metrics.
3. Check OS/platform pressure separately. An idle database does not prove a
   healthy host, and incomplete visibility does not prove absence of pressure.
4. If evidence supports healthy caching, recommend no corrective change. Do not
   clear cache, restart or scale merely to lower memory percentage.
5. If the reported incident occurred at another time, request retained evidence
   or an approved representative observation; never manufacture a workload.
6. State observed facts, excluded hypotheses, gaps and observation boundaries
   using the common report format. Do not invoke agents or persist private captures.
