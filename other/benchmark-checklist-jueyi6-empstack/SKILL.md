---
name: benchmark-checklist
description: Checklist to vet a perf benchmark or speedup before you report it.
disable-model-invocation: true
---

# Benchmark checklist

Use this for any performance number: a PR's before and after, a regression claim, a hillclimb benchmark, or a library or config choice. Answer each question with evidence from a run.

## Before you run anything

1. Write down the claim you expect to ship ("export is 30% faster at p50 on the 60k-row dataset"). The questions test that sentence.
2. Read the measurement script for what it times, counts, and ignores.
3. Check the machine's load and core count. If it is busy with something you cannot stop, interleave the sides so both see the same noise, and say so in the report.

## The questions

1. **Why not double?** Name the limiter: profile in a run you do not report, since profilers slow the work, and map the hot spot to source. Watch the load generator too. If it saturates first, you measured the load generator. Find the limiter before you call a change useless.
2. **Was it tuned?** Run every side the way production runs it: release builds, production flags and env, batching and transaction settings, connection pools, production-like cache warmth, and the same versions and data. A limiter that is a setting (a commit per row, a debug build, a missing index) means that side is untuned. Tune it and measure again, or pick no winner from that run. When the user is choosing what to adopt, narrowing the claim to today's shipped code does not fix this.
3. **Did it break limits?** Do the arithmetic. Compare bytes per second with disk and network bandwidth, operations per second times cost per operation with your cores, and the time saved with the time the changed piece took. Removing a piece that takes 10% of the run can make the run at most about 11% faster. A result past a limit measured something other than the work, such as a cache, a no-op, or a bug.
4. **Did it error?** Count failures and non-success responses, and check that outputs are correct, not just present. Rejections are often fast, and timeouts and retries are slow. If the script does not count errors, add the count.
5. **Does it reproduce?** Run each side at least 5 times, alternating A, B, A, B so warmup, caches, and drift favor neither. Report the median and range. A gap smaller than the run-to-run variation is no measurable difference. When the call is close, use a rank-sum test or the benchmark tool's own statistics.
6. **Does it matter?** Next to any micro result, measure the end-to-end path a user waits on, with realistic data sizes and concurrency, and report the micro result as a share of the whole.
7. **Did it even happen?** Confirm the work ran inside the timed region: the request reached the server, the rows were written, the code used the result. Lazy code (generators nobody iterates, promises nobody awaits, discarded results) and timeouts produce numbers for work that never happened.

## Quick ballpark

When the user asked for a quick ballpark, one run is enough. Still answer **Did it error?** and **Did it even happen?**, and say that it is one run. A choice between options is never a ballpark.

## Report

- Lead with the verdict: faster, slower, no measurable difference, or inconclusive.
- Give the number with its unit, the run count, the range, and the limiter: "p50 41 ms → 33 ms, median of 7 runs per side, range 32 to 35 ms after, bound by JSON parsing on one core."
- The verdict is inconclusive when you claim a difference but cannot name the limiter, when a side ran untuned, or when **Did it error?** or **Did it even happen?** has no answer. Name the gap.
- Keep a PR body to one primary number. Put the runs, range, and limiter evidence in a linked notes file.
