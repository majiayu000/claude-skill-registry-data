---
name: maintain-repo
description: "Run the maintenance tasks of the GitHub repository in which it is invoked, one time. The tasks are: merge-good-prs (squash-merge every open pull request that a collaborator with write access opened, that Codex approved with a +1 reaction, and on which CodSpeed found no regression, found only regressions that the agent judges unrelated to the changed code, or did not run) and repair-my-prs (run $repair-pr with one claudeAgent/claude-sonnet-5-5 subagent for each of the human's own open pull requests that has a merge conflict, unresolved review feedback, or failing checks). Use only when a human explicitly invokes $maintain-repo or /maintain-repo."
argument-hint: "[task names] [dry run]"
disable-model-invocation: true
---

# Maintain Repo

Run the maintenance tasks of the GitHub repository in which this skill is
invoked one time, and report the results.

Start only when a human invokes this skill directly. Do not start it from
another skill, an agent, a schedule, or an automation. The invocation
authorizes the changes that each task describes, for example the merges of
merge-good-prs and the repairs of repair-my-prs. Do not ask for a
confirmation again.

This is a one-time run. Do not wait for checks, reviews, or bots, do not poll,
and do not schedule a later run. A pull request that is not ready now is
reported, and the next run can handle it. Waiting for the subagents that a
task starts is not polling: their completion wakes you.

## Select the tasks

The target is always the GitHub repository of the current checkout: the
repository in which the human invoked this skill. Run the scripts from that
checkout. Do not run a task on another repository, even when the human names
one. If the current directory is not in a checkout of a GitHub repository,
stop and tell the human to invoke the skill in the checkout of the repository
to maintain.

