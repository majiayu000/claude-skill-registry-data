---
name: debug
description: Find the real cause of a bug, crash, hang, flaky test or wrong output by reproducing it and eliminating hypotheses with evidence, then plan the smallest fix. Use when something is broken, failing, flaky or behaving strangely, or when an earlier fix did not hold.
metadata:
  stage: build
---

# Debug

Be scientific. Every shipped line traces to runtime evidence. Belt-and-suspenders
that "might help" is a hypothesis, not a fix. It does not ship.

## Steps

1. **Reproduce it yourself** where the user saw it, with `drive-app` or the project's
   `verify-*` skill. Ask the user to reproduce only with a specific reason, after
   driving it as far as it goes. If it won't reproduce directly, synthesize the
   trigger, tighten conditions, or add logging until it fires.
2. **Binary-search the cause.** List the candidate hypotheses, then rule them out until
   one survives. Seed them with a trace of the affected code and its recent history
   (`git log -p`, `git bisect`). Each pass, take the split that cuts the most remaining
   problem space, get runtime evidence, eliminate. When program state is unclear, log it
   and read it as the code runs. Don't guess.
3. **Name the cause:** "`X` because `Y`", where `Y` is a mechanism you saw in evidence.
   Confirm it: change the suspected cause and watch the symptom change.
4. **Plan the fix** at the first place the system went wrong. If the bad state is
   legitimate, handle it. If it should never exist, find what produced it. Retries,
   sleeps, swallowed errors and extra guards usually hide the bug.
5. **Write the failing test** with `test-driven-development`, then fix.
6. **Verify on the same surface.** The original reproduction now passes. Unit tests show
   branch behavior, not bug absence.
7. **Look for siblings:** the same fault elsewhere. Report them, or fix them if they are
   in scope.
8. **Clean up.** Remove every log line, flag and change that the evidence did not support.

## By symptom

| Symptom | Start with |
| --- | --- |
| Regression | `git bisect` between a good and a bad commit |
| Flaky test | Run it alone and in a loop, then look for shared state, time and order |
| Hang or busy process | A CPU profile or stack dump of the live process |
| Memory growth | Two heap snapshots, and what keeps the new objects alive |
| Works here, fails there | Compare versions, environment, data and build flags |
| Wrong UI state | The state before and after one action, not the final screen |

## Stop rules

- Two fixes failed the same check: write down the assumption they shared and test it.
- Three failed tries: stop and show the user the evidence so far.
- Inconclusive is not a pass.

## Output

What was broken, the root cause with evidence, the fix, and the failing then passing
reproduction, pasted as it ran.
