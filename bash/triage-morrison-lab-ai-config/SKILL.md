---
name: triage
description: "Triage backlog: P1/P2/P3 or close."
user-invocable: true
allowed-tools:
  - Bash
---

# triage

Run the backlog triage pass from
[`triage-backlog`](../../shared/workflow/triage-backlog.md): every open
issue ends the pass carrying exactly one of `P1`, `P2`, `P3`, or closed.

## When this fires

- "triage the backlog", "triage issues", "/triage".
- The weekly triage routine.
- `gi` / `gii` / `gip` step 2 finds more than a handful of unlabelled open
  issues, which means the weekly pass was missed.

## Procedure

Commands are annotated with their abstract operation token; in a session
without `gh`, resolve through [`tool-mappings.md`](../../tool-mappings.md).
The instrument itself needs `gh` to fetch and apply; without it, fetch the
open issues through the mapped list tool into a JSON file and pass
`--input`, then perform the plan's operations through the mapped issue
write tool.

### 1. Build the plan

```sh
python3 scripts/triage-backlog.py -R <owner>/<repo> --json > /tmp/triage-plan.json   # LIST_ISSUES
python3 scripts/triage-backlog.py -R <owner>/<repo>
```

The stderr summary reports `examined N open issues` and the per-bucket
counts.
`N` must equal the repo's open-issue count; a smaller number means the fetch
was truncated.

### 2. Read the P1 and close lists in full

Read every proposed `P1`, `not-planned`, and `duplicate` row.
The heuristic keys on title phrases, so a discussion about a deadlock can
land at P1 and a defect phrased as a question can land at P3.
Collect corrections as `--override N=P` arguments.
Skim P2 and P3 for the same two mistakes; reading them in full is not
required.

### 3. Apply

```sh
python3 scripts/triage-backlog.py -R <owner>/<repo> --override N=P ... --apply --dry-run
python3 scripts/triage-backlog.py -R <owner>/<repo> --override N=P ... --apply   # LABEL_ISSUE, CLOSE_ISSUE
```

Adding a label the repo lacks creates it with GitHub's default colour.

A run that nobody reviews first, such as a scheduled one, adds `--labels-only`:
it applies the priority labels and leaves every proposed close for this attended pass.
Add `--ceiling N` to any run to print the open count against the backlog's ceiling.

### 4. Plan the worktree and branch sweep

For each repository this pass triaged that has a local checkout,
first take [`clean-git`](../clean-git/SKILL.md)'s pre-prune snapshot of the
remote-tracking refs, as that skill requires.
Then run `clean-git` up to its confirmation gate and stop there
(ai-config#3517).
The snapshot comes first because that run is not mutation-free: its classify
steps run `git fetch --prune` and `git worktree prune`.
Skip a repository with no local checkout, and every repository in a run that
nobody reviews first, and say which were skipped.
[`post-merge`](../post-merge/SKILL.md) removes a merged PR's own worktree;
this weekly plan catches the ones a session left behind, and the branches
that went stale with them.
Remove a worktree or branch only when the user confirms that plan, through
`clean-git`'s own confirmation step.

### 5. Report

Post nothing to the tracker beyond the closes' own comments.
In chat, give the bucket counts, the examined count, every issue closed with
its one-line reason, and the P1 list, each number linked.
Add the sweep plan's counts of dead worktrees and dead branches, the path of
each pre-prune snapshot, and the repositories skipped.

## Checklist

Do-Confirm, at the moment the `--apply` command is about to run:

1. Examined count equals the open-issue count.
2. Every P1 row was read, and each is a live block, not a discussion.
3. Every close row was read, and each is a junk title, an aphorism, or a
   duplicate of an older open issue.
4. Anything unlikely-but-actionable is P3, not closed.
5. The dry run printed the command set, and its count matches expectations.

Do-Confirm, at the moment the step 4 sweep plan is reported:

1. Each planned repository's pre-prune snapshot was taken before its prune
   steps ran, and its path is in the report.
2. Before the user confirmed, nothing ran but `clean-git`'s own pre-gate
   prunes: no worktree was removed and no branch was deleted.

## New asks

An issue the user hands an agent goes through intake on arrival, before work is spawned for it, per [`triage-new-asks`](../../shared/workflow/triage-new-asks.md):

1. check the concern is accurate against its live source, and answer a mistaken one with the evidence;
2. draft each real concern as its own issue, after an all-state search, have an `adversarial-reviewer` subagent check the draft against the user's words (captures the ask, accurate, right scope), then file it;
3. triage each issue against the open issues and PRs, live threads and project memory: fold it into the work that owns it, or state in one line whether it duplicates, extends, conflicts with, blocks or is blocked by existing work, with a priority;
4. keep working in priority order: the new issue preempts work in progress only if it is `P1`, and it never preempts work of the same priority.

Acknowledge first.
Ask the user only about an ambiguity that would file a different issue, on one card with a recommendation, and file on the recommended reading meanwhile.
In a project with a coordinator, a standing intake thread runs this pass and never runs a long job, and execution threads take only filed issues.
A thread start or new work for a thread carries the `Intake:` line that [`require-intake-line.py`](../../hooks/require-intake-line.py) checks;
the coordinator forwards a raw ask to the intake thread with `Intake: to intake -- <the ask>`.
