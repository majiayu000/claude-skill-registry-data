---
name: diagnose-root
description: Investigate why a command, test, build, deployment, or feature fails, reproduce it, trace it to its root cause, and fix the cause only when a fix was asked; a feature change, a merge conflict, or an audit with no failing symptom is not its job.
argument-hint: "<symptom-or-error>"
---

## Context

Dirty status: !`git status --short | head -5`
Recent commits: !`git log --oneline -5 2>/dev/null || echo "(none or not a git repository)"` (a fresh regression usually traces here)

## Instructions

**The one rule: a why question ends at the diagnosis.** Edit nothing until a fix is asked and the failure has been reproduced, and then fix at the origin. Before writing, open [examples/diagnosis.md](examples/diagnosis.md), and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Classify the ask** in `$ARGUMENTS`, or in the conversation when it is empty. A why question or a problem description ends at the report in step 5. Only an explicit fix request continues past it.
2. **Reproduce the failure before explaining it.** Run the failing thing and capture its actual output, in a browser for a rendered UI (`verify-ui` when installed). It counts as reproduced when the symptom appears twice from a reset starting state, without injecting the state that shows it. An expected dialog or loading step on the way is not the symptom.
   - A failure that already happened elsewhere (a CI run, a deployment build, a production error, a run the dispatching agent quoted) counts as observed through its recorded log. Its repeat is a second failed run with the same symptom, or the failing command rerun at the failing SHA in a disposable worktree when that is cheap and touches no shared system. Any remote rerun or redeploy waits for the user's go-ahead.
   - A sandbox's own `Operation not permitted` or `PermissionDenied` is an environment finding, never the symptom. Hand the command back for a rerun on the host.
   - When the failure does not reproduce, say so, check the log history for a commit that already fixed it, and label any explanation a hypothesis.
3. **Trace it to the origin**: follow the wrong value or behavior backward from the symptom to the first place it is wrong, and name that place as file and line. A cause the user or the issue suggests is one hypothesis among several. Read third-party behavior in its source at the pinned version (`read-source` when installed).
4. **State the mechanism in one sentence**: why that origin produces this symptom.
   - A symptom that shows only sometimes also needs the condition that separates failing cases from passing ones, checked on at least two more affected instances.
   - A since-which-version question is answered from dated evidence (a commit, a release, a log) or reported as not locatable.
5. **Report** the symptom as observed, the origin, the mechanism, and the evidence that links them. A why question stops here, with the fix named in a sentence for the user to ask for.
6. **Reject the surface patch before fixing.** Say what the workaround at the symptom would be and why it loses. When the root fix is out of proportion to the problem, report the tradeoff and let the owner choose.
7. **Fix at the origin**, then search the repository for the same root cause and fix or list every other site. When an existing PR or commit already fixes the origin, verify that one (`verify-pr` when installed) instead of writing a second fix.
8. **Prove the fix** by rerunning the exact reproduction from step 2 and showing the output before and after, then run the repository's checks for the touched packages. When a cheap test path exists, land the reproduction as a test that failed before the fix. Add no test rather than a mock-heavy one that proves nothing real.
