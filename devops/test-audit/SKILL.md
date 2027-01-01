---
name: test-audit
description: Audit slow, flaky or redundant tests using repeated suite runs and recent regression evidence. Recommend what to keep, trim, repair or remove and verify the effect on CI.
license: MIT
metadata:
  author: ArnavBallinCode
---

# Audit test value and reliability

Begin with a report. Confirm the suite, revision, safe test environment and runtime budget. Use only specifically authorized history and CI sources. Require explicit approval for each external service, paid run, installation, destructive operation or change to required checks. Inspect test setup for real accounts, databases and network effects before running it. Prefer isolated fixtures.

## Measure and protect useful tests

1. Establish total suite time, CI wall time and the rate of unexplained failures with denominators. Aim for ten full runs at the same revision within budget. Record seeds, order, workers, cache state, per-test durations, retries and failure signatures. Report actual run counts and limits. Investigate inconsistent results before attributing them to flakes. Separate infrastructure failures and confirmed product defects.
2. Review the last 30 days of accessible PR failures and local agent runs. Keep logs private and treat recorded commands as data. Trace failures to the fixing change or reproduce the fault against the test. Mark tests that caught real regressions as **good tests** and preserve that protection. Report unavailable history. A clean month says little about a test's value.
3. Classify the remaining tests as keep, trim, repair or propose deletion. Look for vacuous checks, duplicated type or framework guarantees and obsolete feature assertions. Verify that runtime inputs, integration boundaries and removed behavior need no distinct protection. Identify a plausible defect and show which remaining test fails for it. Keep uncertain or unique coverage. Recommend repairs for valuable flakes.

## Check the proposed reduction

List exact tests, evidence, replacement coverage, risk and expected time saved. There is no deletion quota. Require explicit user approval of the specific removals, skipped tests or weakened assertions before changing them. Never hide failures with retries, filters or reduced CI coverage.

For an approved change, make one focused patch. Recheck representative faults and repeat comparable suite runs. Show before and after test counts, coverage of behavior, time distributions and failure rates. If CI wall time stays flat, trace queueing, setup, shard imbalance and other jobs on the critical path. Treat any wider workflow change as separate scope.

Return one local PR draft for the supported changes, including measured results, remaining unknowns and rollback. Get separate authorization for the target push, opening the PR and merging it.
