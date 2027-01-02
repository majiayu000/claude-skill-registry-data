---
name: audit-performance
description: Find out why an existing app, site or API feels slow to the people using it, on web, mobile, desktop or the server, when screens take long to open, typing or scrolling lags, going back reloads everything, or it gets worse as data grows, and fix the measured causes when asked.
argument-hint: "[path] [--task \"what the user does\"] [--platform web|ios|android|desktop|server] [--fix]"
---

## Context

Repository: !`git rev-parse --show-toplevel 2>/dev/null || echo "(none)"`
Platform manifests: !`out=$(git ls-files 2>/dev/null | grep -E '(^|/)(package\.json|Package\.swift|project\.pbxproj|build\.gradle(\.kts)?|pubspec\.yaml|Cargo\.toml|go\.mod|pyproject\.toml|Gemfile|pom\.xml)$' | head -20); echo "${out:-(none)}"`
Performance checks and traces: !`out=$(git ls-files 2>/dev/null | grep -iE '(^|[/._-])(perf|performance|bench|benchmarks?|lighthouse(rc)?|web-vitals|size-limit|macrobenchmark|opentelemetry|tracing)([/._-]|$)' | head -20); echo "${out:-(none)}"`

## Instructions

**The one rule: follow what a real user waits for from the action to a correct, usable result and prove any saving on the same workload.** A great audit says where the wait goes and how fast the task gets if the top cause is removed. Before reporting, open the closest example, [examples/audit.md](examples/audit.md) for findings or [examples/fix.md](examples/fix.md) for a measured change, and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Set the scope.** Take the repository (default current), task, and platform from `$ARGUMENTS` and the request.
   - An audit, review, or question is read only, its measurements included. Edit only when the user asked for a fix or passed `--fix`.
   - When nothing can be run, work from the supplied traces and code.
   - Estimate the tasks, states, and runs and the time they need, and tell the user. Run `date` at each step, and report a step that takes more than twice its share.
2. **Choose the tasks people actually do.** Rank them by use and wait from analytics, traces, request logs, or support reports, and take the owner's word when no record exists. Cover every requested path. For an open audit, prioritize a few main journeys and name the gaps. Write down for each task:
   - the finish the user recognizes: the right content is visible and answers input, not a spinner, an empty shell, or a first frame. For a service or job, it is the promised response or durable result;
   - the account sizes that do it, and the existing budget;
   - its path through client, network, server, and store, traced to `file:line`.
3. **Record the baseline** with the traps in [references/measurement.md](references/measurement.md). Use the build users get, a representative device and network, and an account as large as a real heavy one.
   - Measure these states separately: cold start, first visit in a running app, revisit with nothing changed, return after an edit, and resume after idle. Write what was cleared before each cold run. A state that could not be measured stays `unmeasured`.
   - Give sample counts, errors, and timeouts, with raw values for small samples. Keep field and lab numbers apart.
   - Reconcile attempts with completions before accepting a reported time to success, and count the failed and missing observations in the decision.
   - Keep the original finish fixed through every comparison, including the data identity and permitted actions.
4. **Attribute the wait** on one representative trace per slow state. Walk back from the finish through whatever it waited for, and separate deliberate delay (debounce, animation, retry) from work. Leave gaps as `unattributed`.
   - Recompute the finish with the candidate shortened and everything else held, because an overlapping request can become the next limit.
   - Never sum parallel spans, subtract percentiles of different distributions, or add up savings computed one at a time.
5. **Count the work behind one user action** using [references/amplification.md](references/amplification.md), with the work needed beside the work done: requests, queries, and rows read, passes over the data, records rewritten and caches cleared per change, and components or cells updated. Multiply by polling, subscribers, retries, windows left open, and concurrent users. Name the line that multiplies the work, not the call that happens to be slow.
   - When the product ships several languages, apply [the locale checks](references/amplification.md#locales).
6. **Judge revisits and freshness together.** For each slow revisit, record what was already held and why it was discarded or refetched.
   - For each result kept or proposed, state its key (tenant, user, role, locale, filters, version), every writer including jobs and other devices, how stale the user may see it, how an edit by the same user appears at once, what a miss still costs, and what shows on failure or offline.
   - Check a cache miss that starts before a write and finishes after the invalidation. Reject the older version, or enforce a maximum age that starts at the source snapshot and includes the time spent computing.
   - A faster revisit that can show another user's data, a revoked permission, or a lost edit is a defect.
7. **Measure growth** at three sizes or more: a typical account, the largest real one, and the projected one, with concurrency where users share the resource.
   - Report the counts as well as the time, the shape (flat, linear in the page, linear in the account, worse), and where the task leaves its budget. Label anything beyond the measured range as extrapolated.
   - For a readiness decision, put the target data volume and the expected simultaneous users in the same proposed test, and name a pass limit and what happens if it is missed.
8. **Rank the causes** by time recovered on the path, then frequency, users affected, risk, and effort.
   - Within the authorized environment, confirm each leading cause with the cheapest isolated reversible trial (a stubbed response, a replayed query, a smaller list). Otherwise call it a hypothesis and name the trial.
   - Give each its evidence, `file:line`, modeled finish, next bottleneck, freshness consequence, and a check that would disprove it.
   - Where no budget exists, propose one per task, state, device class, and data size, marked as a proposal.
   - For a read-only audit, skip steps 9 and 10.
9. **Fix one cause at a time** at the line that multiplies the work, in this order: remove it, do it once, bound it to what is shown, move it off the path the user waits on, reuse it, then make it faster. Extend the cache, query layer, or list component the product already has.
   - Before editing, pin the correct output, ordering, permissions, and error behavior with tests.
   - After each fix, repeat the same runs, alternating old and new. Check memory, bytes, server load, and the other tasks for cost that moved.
   - Undo a change whose gain stays inside the spread of repeated old runs.
10. **Prove freshness and hold the budget.**
    - For every reused result, exercise the user's own edit, an edit from elsewhere, a role change, a sign out, a failure, and a fast double action.
    - Guard the gain with a count that is stable in the repository's test runner (queries per request, rows read, passes per keystroke, cells rendered) at the heavy size. Keep wall time budgets for field data or a controlled device.
    - Plant the original fault and watch the guard fail.
11. **Report in the user's language.** Lead with the task and its wait in plain words. Then give where the time goes, the ranked causes or edits, before and after by state and size, freshness, the next limit, rejected options, and the command that repeats the measurement. Label each number measured, modeled, extrapolated, or unmeasured. Leave changes uncommitted unless asked.

### Rules

- Keep production observations read only and light. Use isolated data for fault injection, edits, cache resets, and parallel load. Load tests, plans that execute writes, cache flushes, profiling agents, index builds, and migrations on a shared system need the owner's explicit approval.
- Bound an external wait before starting it. Check the condition, liveness, and progress every 30 seconds. At twice the expected time, with a two minute minimum, terminate only owned local work with SIGTERM, verify that it exited, and report the missing evidence.
- Never buy speed by dropping results, precision, validation, permission checks, accessibility, or durability. Report a spinner, skeleton, or animation apart from the time to the correct result.
- Keep user content, tokens, query parameters, and account names out of traces, fixtures, and the report.
- A task that fails outright rather than slowly needs a root cause first (`diagnose-root` when installed). Slow pipelines, builds, and test suites are outside this audit.
