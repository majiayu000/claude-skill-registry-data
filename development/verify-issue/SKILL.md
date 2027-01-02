---
name: verify-issue
description: Fetch a GitHub issue and verify its claims against the codebase with concrete evidence.
argument-hint: "<issue-number-or-url>"
---

## Context

Repository: !`gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null || echo "unknown"`
Default branch: !`out=$(git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null | sed 's@refs/remotes/origin/@@'); echo "${out:-main}"`

## Instructions

**The one rule: run the claim the conclusion hangs on.** The bar is a report a maintainer could act on without repeating a check, with every row pinned to `file:line`, to a repro and its output, or to an upstream source ref. Before writing, open whichever of [examples/already-fixed.md](examples/already-fixed.md) and [examples/covering-pr.md](examples/covering-pr.md) is closer to this issue, and check the draft against [examples/rejected.md](examples/rejected.md).

Start without asking. This skill is read-only: a repro file lives in scratch and is removed after the run.

### Process

1. **Fetch the issue.** `$ARGUMENTS` is an issue number or a full GitHub issue URL. Run `gh issue view <num> --json title,body,labels,state,author,comments`. View the image attachments, because a screenshot often is the claim, and say so in the report when the evidence sits in an attachment you cannot read.

2. **Find the load-bearing claim**, the one the conclusion hinges on, and restate it so that it can fail: the condition, the observable, and what would disprove it. The issue's own reasoning ("because X, option Y is safe") and its proposed fix are claims to test too.

3. **Search for prior art** with `gh pr list --search "<keywords>" --state all` and `gh issue list --search "<keywords>" --state all`. Read why a closed one was closed: a wontfix, by-design, or not-planned duplicate means that the maintainer already ruled on this request, and an old issue with the same symptom that was closed as fixed points to a regression.

4. **Verify each claim** with the check that can settle it, and the load-bearing one deepest.
   - **Something is missing or unhandled**: search the whole repository, not only the named file, for code that compensates elsewhere.
   - **Runtime behavior**: run it. A runtime claim that was only read is a suspicion.
     - Import the real code under test into a minimal repro on the repository's own test runner.
     - Count the symptom as reproduced only when it appears twice from a reset starting state. Never inject or force it.
     - Test the premise of the issue's proposed fix with the same repro.
     - When the symptom does not appear on current code, look for the fixing commit. "Already fixed in `<sha>`" is proven by showing the symptom on that commit's parent with the same repro, not by the commit message.
   - **A library, runtime API, or web standard**: read its source (`read-source` when installed) or the specification, across the version range the claim concerns.
   - **The load-bearing claim and the issue's conclusion**: list what would have to be true for the conclusion to be wrong, and check each. When that spans many files or sources, give it to an independent agent prompted to break the conclusion, so that the check is not anchored on your first read.

5. **Test any PR that claims the fix.** A PR covers the issue only after the issue's own repro or entry point has run on that PR's head and stopped failing; a `Fixes #X` line and green CI are not that evidence. Run it in a throwaway worktree, never the primary checkout, and report whether the PR removes the cause or masks the symptom.
   - When the head passes, recommend `/verify-pr` on it instead of proposing a new fix. If it was closed, say why.
   - When the head still shows the symptom, keep the PR under Prior art without a `/verify-pr` referral, contrast the path it tests with the path that fails, and propose the fix at the source of both.

6. **Report** in this structure, in the language of the user's request:

   - **Issue summary**: one line on what the issue requests.
   - **Verification table**: one row per claim, naming the method when it went beyond reading.

     | # | Claim | Result | Evidence |
     |---|-------|--------|----------|
     | 1 | description | Confirmed / Refuted / Partial / Inconclusive / Already fixed in `<sha>` | `file:line`, or "confirmed by repro", or "checked against <lib> source v0.79 to v0.86". Brief explanation. |

     Inconclusive means that the check itself failed. Say what blocked it instead of rounding to Confirmed or Refuted.
   - **Prior art**: each related PR and issue with its number, its state, and why a closed one was closed.
   - **Conclusion**: whether the issue is valid, which claim is load-bearing and how deeply it was verified, and where the issue's framing or reasoning is wrong, even when the request still stands.
   - **Extra findings**: adjacent gaps the issue does not mention.
   - **Possible fix directions**: brief suggestions when the issue is valid and no PR covers it.
