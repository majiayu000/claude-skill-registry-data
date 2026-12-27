---
name: debug-systematique
description: Diagnose a bug methodically - reproduce, observe, form hypotheses, isolate the root cause by elimination, fix with a non-regression test. Use when facing an error, unexpected behaviour or a failing test.
---

# Systematic debugging

## Goal
Find the proven **root cause**, not a workaround that makes the symptom disappear.

## Procedure
1. **Reproduce**: the exact command, journey or data that cause the problem. Without reliable reproduction, start by getting it (logs, environment, version).
2. **Observe**: full error message, stack trace, logs around the timestamp, network requests, data state. Read the whole error before concluding.
3. **Narrow down**: since when? Which commit? Which environment? Which inputs? `git log`, `git bisect` if a version used to work.
4. **Hypotheses**: list 2 to 5 possible causes, ranked by probability and cost of checking.
5. **Eliminate**: one hypothesis at a time, with an experiment that can refute it (targeted log, minimal test, breakpoint, forced value). Note the result.
6. **Prove the cause**: you must be able to explain the mechanism and make it appear or disappear at will.
7. **Non-regression test** that fails before the fix.
8. **Fix the cause**, then run the test, the module's suite and the static checks again.
9. **Clean up** the temporary debug logs.

## Common traps
- Caches (build, browser, CDN, ORM) and stale artefacts.
- Environment differences: variables, Node/Python versions, time zone, locale.
- Asynchrony: un-awaited promise, race conditions, event order.
- Data: null values, encoding, duplicates, migrations not applied.
- Fixes that mask: empty `try/catch`, silent default value, `any`, disabled test.

## Report
Symptom, reproduction, root cause explained simply, proof, fix, test added, other places potentially affected by the same cause.
