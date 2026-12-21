---
name: performance
description: Make something measurably faster or lighter, or check a performance claim, with a baseline, a profile and before-and-after numbers. Use when something is slow, janky, uses too much memory or bundle size, or when a speedup or regression is being reported.
metadata:
  stage: prove
---

# Performance

Tie every fix to a measurement. Don't read source instead of measuring.

## Steps

1. **Pick one metric** the user feels, its better direction, and a target that can pass
   or fail. Use realistic data sizes and a release build.
2. **Capture a baseline.** Write one repeatable command that prints the number, the error
   count and the amount of work done. Confirm it shows the complaint.
3. **Profile** to find the limit. A guess from reading code is not a limit.
4. **Try in this order,** cheapest first, and stop when the target is met:
   1. Don't do it. Stop work whose result nothing uses.
   2. Do it, but don't do it again.
   3. Do it less.
   4. Do it later.
   5. Do it when they're not looking.
   6. Do it concurrently.
   7. Do it cheaper.
5. **One change, one measurement.** Keep it only when the number moves past the noise and
   the tests stay green. Otherwise revert it in full.
6. **Vet the final number** with
   [references/benchmark-checklist.md](references/benchmark-checklist.md) before
   reporting it.

Correctness and simplicity outrank the number. For a long hunt, keep a `decision-log`
with one row per attempt. React screens: see `react-best-practices` as well.

## Output

Verdict first: faster, slower, no measurable difference, or inconclusive. Then
baseline, result, run count, range, what limits it now, and the command to repeat it.
