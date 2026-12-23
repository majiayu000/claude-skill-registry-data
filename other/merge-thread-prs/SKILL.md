---
name: merge-thread-prs
description: "Repeat until every open pull request that is linked to the current thread is merged: merge each one (or enable auto-merge while only its required checks run) when Codex gave it a +1, CodSpeed (when the repository has it) shows no regression or only small regressions that the overall improvement outweighs, every required check passed, and it has no merge conflict; invoke $repair-pr on each one with a failure; and wait while bots and checks run. Stop a pull request only when it cannot make progress. Use only when a human explicitly invokes $merge-thread-prs, /merge-thread-prs, $labor0, or /labor0."
argument-hint: "[dry run]"
disable-model-invocation: true
---

# Merge Thread PRs

Merge the good pull requests of the current thread, enable auto-merge on the
pull requests that wait only for GitHub, invoke `$repair-pr` for each of the
others, and wait for the bots and checks. Repeat this until every
pull request of the thread is merged, or cannot make progress. Then report
the results.

## Authorization

Start only when a human invokes this skill directly. A human's explicit
`$labor0` or `/labor0` invocation counts as a direct request for this skill
after `$parallel-prs` finishes. Do not start it from any other skill, an
agent, a schedule, or an automation. The invocation
authorizes these actions on the pull requests of the thread, and no others:

