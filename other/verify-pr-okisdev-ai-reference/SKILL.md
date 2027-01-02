---
name: verify-pr
description: Verify a GitHub PR against its stated goal and the surrounding codebase, judging whether it should exist at all before correctness, tests, conventions, and side effects.
argument-hint: "<pr-number-or-url> [--since <sha>]"
---

## Context

Repository: !`gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null || echo "unknown"`
Default branch: !`out=$(git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null | sed 's@refs/remotes/origin/@@'); echo "${out:-main}"`
Current branch: !`git branch --show-current 2>/dev/null || echo "(not a git repository)"`

## Instructions

**The one rule: necessity gates everything.** A clean PR that should not exist is a close, and a fix that quiets the symptom while its cause stays reachable is a push back. The bar is a report a maintainer could post as their own review, with every claim pinned to `file:line` or to a command and its result. Before writing, open whichever of [examples/merge.md](examples/merge.md) and [examples/push-back.md](examples/push-back.md) is closer to this PR, and check the draft against [examples/rejected.md](examples/rejected.md).

Start without asking. Verify claims against evidence rather than giving opinions. An issue goes to `/verify-issue`, and review comments go to `/verify-pr-comments`.

### Process

1. **Fetch the PR.** The first positional of `$ARGUMENTS` is a PR number or a full PR URL. Read its state and its patch:

   ```bash
   gh pr view <num> --json number,title,body,headRefName,baseRefName,headRefOid,baseRefOid,mergeable,mergeStateStatus,statusCheckRollup,reviews,comments,additions,deletions,files
   gh pr diff <num>
   ```

   Keep `headRefOid` and `baseRefOid` for the last line of the report. When `gh` cannot reach GitHub, read the PR state, body, threads, and patch from the files the dispatcher staged (`.review/`, `refs/pr/*`). With none staged, make the first reply a request for them, not a verdict.

2. **With `--since <sha>`, fetch only the delta** instead of the full patch, so that re-reading a PR after each push stays cheap enough to happen every time:

   ```bash
   gh api -H 'Accept: application/vnd.github.diff' repos/<owner>/<repo>/compare/<sha>...<headRefOid>
   gh api repos/<owner>/<repo>/compare/<sha>...<headRefOid> --jq '.status, (.commits[] | .sha[0:7] + " " + (.commit.message | split("\n")[0]))'
   ```

   - Judge the delta on every dimension in step 5 except necessity, which always covers the whole PR: a clean delta can still belong to a PR that should not exist.
   - A compare `status` other than `ahead` or `identical`, or a failed lookup, means a force-push rewrote the range. Say so and judge the full patch.

3. **Read what was asked.** Fetch each issue the body links (`Closes #X`, `Fixes #X`, a bare `#XXXX`) with `gh issue view <issue-num>`, and judge the PR against the issue's request, not only its own description. The gap between the two is a finding, and so is a `Closes #X` whose scope, files, or behavior the diff only partly ships, even when the shipped code works.

4. **Search for prior art**, in parallel with reading the diff:
   - Run `gh pr list --search "<keywords>" --state all` and `gh issue list --search "<keywords>" --state all` for a competing PR, a merged fix that supersedes this one, or a duplicate issue. Read a closed PR's last comments, because the reason an approach was abandoned often applies here.
   - Grep the codebase for functionality the PR should reuse.
   - Look for a published package, sibling repository, CLI command, or hosted service that already does this.
   - Check a load-bearing claim about a third-party API in its source at the pinned version (`read-source` when installed).

