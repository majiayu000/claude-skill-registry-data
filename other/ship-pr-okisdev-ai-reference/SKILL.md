---
name: ship-pr
description: Ship a change through PR merge (ship it, run the flow, merge this PR), excluding local branch merges and version releases.
argument-hint: "[task-or-pr] [--squash|--merge|--rebase] [--approve] [--admin] [--delete-branch] [--base <branch>] [--draft] [--advisory <check>] [--cwd <path>]"
metadata:
  requires: "integrate-branch commit-changes create-pr verify-pr verify-pr-comments approve-pr draft-reply"
---

## Context

Repository: !`gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null || echo "unknown"`
Default branch: !`out=$(git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null | sed 's@refs/remotes/origin/@@'); echo "${out:-main}"`
Current branch: !`git branch --show-current 2>/dev/null || echo "(not a git repository)"`
Existing PR: !`gh pr view --json number,url -q '"#" + (.number|tostring) + " " + .url' 2>/dev/null || echo "(none)"`
My login: !`gh api user --jq .login 2>/dev/null || echo "unknown"`
Changesets: !`test -d .changeset && echo "yes (.changeset/)" || echo "(none)"`

### Uncommitted changes

!`git status --short 2>/dev/null || echo "(not a git repository)"`

### Commits ahead of base

!`b=$(git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null | sed 's@refs/remotes/origin/@@'); b=${b:-main}; git log "$b"..HEAD --oneline 2>/dev/null || echo "(none or base not found)"`

## Instructions

**The one rule: never merge on state you have not watched settle.** Every check has finished on this head, every thread is resolved, `verify-pr` has judged every commit, and the head you merge is the head you checked. The bar is [examples/run.md](examples/run.md): a status line that names every pending item on every tick, fixes pushed in batches, the gate read again right before the merge, and the merge confirmed from GitHub. Check your run against [examples/rejected.md](examples/rejected.md).

An authorized ship runs from PR creation through the gated merge without asking again. Its authority covers this request, task, and repository only:

- Clarify an ambiguous target before any write.
- A merge of a local branch belongs to `integrate-branch`, with no fetch, push, or question about remote work, even when a PR is open. A version release belongs to `release-changes` when installed.
- An override given for an earlier request (`--admin`, `--advisory`, a skip) does not carry over.
- Before pushing, opening a PR, or merging, read the workflow triggers for automatic deploys and publishing, and report the targets they affect. Proceed when the request covers them. When an unavoidable effect exceeds the request or conflicts with a restriction, hold before the trigger and ask only about that conflict. Permission to ship never starts a separate deployment or publication.

Invoke the skill that owns each kind of work and act on its output:

| Work | Owner |
|---|---|
| Branching, commits, and PR creation | the skills named in [references/build-pr.md](references/build-pr.md); a single-purpose thread fix commits directly, per [references/threads.md](references/threads.md) |
| Whether the PR is worth merging | `verify-pr` |
| Whether a review comment is valid | `verify-pr-comments` |
| A review summary for a contributor | `draft-reply` |
| Approving another author's PR | `approve-pr`, with its self-approval guard and its `gh pr review` write |

### Process

1. **Parse `$ARGUMENTS`.** It opens with a task, a PR number or URL, or nothing (the current branch).

   | Flag | Meaning |
   |---|---|
   | `--squash` (default), `--merge`, `--rebase` | The merge method, validated in step 3. |
   | `--base <branch>` | Passed to PR creation. |
   | `--delete-branch` | Passed to the merge command. |
   | `--cwd <path>` | The repository or worktree the change lives in. Rerun the Context probes there (`git -C <path>`, `gh` run from `<path>`), run every command there, and pass `--cwd <path>` to `integrate-branch`, `commit-changes`, and `create-pr`, whose own probes otherwise read the session's directory. |
   | `--draft` | A hold short of merge, not a skip. |
   | `--advisory <check>` | Leaves a named check out of the wait set; repeatable. The user naming a check to skip during the loop counts the same for this PR, and so does a check the repository's `AGENTS.md` declares advisory. Nothing else does: not a project memory, an earlier session, a check's place in the required set, or a bot login. It never makes a human reviewer skippable. |
   | `--approve` | Names the default on another author's PR, the approval path in condition (3). |
   | `--admin` | Applies only when the user passed it in this request; see `--admin` under Merge gate. |