- Merge each pull request that the [check](#check-the-pull-requests) marks as
  `merge`: through `$merge-pr` first, and in another way when `$merge-pr`
  does not merge it (see [Merge](#merge)).
- Enable auto-merge on each pull request that the check marks as
  `auto_merge`, and disable auto-merge on each pull request that the check
  marks with `disableAutoMerge` (see [Auto-merge](#auto-merge)).
- Invoke `$repair-pr` on each pull request that the check marks as `repair`,
  in each round of the [loop](#loop).

Do not ask for a confirmation again. When the human asks for a dry run, or
only for a list, run the check one time and report. Do not merge, repair, or
wait.

Run the loop in this conversation. Wait only as [Wait](#wait) tells: with
the PR watch of T3 Code, or with the `wait` command of the script. Do not
schedule a later run or create an automation. Start subagents only for the
parallel repairs of a round (see [Repair](#repair)), and wait for them in
this conversation.

## Find the pull requests of the thread

- In T3 Code, call `list_thread_pull_requests`. The targets are the pull
  requests that it returns.
- Outside T3 Code, the targets are the pull requests that this conversation
  created or linked. If there are none, ask the human for the pull request
  URLs.

Find the targets one time, at the start. Do not add other pull requests, for
example other pull requests of the same author or the same repository. If
the thread has no pull request, report that and stop.

## Check the pull requests

Replace `<SKILL_DIR>` with the absolute path of this skill's directory. Give
the URL of each target:

```sh
node <SKILL_DIR>/scripts/merge-thread-prs.mjs check <PR_URL>...
```

The script only reads. It checks these conditions on the head commit of each
open pull request:

A condition that fails only because a bot or a check has not finished on the
head commit has `pending: true`. Waiting can make it pass.

- **codex**: `chatgpt-codex-connector[bot]` put a +1 reaction on the pull
  request, and its review state says that Codex completed the review of the
  head commit with no unresolved findings. A +1 for an older commit does not
  count. It is pending when Codex did not complete a review of the head
  commit yet, or did not put the +1 yet after a review without findings.
- **codspeed**: When the repository has CodSpeed (a workflow mentions
  CodSpeed, or CodSpeed reported on the head commit), the CodSpeed result
  shows no regressed benchmark, or the agent accepted the regressions (see
  [Review the CodSpeed regressions](#review-the-codspeed-regressions)). A
  running analysis is pending. When CodSpeed did not run because its jobs were
  skipped, the condition passes. When the repository has no CodSpeed, the
  condition passes.
- **ci**: Every check that the base branch requires (branch protection or
  rulesets) completed with success, neutral, or skipped. A required check
  that is running or did not report fails. It is pending when no required
  check completed with a failure. Checks that are not required are ignored.
- **conflict**: GitHub reports no merge conflict. When GitHub did not compute
  the merge state after a few tries, the condition is pending.

The script prints one JSON object. `checkedAt` is the time of the check.
`byVerdict` groups the URLs by verdict. `repairBatch` and `repairDeferred`
tell which pull requests to [repair](#repair) in this round. `waitMode` tells
how to [wait](#wait). Each item of `pullRequests` has `verdict`, `reasons`,
`headSha`, `autoMergeEnabled`, and `checks` with `ok` and `detail` for each
condition. A merged pull request has `mergeCommitSha`. An item has
`disableAutoMerge: true` when its auto-merge must be disabled (see
[Auto-merge](#auto-merge)):

| Verdict | Meaning | Action |
| --- | --- | --- |
| `merge` | All conditions pass, and the pull request is ready and targets the default branch. | [Merge](#merge) |
| `auto_merge` | codex and codspeed pass, and each other failing condition is pending and checked by GitHub before an auto-merge (ci, conflict). The pull request is ready, targets the default branch, the repository allows auto-merge, and auto-merge is not enabled. | [Auto-merge](#auto-merge) |
| `review_codspeed` | Only the codspeed condition fails, and CodSpeed lists every regressed benchmark. | [Review the CodSpeed regressions](#review-the-codspeed-regressions) |
| `repair` | At least one condition fails, and is not pending. `reasons` lists only those conditions. | [Repair](#repair) |
| `wait` | Every failing condition is pending, or the CodSpeed review waits for pending conditions. | [Wait](#wait) |
| `hold` | All conditions pass, but the pull request is a draft, or its base is not the default branch (an upper stack layer). | Report |
| `skip` | The pull request is merged or closed. | Report |
| `error` | A query for this pull request failed. | Report the error |

Exit code 0 means that every pull request was evaluated. Exit code 1 means
that at least one pull request has the `error` verdict. Exit code 2 means
that the arguments are wrong. Do not decide a verdict in another way, and do
not merge a pull request that the script did not mark as `merge`.

## Loop

Keep a list of the active targets: at the start, all targets. Do one round
after the other, until no target is active:

1. Run the check on the active targets. Add one `--accept-codspeed` option
   for each key that you accepted in this run. A key matches only the same
   head commit and regressions, so an old key does no harm. After a wait with
   the `wait` command, use its output as this check.
2. Remove each target with the verdict `skip` (merged or closed) from the
   active targets.
3. Disable the auto-merge of each target with `disableAutoMerge`. Then do
   the [CodSpeed review](#review-the-codspeed-regressions), the
   [merges](#merge), the [auto-merges](#auto-merge), and the
   [repairs](#repair) for the verdicts of this round, in this order.
4. If this round merged, enabled auto-merge on, or repaired no pull request,
   and an active target has the verdict `wait`, [wait](#wait).

Stop a target (remove it from the active targets, and report it as stopped
with the reason) when it cannot make progress:

- **draft**: it has the verdict `hold` because it is a draft.
- **base**: it has the verdict `hold` because its base is not the default
  branch, and in two rounds one after the other, its base branch was not the
  head branch of an active target. While a lower stack layer is active, the
  upper layer stays active. GitHub changes the base of the upper layer when
  the lower layer is merged and its branch is deleted.
- **repair without progress**: `$repair-pr` made no new commit (the head
  commit did not change), and the next check gives the verdict `repair` with
  the same reasons.
- **too many repairs**: it needs `$repair-pr` again after 10 invocations on
  it in this run.
- **cannot merge**: the merge failed for a cause that no merge method and no
  `$repair-pr` can change, for example the account has no permission to
  merge into the base branch.
- **error**: it has the verdict `error` in two rounds one after the other.
- **wait timeout**: it has the verdict `wait`, and 60 minutes or more passed
  from the `checkedAt` of the first check in this run that gave it the
  verdict `wait` at the same head commit, to the `checkedAt` of this check.
- **other repository**: it needs `$repair-pr`, but no local checkout of its
  repository exists.

Do not stop a target for other reasons. A new commit from `$repair-pr`
starts a new attempt: count the wait time again from zero for the new head
commit.

## Review the CodSpeed regressions

For each pull request with `review_codspeed`, read its `codspeedReview`:
`title` (the overall result, for example "improve performance by 12%"),
`regressions` and `improvements` (each benchmark with `name`, `base`, `head`,
and `change`), `regressedCount`, `improvedCount`, `improvementsComplete`,
`warnings`, and `link`. Open the link when you need more data.

Accept the regressions only when the overall improvement is large enough that
the regressions are acceptable:

- The improvements are clearly larger than the regressions, in the number of
  benchmarks and in their size. The overall CodSpeed result is an
  improvement.
- Each regression is small, for example a few percent. A large regression
  of one benchmark is not acceptable, even when many benchmarks improve.
- If `improvementsComplete` is false, use the overall result and the link to
  find the size of the improvements.
- If you are not sure, do not accept. CodSpeed warnings, for example
  "different hardware", do not make a regression acceptable.

Record your decision and a short reason for each pull request. Do not ask the
human to confirm it.

Then run the check again with all targets, and with one `--accept-codspeed`
option for each pull request whose regressions you accepted:

```sh
node <SKILL_DIR>/scripts/merge-thread-prs.mjs check --accept-codspeed <key> <PR_URL>...
```

Use only the `key` of `codspeedReview` from this round. The key changes when
the head commit or the regressed benchmarks change. If
`codspeedReview.accepted` is false or the key is in `unmatchedAcceptKeys`,
the pull request changed: use its new verdict. Use the verdicts of this
second check for the rest of the round. A pull request whose regressions you
did not accept has the verdict `review_codspeed`: treat it as `repair`.

## Merge

Merge each pull request with the verdict `merge`, one at a time, in the order
of the output. For each one, invoke `$merge-pr` (in Claude Code, the `Skill`
tool with `merge-pr`) as a handoff with these constraints:

- The target is that one pull request URL.
- This skill owns the readiness checks. Pass `--match-head-commit <headSha>`
  with the `headSha` of the check, so that GitHub merges only the checked
  commit.
- Pass `--no-auto`: merge now, or do not merge.

Follow the instructions of `$merge-pr` for the merge and its verification.

If `$merge-pr` does not report `merged` for a pull request, find the cause
from its error:

- When the pull request must change, for example an earlier merge in this
  round made a conflict, do not merge it now. The next round checks it again
  and gives `repair`.
- In other cases, merge it in another way, for example with the
  `pull_request_merge` tool of T3 Code, or with
  `gh pr merge <PR_URL> --squash --match-head-commit <headSha>`. Merge only
  the `headSha` of the check. Do not use `--admin`: it skips the required
  checks of the base branch.

Record each merge error for the report.

## Auto-merge

Use auto-merge as much as possible: GitHub merges the pull request as soon as
its required checks pass, without a wait or a new round.

Enable auto-merge on each pull request with the verdict `auto_merge`, one at
a time, in the order of the output. For each one, invoke `$merge-pr` as a
handoff with these constraints:

- The target is that one pull request URL.
- Pass `--match-head-commit <headSha>` with the `headSha` of the check.
- Do not pass `--no-auto`.

`auto_merge_pending` and `merged` are both success. When `$merge-pr` reports
another outcome, record the error. The next round checks the pull request
again, and tries again if its verdict is still `auto_merge`. Do not use
`--admin`.

GitHub does not check the codex and codspeed conditions before an
auto-merge, and a new commit does not always disable the auto-merge. Thus the
check gives `disableAutoMerge: true` when an enabled auto-merge could merge a
pull request whose codex or codspeed condition does not pass, for example
after a new commit, or whose verdict is `repair` or `review_codspeed`.
Disable it at the start of the round, before a repair pushes a new commit:

```sh
gh pr merge <PR_URL> --disable-auto
```

A pull request with an enabled auto-merge has the verdict `wait` while its
checks run. GitHub merges it, and the next check gives `skip`. When the
pull request becomes ready to merge now (verdict `merge`), merge it as usual.

## Repair

After the merges of the round, repair the pull requests of `repairBatch` in
the check output, all at the same time. `repairBatch` has at most one pull
request of each stack: the lowest layer with the verdict `repair`.
`repairDeferred` lists the other layers with the verdict `repair`. Do not
repair them in this round, because the repair of the lower layer can restack
them. The next round checks them again.

For each pull request of `repairBatch`, start one subagent, and start all of
them before you wait for the first one:

- In Claude Code, use the `Agent` tool, with one call for each pull request
  in the same message.
- In other agents, use the tool of the agent that starts subagents.

Give each subagent this brief:

- Invoke `$repair-pr <PR_URL>` (in Claude Code, the `Skill` tool with the
  skill `repair-pr` and the pull request URL as `args`), and follow its
  instructions completely.
- The invocation comes from `$merge-thread-prs`, which the human invoked.
- Use an isolated linked worktree for each repair. If a registered stack
  already has a dedicated, clean, idle worktree with its gh-stack catalog,
  use it under the stack lock. Never take a branch from another worker.
- Pass the user's merge or rebase instructions to `$repair-pr`. For a
  conflict, it can merge the immediate base into the branch or rebase
  the branch onto that base. Leave verified external dependents alone.
- Do not merge or approve the pull request. Post only comments that
  `$repair-pr` permits.
- Report the head commit before and after, the repaired problems and
  commits, the thread outcomes, and what was not repaired.

When the account of this thread needs a setup in each subagent (for example
a bot account that registers each agent thread), put that setup at the start
of the brief.

Wait until every subagent of the round has finished. `$repair-pr` decides
what to repair and what to report. Do not repair a pull request in another
way. Record the head commit before and after each repair. Do not merge a
pull request in the round of its repair. The next round checks the new head
commit, and usually waits for the bots and checks on it.

`$repair-pr` needs a checkout of the pull request's repository. If no local
checkout of that repository exists, do not start a repair for that pull
request, and stop the target. When the loop ends, remove the worktrees of
the repairs that are clean.

## Wait

Wait for the bots and checks of all active targets. The check output tells
how: `waitMode` is `watch` when the PR watch of T3 Code wakes the thread for
each target with the verdict `wait`, and `script` when it does not.

The PR watch (`watch_pull_request`) wakes the thread when a check fails,
when the required checks pass, on a new comment or review, on a conflict, and
on a merge or close. Its tool description does not name reactions or edited
comments, so do not expect a wake for them. Thus the watch can miss the +1 of
Codex after a review without findings. It also cannot see a required check
that never reports. The
script gives `wakesWatch: true` to a target with the verdict `wait` only when
the watch wakes the thread at the latest when one of its pending conditions
changes: every required check that did not pass is running.

### Wait with the PR watch

Use this in T3 Code when `waitMode` is `watch`, the `watch_pull_request`
tool is available, and you can run a shell command in the background that
wakes you when it exits (in Claude Code, Bash with `run_in_background`).
Otherwise, [wait with the script](#wait-with-the-script).

The watch can sleep for a long time, for example when a required check
stays queued. A deadline guard makes sure that the next round runs no later
than the [wait timeout](#loop) of the targets:

1. Find the deadline: for each active target with the verdict `wait`, the
   `checkedAt` of the first check in this run that gave it the verdict `wait`
   at its current head commit, plus 60 minutes. Use the earliest of these
   times.
2. Call `watch_pull_request` with the URL and `until: "merged"` for each
   active target that is open and that you did not watch in this run. The
   watch stays on for the rest of the run. Do not call it again on a wake.
3. Start the deadline guard in the background, with all active targets, the
   accepted keys, and the deadline as an ISO 8601 time:

   ```sh
   node <SKILL_DIR>/scripts/merge-thread-prs.mjs wait --interval 3600 --deadline <time> [--accept-codspeed <key>]... <PR_URL>...
   ```

   The guard checks the targets one time at the start and one time at the
   deadline. Give the background command a timeout that is longer than the
   time to the deadline.
4. End your turn with one short line that names the targets that wait and
   their pending conditions. Do not report the results yet.
5. When you wake up, start the next round of the [loop](#loop):
   - When the watch woke you, stop the guard (in Claude Code, `TaskStop`)
     before the check of the round.
   - When the guard exited, use its output as the check of the round.

   A wake does not decide a verdict. If the next message is from the human,
   answer it first, and continue the loop unless the human stops it.

While it sleeps, the watch uses no tokens, and the guard makes no GitHub
queries.

### Wait with the script

Use this when you cannot [wait with the PR watch](#wait-with-the-pr-watch). Run
the `wait` command with all active targets and the accepted keys:

```sh
node <SKILL_DIR>/scripts/merge-thread-prs.mjs wait [--accept-codspeed <key>]... <PR_URL>...
```

The command checks the targets again every 30 seconds. It returns when no
target has the verdict `wait`, when a target gets the verdict `merge`,
`auto_merge`, `review_codspeed`, `repair`, or `error`, when a target gets
`disableAutoMerge`, or after 540 seconds. Its output is
the output of `check`, with `waitedSeconds` and `timedOut`. Give the shell
command a timeout that is longer than 540 seconds, for example 600 seconds.
In an agent with a shorter command timeout, give a smaller `--timeout
<seconds>`. Then start the next round.

Do not wait in another way, for example with `sleep`, `gh pr checks
--watch`, Monitor, or ScheduleWakeup.

### End the watches

When you stop a target, call `unwatch_pull_request` for it if you watched
it. When the loop ends, call `unwatch_pull_request` for each target that you
watched in this run and that is still open.

## Report

Report when the loop ends. Do not report each round. Write the report in the
language of the human's request. Give the number of rounds, and for each pull
request, give the linked URL and title, and:

- **Merged**: the merge commit (`mergeCommitSha`), whether GitHub merged it
  through auto-merge, and the number of `$repair-pr` invocations before the
  merge. For accepted CodSpeed regressions, give the regressed
  benchmarks and the reason that you accepted them.
- **Closed**: the pull request was closed, not merged.
- **Stopped**: the stop reason from the [loop](#loop), the last verdict
  reasons, the last merge error if any, the final head SHA, whether its
  auto-merge is still enabled, and a
  summary of the `$repair-pr` results: the repaired problems and commits, the
  resolved threads, and what it did not repair.

For a dry run, list each pull request with its verdict and reasons in place
of the results.