5. **Judge each dimension** in this order. Skip one that does not apply, except necessity; a PR without tests gets that as a finding.
   - **Necessity.** The problem is real and still unsolved in the codebase. The PR duplicates no open or merged PR, and no code or package it should reuse. It meets the issue's request, and its value justifies the code someone will maintain.
   - **Correctness.** Restate the claim so that it can fail: the condition, the observable, and what counts as fixed. Then say whether the diff removes the cause or patches a symptom one layer down.
     - A fix to runtime behavior (a crash, wrong output, an environment difference) is proven by running it: follow [references/reproduce.md](references/reproduce.md). A symptom that never appears on the merge base is its own finding, because the PR then fixes nothing observable.
     - A UI, CLI, or TUI change is exercised, whether it is a fix or a feature: a render in a browser (`verify-ui` when installed), or the command's captured output.
     - A PR that claims a sweep is grepped repo wide for the pattern. A missed site is Blocking.
     - A PR that claims unchanged behavior is checked by running the old and new implementations on the same generated inputs.
   - **Test quality.** The new tests cover the change and match the repository's mock style, helpers, and naming. Run them with only the source reverted to the base: a test that still passes proves nothing about the change.
   - **Conventions.** Written rules in `AGENTS.md` and `CLAUDE.md` come first, then the nearest in-repo precedent (a sibling hook, test, doc example, or type). On a contributor's PR, the maintainers' recent review comments in the same area also set direction. Report a deviation only when you can cite the rule or pattern it breaks; a choice that mirrors a sibling conforms even if you would write it differently.
   - **Side effects.** The change is safe for the code around it: other plugins, related event handlers, IME composition, neighboring modules.

   Where a dimension spans three or more files, send `Explore` agents in parallel for necessity, test patterns, and conventions, then check each deviation they report against the code yourself. Read correctness and side effects directly.

6. **Read CI and reviews as data.** Green CI shows that the tree builds, and a bot's "no issues found" is one data point; neither replaces reading the diff. Report a pending check as pending and move on, because `ship-pr` owns the wait. A pending check, an unposted review, a human's `CHANGES_REQUESTED`, and an unresolved thread each block the merge even when every dimension is OK.

7. **Classify each finding.**

   | Class | Meaning |
   |---|---|
   | Blocking | Must be fixed before merge. For necessity, it is a reason not to merge at all. |
   | Polish | Improves the PR, but a maintainer would not hold it back. |
   | Pre-existing | Predates the PR and never blocks it. Mark it **fold in** when the fix stays in files the PR already touches, is small enough to review with it, needs no product or API decision, and is covered by the PR's tests or checks. Otherwise suggest a follow-up issue. |

8. **Report** in this structure, leaving out any section with nothing in it.

   - **PR summary**: number, title, head SHA, mergeable state, linked issue, and the scope judged (the whole patch, or `<sha>..<head>`).
   - **Verdict table**:

     | Dimension | Verdict | One-line note |
     |-----------|---------|---------------|
     | Necessity | OK / minor / fail / inconclusive | fail = redundant or unjustified; inconclusive = the duplicate search did not run or finish |
     | Correctness | OK / minor / fail / inconclusive | inconclusive = the measurement itself failed (no valid baseline, the repro would not run) |
     | Test quality | OK / minor / fail | |
     | Conventions / paradigm | OK / minor / fail | cites the rule or pattern a deviation breaks |
     | Side effects | OK / minor / fail | |
     | CI | green / failing / pending / stale / inconclusive | read from `statusCheckRollup` on the Verified head; a local test run is Correctness evidence, never CI; stale = base commits since the run touch files the PR changes; inconclusive = GitHub unreachable |

   - **Findings**: one subsection per dimension that is not OK, each finding labeled with its class, its evidence (`file:line`, PR, issue, or repository), and a concrete fix or redirect.
   - **Final recommendation**: exactly one of the four below. When another open PR covers the same ground, judge both and name the one that lands and what to take from the other.
     - **Close or redirect**: existing code, a package, a sibling repository, or another PR already meets the goal. Name it, and name any part of this PR worth salvaging as a smaller follow-up.
     - **Merge as-is**: every dimension is OK and nothing is Blocking.
     - **Merge after small fixes**: necessity holds. List each Blocking item with `file:line` and the change, and say whether every fix passes the fold-in test, which lets a maintainer push them instead of waiting for the author.
     - **Push back**: necessity holds, but the implementation needs significant rework. Say why.
   - **Merge readiness**: each blocker from step 6 that still holds the merge, whatever the recommendation. Point to `/verify-pr-comments` for open threads.
   - **Optional follow-ups**: Polish items, and Pre-existing gaps marked fold in (with `file:line` and the change) or follow-up issue (with the part of the fold-in test it fails).
   - **Verified head**: the `headRefOid` this pass judged and the `baseRefOid` it was judged against, with the head given as the `--since` value for the next pass.

### Rules

- The recommendation holds only for the head and base it was computed on. A later commit is unverified however small it looks, and green CI does not cover it; run again with `--since`. When the base has moved, judge the merged result again.
- This skill is read-only. It never edits the user's files, commits, or pushes; the throwaway worktree in `references/reproduce.md` is the one place it checks out the PR.
- Report in the language of the user's request.