2. **Resume at the first matching row**, after matching the repository, base, branch, and PR to the request.

   | Priority | Condition | Action |
   |---|---|---|
   | 1 | named or existing PR | capture its number and reconcile its scope |
   | 2 | uncommitted changes present | build the PR from branch and commit |
   | 3 | commits ahead of base but no open PR | build the PR from PR creation |
   | 4 | only a task description on a clean tree | build the PR from implement |
   | 5 | none of the above | nothing shippable; report and stop |

   - Build and reconcile per [references/build-pr.md](references/build-pr.md). On an existing PR, compare its remote head with the requested commits, local edits, and required metadata, and add the missing authorized work before monitoring.
   - Take OWNER and REPO from the Repository value. For an existing PR, take the base from `gh pr view <n> --json baseRefName`.
   - When Current branch is `gitbutler/workspace`, or the change lives in another worktree, read [references/checkout-paths.md](references/checkout-paths.md). The `but` CLI is used only on that branch.

3. **Wait on GitHub's state, not on a clock.** Wait with gh's own watch until something changes, run one monitor pass (step 4), and wait again. Waiting in [references/monitor.md](references/monitor.md) has the bounded commands, which run in the background; Claude Code refuses a command that opens with `sleep N`.
   - **Merge method.** Before the first wait, check it against `gh repo view --json squashMergeAllowed,mergeCommitAllowed,rebaseMergeAllowed`. Replace one the repository does not allow with the first it does (squash, then rebase, then merge) and say so.
   - **Heartbeat.** Show one status line before each wait and one after it. Name each pending item by its exact check or reviewer name, which the user can pass to `--advisory`, with its age, after confirming that it is still moving and not merely pending.
   - **Budget.** Reviews and CI settle in about 15 minutes, so wait through that window, including for an item that finishes around it. Stop after 45 minutes without a settled head unless the user set another limit. That clock restarts at each push, and from the third fix round on, each status line gives the round count and what each round fixed.
   - **Quiet items.** Drop an item only when it is well past the window and the deferred-job check under Waiting finds nothing holding it; report it and stop polling it. A required check, a job held on purpose, and a red conclusion never drop.

4. **Run one monitor pass** per Each pass in [references/monitor.md](references/monitor.md), which covers check and reviewer classification, the thread read, and merge states.
   - **Verify every commit.** Call `verify-pr` on the first pass after creation, then with `--since <last verified head>` for each commit that lands later, whoever pushed it, your own fixes included. Skip a tick where the head has not moved. A `/codex:review`, another engine's review, or a review subagent does not replace it; review delegated to another agent runs the `verify-pr` skill itself.
   - **Carry the Verified head** from the report's last line, and replace it only when a later pass supersedes it. `git rev-parse HEAD` is not a substitute, because it names a commit nobody may have judged.
   - **Act on the report in the same turn.** Start the fixes when it lists findings, merge when it says merge as-is and the gate holds, and keep monitoring a clean PR whose gate is still pending.
   - **Fix every Blocking and fold-in finding** in a follow-up commit. A finding marked follow-up issue stays out of the PR. A fold-in whose fix outgrows the touched files or fails the PR's checks is backed out and becomes one.
   - **Batch the pushes.** While checks or review bots are running on the current head, commit locally and push once they settle, because each push cancels and restarts them.
   - **Settle every unresolved thread** per [references/threads.md](references/threads.md).

5. **Merge, then clean up.**
   - When the Merge gate holds, merge as it says and confirm from `gh pr view <n> --json state,mergedAt`. The exit code is not proof, because `--delete-branch` can fail after the merge succeeded.
   - Report every issue the PR links (`gh pr view <n> --json closingIssuesReferences` and each `#N` in its body) as closed by the merge, closed now because the merge resolved it, or left open with what remains. Leave open an issue the merge only partly addressed or the user said to keep.
   - On a single checkout, return to the default branch and sync it (`git checkout <default> && git pull --ff-only`), so the next ship starts clean. Remove a worktree that held only the shipped branch. A worktree or GitButler checkout follows [references/checkout-paths.md](references/checkout-paths.md). Then stop.
   - When the gate cannot clear, stop watching, leave the branch checked out and its worktree in place, and report the blocker: a persistently red check, required or not; an approval nobody in reach can give; a gating reviewer who cannot be reached; a conflict; a fork head ship-pr cannot push to; or a `verify-pr` recommendation to close or redirect.

### Merge gate

All three conditions and the preconditions hold before a merge. Only an explicit instruction to merge now relaxes them.

**(1) Every check settled**

- The wait set is the full rollup minus the checks step 1 makes advisory. A check outside the required set still counts, and so does a pending review bot.
- Each item leaves pending under step 3's budget and drop rule, and every settled check passes (SUCCESS, NEUTRAL, SKIPPED), with three exceptions:

  | Check | Handling |
  |---|---|
  | A review bot's check that timed out, was cancelled, or failed on its own quota or billing, with no review posted on this head | Check state in [references/monitor.md](references/monitor.md) |
  | A CI job GitHub refused because of the account's billing | Run the workflow's commands locally and ask the user once to skip the job with those results, instead of waiting |
  | A Bot review's check, once that review has posted on this head | Its color does not block; condition (2) covers its threads |

