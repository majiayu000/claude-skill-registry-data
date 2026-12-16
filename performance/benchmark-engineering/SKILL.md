---
name: benchmark-engineering
description: Design or evaluate performance benchmarks, diagnose regressions and quantify speed or resource trade-offs.
---

1. Define the workload distribution, metric, meaningful change and correctness constraints. Check equivalent outputs and work completed before timing.
2. Pin revisions, build flags, hardware, concurrency and input hashes. Separate cold start from steady state. Consume results to prevent dead-code elimination and check timer overhead on small operations.
3. Interleave baseline and candidate in randomised pairs across independent runs. Keep raw samples and failures. Summarise paired changes with dispersion or confidence intervals. Avoid tail claims from sparse samples.
4. Profile separately to identify the bottleneck, then retime without instrumentation. Report absolute values, relative change, resource costs and replay command. Flag inconclusive results when uncertainty spans material gains and losses.