| Task | What it does |
| ---- | ------------ |
| [merge-good-prs](#merge-good-prs) | Squash-merges the good open pull requests. |
| [repair-my-prs](#repair-my-prs) | Runs `$repair-pr` on each of the human's own open pull requests that needs a repair. |

- If the human names tasks, run only those tasks. If a name is not in the
  table, stop before you run a task, and show the table.
- Otherwise, run all tasks, in the order of the table.
- If the human asks for a dry run, or only for a list, run each task in its
  read-only mode and change nothing.
- If a task fails, report the failure and continue with the next task.

In the commands, replace `<SKILL_DIR>` with the absolute path of this skill's
directory.

## merge-good-prs

Merge every open pull request that satisfies all of these conditions:

- **state**: The pull request is not a draft, and its base is the default
  branch of the repository. A layer of a stack is merged when its base is the
  default branch.
- **author**: The author is a user with write access to the repository (the
  write, maintain, or admin role). Pull requests of bots, for example
  Renovate, are not merged.
- **codex**: `chatgpt-codex-connector[bot]` put a +1 reaction on the pull
  request. Its review state (the `codex-review-state` comment) also says that
  Codex completed the review of the head commit and has no unresolved
  findings. A +1 for an older commit does not count.
- **codspeed**: CodSpeed found no regressed benchmark in the head commit,
  CodSpeed did not run on the head commit, or you found that every regressed
  benchmark is unrelated to the change (see
  [Review the CodSpeed regressions](#review-the-codspeed-regressions)):
  - The `CodSpeed Performance Analysis` check run of the CodSpeed app is the
    main result. CodSpeed creates it for each analysis, also when it does not
    comment. The check run passes when its conclusion is `success` and it
    reports no `❌` (regressed) benchmark. A `neutral` conclusion, for
    example "Performance Regression: -3.88%" or "1 benchmark regressed",
    fails. A running analysis fails until it completes.
  - Without that check run, a `codspeed[bot]` comment on the head commit is
    the result. "Not alter performance" and "improve performance" with no
    `❌` benchmark pass.
  - Without both, CodSpeed did not run, for example because a workflow path
    filter skipped the benchmarks for a change outside the benchmarked code.
    This passes only when every check run of the head commit is complete and
    every check run with "CodSpeed" in its name was skipped or does not
    exist. A CodSpeed job that ran must give a result, and a running
    workflow can still start CodSpeed.

`scripts/merge-good-prs.mjs` checks these conditions. Do not check them in
another way, and do not merge a pull request that the script does not mark
as `good`.

First, run the read-only check:

```sh
node <SKILL_DIR>/scripts/merge-good-prs.mjs check
```

Then [review the CodSpeed regressions](#review-the-codspeed-regressions) of
each pull request in `codspeedReview`. For a dry run, stop here and report.
Otherwise, check and merge in one command. Add one `--ignore-codspeed` option
for each pull request whose regressed benchmarks are all unrelated to the
change:

```sh
node <SKILL_DIR>/scripts/merge-good-prs.mjs merge [--ignore-codspeed <number>=<key>]...
```

The script prints one JSON object. Each item of `pullRequests` has `good`,
and `checks` with the result and a detail for each condition. `codspeedReview`
lists the pull requests whose regressions are not reviewed. When
`--ignore-codspeed` names a pull request, its item has `ignoreCodspeed`: `ok`
is false when the script did not ignore the regressions, for example because
the head commit or the regressed benchmarks changed after the review. For
`merge`, each good pull request also has `merge.outcome`:

- `merged`: GitHub merged the pull request. `merge.mergeCommitSha` is the
  commit on the default branch.
- `not_merged`: GitHub did not merge it. `merge.error` has the message, for
  example a pending required check, a conflict, or a new head commit.

The script merges the good pull requests one at a time, in the order of their
numbers. It runs `gh pr merge --squash --match-head-commit <sha>`, so it does
not merge a commit that it did not check. It tries again when an earlier
merge in the same run changed the base branch.

Exit code 0 means that every good pull request merged. Exit code 1 means
that at least one good pull request did not merge. Exit code 2 means that a
query failed: show the error and stop this task. Do not report a partial
result as complete.

Obey these limits:

- Do not use `--admin`, auto-merge, or a merge queue to merge a pull request
  that GitHub does not merge now.
- Do not change a pull request to make it pass a condition. Do not push,
  rebase, approve, comment, react, label, or rerun checks.
- Do not merge a pull request in another way when the script does not merge
  it.
- Give `--ignore-codspeed` only with the `key` of a review that you or your
  subagent completed in this run. Do not reuse a key of an earlier run.

### Review the CodSpeed regressions

CodSpeed reports a regression for every benchmark that became slower, also
when the change cannot affect it. For example, a change to the code of a
function can move other code in the binary, and the measurement of an
unrelated benchmark changes. Ignore a regression only when the change is not
related to it.

The script gives `codspeedReview` to a pull request that fails only the
codspeed condition, and only when the CodSpeed report lists every regressed
benchmark. It has:

- `key`: the value for `--ignore-codspeed`. It changes when the head commit or
  the set of regressed benchmarks changes.
- `benchmarks`: each regressed benchmark, with `name`, `uri`, the benchmark
  source `file`, and `base`, `head`, and `change` (for example `-9.45%`).
- `changedFiles`: the files that the pull request changes.
- `baseSha`: the base commit of the pull request.

For each pull request in the `codspeedReview` list of the output:

1. Read the diff with `gh pr diff <number>`.
2. For each regressed benchmark, read its source at the head commit, for
   example with `gh api 'repos/<repo>/contents/<file>?ref=<headSha>'`. Find
   the code that the benchmark runs. Follow the calls from the benchmark
   function into the library code, as far as necessary to decide.
3. A regressed benchmark is **related** to the change when one of these is
   true:
   - The benchmark runs code that the pull request changes, directly or
     through calls, traits, generics, macros, or callbacks.
   - The change can change what the benchmark runs or measures: the
     benchmark, its input data or fixtures, a shared type or constant that
     the benchmark uses, a global allocator, or a static initializer.
   - The change can change the build of the benchmark: dependencies, lock
     files, features, compiler flags, build profiles, the toolchain, build
     scripts, or the benchmark workflow and its runner.
4. A regressed benchmark is **unrelated** when none of these is true. The
   changed code is not on the path of the benchmark, for example another
   module, another crate that the benchmark does not use, documentation,
   changesets, tests, or CI that does not build or run the benchmarks.
5. If you are not sure, the benchmark is related. Do not ignore a regression
   because it is small, or because CodSpeed warns about system calls or
   different hardware.

Use `--ignore-codspeed <number>=<key>` only when every regressed benchmark of
the pull request is unrelated. Record for each pull request your decision and
a short reason, for example "`palette/api.rs` is not called by the
Pixelmatch comparison". Do not ask the human to confirm the decision.

If the review of many pull requests needs a lot of context, you can give each
pull request to a subagent with the same instructions. The subagent only
reads and reports its decision. You give the options to the script.

## repair-my-prs

Run [$repair-pr](../repair-pr/SKILL.md) once on every open pull request of
the repository that the authenticated GitHub user (the human, `@me`) opened
and that has work for `$repair-pr`. Each repair runs in a subagent with the
model `claude-sonnet-5-5` of the `claudeAgent` provider. This task needs the
`repair-pr` skill installed next to this skill, and `manage-stacked-prs` for
stacks.

A pull request is a target when at least one of these is true:

- **conflict**: GitHub reports a merge conflict (`mergeStateStatus` is
  `DIRTY`).
- **review threads**: it has an unresolved, not outdated review thread with
  a comment from `chatgpt-codex-connector[bot]`, `cubic-dev-ai[bot]`,
  `@me`, or a repository maintainer (a user account with write, maintain, or
  admin permission, from GitHub's permission API).
- **failing checks**: a check run or commit status of the head commit
  failed.

These are the problems that `$repair-pr` repairs. Draft pull requests are
included. A pull request that is only behind its base, blocked by a required
review, or waiting for checks is not a target.

`scripts/find-repair-prs.mjs` finds the targets. It reads each pull request
with the `status` command of the `$repair-pr` helper, so that it uses the same
data as `$repair-pr`. Do not select targets in another way. The script only
reads, so the dry run and the normal run use the same command:

```sh
node <SKILL_DIR>/scripts/find-repair-prs.mjs
```

The script prints one JSON object:

- `repairPrSkill`: the absolute path of the `$repair-pr` `SKILL.md` that the
  briefs name.
- `pullRequests`: each open pull request of `@me`, with `target`, `reasons`
  (the problems), and `unknown` (data that GitHub did not report completely).
- `uncertain`: the pull requests that are not targets but have `unknown`
  data, for example a merge state that GitHub did not compute yet. Do not
  repair them in this run.
- `groups`: one item for each subagent. The layers of one stack (the base of
  one pull request is the head branch of another) are one group, so that one
  subagent repairs them in order from the lowest layer. Each group has
  `pullRequests` (the targets, in order), `stackLayers`, and `brief` (the
  complete task of the subagent).

Exit code 0 means that all queries succeeded. Exit code 2 means that a query
failed: show the error and stop this task. Do not report a partial result as
complete.

For a dry run, run only the script and report the targets. Otherwise, if
`groups` is empty, report that no pull request needs a repair. Else:

1. In T3 Code, call `orchestrator_capabilities` with `search:
   "claude-sonnet-5-5"`. If the `claudeAgent` provider does not offer
   `claude-sonnet-5-5`, stop this task and report it. Do not use another
   model, and do not repair the pull requests yourself.
2. Start one subagent for each group with `delegate_task`:
   - `task`: the group's `brief`, unchanged.
   - `target`: `{ "providerInstanceId": "claudeAgent", "model":
     "claude-sonnet-5-5" }`, with no other options.
   - `isolation: "worktree"`: each subagent checks out pull request branches,
     and `$repair-pr` needs a clean checkout of its own. Never run a repair
     in the human's checkout.
   - `mode: "async"`, `role: "implementation"`, a title like
     `Repair PR: <repo>#<n>` (for a stack, the lowest target), and a
     `clientRequestId` like `repair-my-prs-<repo>-<n>-<run date and time>`.

   Run at most four subagents at the same time. When one completes, start the
   next group. Record each `taskId`.
3. Outside T3 Code, in Claude Code, use the `Agent` tool with the brief as
   the prompt, `model: "sonnet"`, `isolation: "worktree"`, and a fresh
   context (not a fork). Use this only when the harness runs
   `claude-sonnet-5-5` for `sonnet`.
4. Do not poll. A completed subagent wakes you. If a delegation response is
   lost, retry with the same `clientRequestId`. If a subagent fails before it
   reports, start it again once with a new `clientRequestId`, and tell it
   that an earlier run may have pushed commits or resolved threads, so that
   `$repair-pr` starts from the current state. A second failure is reported.
5. Read each report. Check the claims that the report can show wrongly with
   `node <REPAIR_PR_DIR>/scripts/repair-pr.mjs status --pr <url> --json`
   once for each repaired pull request, where `<REPAIR_PR_DIR>` is the
   directory of `repairPrSkill`: the head SHA, and the remaining
   unresolved threads and conflict. Report a difference as it is.

Obey these limits:

- Repair only the pull requests in `groups`. Do not give a subagent a pull
  request of another author, even in the same stack.
- The subagents do the repairs. Do not change a pull request yourself, and do
  not merge, approve, or enable auto-merge.
- Do not post comments other than the ones that `$repair-pr` permits.
- Do not wait for the CI of the repair commits. The next run can repair a
  new failure.

## Report

Write the report in the language of the human's request. Name the
repository. For each task, give the result in a short form:

- merge-good-prs:
  - **Merged**: the linked pull requests, with their titles and merge commits.
    For a pull request that merged with ignored CodSpeed regressions, give
    the benchmarks and the reason that they are unrelated.
  - **Not merged**: the good pull requests that GitHub did not merge, with the
    reason from `merge.error`.
  - **Skipped**: a table of the other open pull requests, with the conditions
    that failed and their details. Group the pull requests that failed for
    the same reason, for example "checks are still running".
  - **CodSpeed regressions**: the pull requests in `codspeedReview` that you
    found related, with the related benchmarks and the reason. Also give each
    `ignoreCodspeed` with `ok` false.
  - For a dry run, list the good pull requests in place of **Merged**, and
    the pull requests that you would merge with `--ignore-codspeed`, with
    the reasons.
- repair-my-prs:
  - **Repaired**: the linked pull requests, with the repaired problems and
    their commits, the threads that were resolved, and the final head SHA.
  - **Not repaired**: the pull requests with blocked findings, out-of-scope
    or unclear failures, blockers, failed subagents, or uncertain writes,
    with the reason.
  - **Uncertain**: the pull requests in `uncertain`, with the `unknown`
    detail.
  - Do not list the pull requests that need no repair one by one. Give their
    number.
  - For a dry run, list the targets with their reasons in place of
    **Repaired**.

## Add a task

To add a task, add a row to the table in
[Select the tasks](#select-the-tasks) and a section with the same name. Describe the conditions, the commands, the
read-only mode, the limits, and the report of the task. Put a script that the
task uses in `scripts/`, and test its decisions in a `*.test.mjs` file next
to it. Update the `description` in the front matter, `agents/openai.yaml`,
and the row of this skill in the repository `README.md`.