- A green is stale when commits that reached the base after the newest completion in the rollup touch files the PR changes. Refresh the head per Stale green in [references/monitor.md](references/monitor.md) and wait for the fresh run. Age alone never makes a green stale, because a needless refresh cancels the review bots and reruns every check. A conflict, or a branch the ruleset requires to be up to date, follows Merge state there.
- Discover the required set, per the same file, before judging silence or `--admin` eligibility. Never hardcode a check or bot name; a review bot is one whose `user.type == "Bot"` on `gh api --paginate repos/$OWNER/$REPO/pulls/<n>/reviews`.

**(2) Threads resolved.** ship-pr's own reviewThreads read returns no `isResolved == false`.

**(3) Reviewers satisfied**

- The count of distinct current APPROVED reviewers meets `required_approving_review_count`, and no GATING reviewer (a human or a required reviewer, by their latest review) is in CHANGES_REQUESTED. Address the feedback and wait for a new approval instead of dismissing the review.
- On another author's PR (the author is not My login), when a required approval is the only thing missing and conditions (1) and (2) hold, run `/approve-pr <n>` without `--merge`, then read the gate again. `approve-pr` makes its own fresh check, so its decline is the blocker. If it declines only because the base branch would not count this account's approval (it pushed the last commit), a user-passed `--admin` may cover it.
- On the user's own PR, GitHub blocks self-approval, so a missing approval waits for a human reviewer or a user-passed `--admin`.

**Preconditions**

- `mergeable` is not CONFLICTING, and `mergeStateStatus` is neither DIRTY nor DRAFT; a draft follows Draft state in [references/monitor.md](references/monitor.md).
- `mergeStateStatus` is CLEAN. UNSTABLE or BLOCKED is acceptable only after listing every non-passing check in `statusCheckRollup` and confirming that each is one of these: excluded by condition (1), a quiet item step 3 allows dropping, a completed Bot-review check whose threads are resolved, or, with a user-passed `--admin`, a review requirement the approval path could not clear.
- `verify-pr` recommends merging.

**Merge**

- Right before merging, check all conditions and preconditions again and read `headRefOid` again. If the head differs from the one the gate evaluated, run another monitor pass first.
- Merge with the configured method and `--match-head-commit <verified head>`, so that GitHub refuses a commit `verify-pr` never judged. When the Verified head is behind the head about to merge, or the merge is refused for it, run `verify-pr <n> --since <verified head>` and act on it first.
- Add `--delete-branch` if requested. A squash merge's body follows Merge body in [references/monitor.md](references/monitor.md).

**Merge queue**

- On a base with a merge queue, the merge command enqueues the PR, which stays pending until the queue merges or removes it (Merge state in [references/monitor.md](references/monitor.md)).
- When the user passed `--admin` or said to skip the queue, merge directly with `gh pr merge --admin --match-head-commit` within the `--admin` rules. Take a PR that is already queued out of the queue first. When its green predates the current base, refresh it (`gh pr update-branch`, or test the merged tree locally) and merge on that result.

**`--admin`** is the user's decision, never ship-pr's.

- Add it only when the user passed it in this request; a PR added to this repository's current `--admin` batch inherits it. Then merge past a shortfall it covers without asking again.
- It covers a review requirement: on the user's own PR, one that self-approval cannot satisfy; on another author's PR, one that remains after condition (3)'s approval path has run and that an approval cannot clear (a review window, a code-owner rule). The report names what it bypassed.
- It may force past BLOCKED or UNSTABLE only when the sole cause is such a requirement or a quiet item step 3 allows dropping. It never overrides a red non-review check, a pending item that is still moving, a stale green, an unresolved thread, a CHANGES_REQUESTED review, or a CONFLICTING, DIRTY, or DRAFT PR.

**Merge now.** An explicit instruction to merge this PR now replaces conditions (1) and (2), the limits on UNSTABLE and BLOCKED, and the second check before merging. Read the head again, merge at once, and report every check still pending or red and every open thread. It still does not merge a CONFLICTING, DIRTY, or DRAFT PR, and it adds `--admin` only within the rules above. A merge GitHub refuses is reported as the blocker.

### Rules

- Nothing posted under the user's name carries a trace of tooling: no `Co-Authored-By` trailer naming a coding tool, no generated-by line, no session link.
- Commit and push all authorized work, the changeset included, before creating the PR, and move excluded work out of the way before branching, so that no PR opens over a dirty tree.
- A change group, meaning what the user asked to ship together, gets one branch and one PR unless the user splits it. Leave another agent's branch and staged work alone.
- With several PRs in one request, watch each on its own, show one status block per tick that names every PR, and merge each as soon as its own gate holds. Hold a ready PR only for a PR its branch depends on, and refresh the dependent one after its parent merges.
- Status lines, questions, and the final report use the language of the user's request.
