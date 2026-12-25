---
name: build-spec
disable-model-invocation: true
description: 'Build one tasked spec on its own local branch with a Ralph loop: one fresh agent per task builds it test-first, runs the gate, gets one read-only review, commits, and starts the next. No runner, no PR, no push.'
---

# build-spec

A **Ralph loop** over one spec. Each **iteration** is a fresh agent that does ONE task completely: pick the next ready task, build it, run the gate, get one review, fix, commit on the spec branch, then start the next iteration. No iteration remembers another; all state is on disk (the branch and `work/tasks/{ready,done}/`). Nobody conducts: whoever starts the loop (you, or a higher-level agent) only launches the first iteration and hears back when the spec is done or a task is parked.

The **spec branch** is the point: tasks change behaviour on that branch only, so `main` keeps its behaviour until the whole spec is done and someone decides to merge it. Merging is outside this loop.

## Start the loop

1. **Check the preconditions:**
   - The repo is on the `work/` contract (`work/protocol/` exists) and the spec is tasked: its tasks are committed on `main` in `work/tasks/ready/` (each with `spec: <spec-slug>`).
   - The gate is known: the `## Gate` section of `CONTEXT.md` (older repos: `verify` / `prepare` in `dorfl.json`). No gate, no loop: add it first.
   - The main checkout's `git status` is clean.
2. **Create the spec branch and its worktree**, off local `main`:

   ```sh
   git worktree add ~/dev/worktrees/<repo>/<spec-slug> -b <spec-slug> main
   ```

   Resuming a spec whose branch exists: reuse the worktree (or `git worktree add ~/dev/worktrees/<repo>/<spec-slug> <spec-slug>`).

3. **Fill the prompts.** Copy [`iteration-prompt.md`](iteration-prompt.md) to `~/dev/worktrees/<repo>/<spec-slug>.prompt.md` and [`review-prompt.md`](review-prompt.md) to `~/dev/worktrees/<repo>/<spec-slug>.review-prompt.md` (beside the worktree, outside the repo, so they are never committed). In the iteration prompt, replace every placeholder:

   | Placeholder | Value |
   | --- | --- |
   | `{{SPEC}}` | the spec slug, which is also the branch name |
   | `{{WORKTREE}}` | the worktree path from step 2 |
   | `{{REPO}}` | the main checkout's path |
   | `{{PROMPT_FILE}}` | the filled iteration prompt's own path |
   | `{{REVIEW_PROMPT_FILE}}` | the review prompt's path |
   | `{{ROLE}}` | the shipmates role prefix of the iterations: `<repo>/build-spec/<spec-slug>` |
   | `{{LAUNCHER}}` | who hears the end and the parks: a shipmates role ("the session `<role>`, with session_tell") or "the human, through assistant_notify" or, by hand, "the human, in your final reply" |
   | `{{EXTRA}}` | anything every iteration must know that the repo's `AGENTS.md` does not already say, else empty |

4. **Launch iteration 1** in the worktree, with the filled prompt as its first message:
   - **Session spawning available** (shipmates `session_spawn`): spawn it with `folder` = the worktree and role `<repo>/build-spec/<spec-slug>/<n>` (`<n>` = the number of commits on the branch since `main`, 0 on a fresh branch). Each iteration spawns the next the same way.
   - **No spawning** (a human running the loop by hand): open a new agent session in the worktree and paste the filled prompt. When it ends with "next iteration", open another session and paste the same prompt again. Repeat until it reports the spec done.
5. **Wait.** The loop reports to the launcher only when the spec is done, or when a task is parked. Progress is `git log <spec-slug>` and `ls work/tasks/done/` in the worktree.

## When the loop ends

The last iteration finds no buildable task of the spec and reports one of:

- **Spec done:** every task of the spec is in `work/tasks/done/` (or `cancelled/`) on the spec branch.
- **Stuck:** the remaining tasks are parked (`needsAnswers: true` with a `work/questions/task-<slug>.md`), or blocked by parked ones. Answer the questions on the spec branch (edit the task body, clear the flag, commit), then relaunch the loop (step 4).

Merging the spec branch into `main` is a separate decision, made by you or by a higher-level agent that runs several spec loops (one per spec, in parallel worktrees) and merges each when it sees fit. `git merge --no-ff <spec-slug>` keeps one merge commit per spec, so a whole spec reverts as one. Nothing in this loop pushes.

## Why the iteration owns its commit

The runner protocol (`work/protocol/CLAIM-PROTOCOL.md`) forbids its builders any git, because the runner owns claims, locks and landing on `main`. Here there is no runner, no lock and no `main` landing: the iteration is the only writer on a local branch nobody else builds on, so it commits its own task. Pushing, switching branches and touching `main` stay out of its reach.

## Relationship to the other skills

- **`to-spec` / `to-task`** produce what this loop consumes; their output is reviewed and committed on `main` before the loop starts.
- **`review`** is the discipline each iteration's reviewer applies (`work/protocol/REVIEW-PROTOCOL.md`).
- **`one-shot`** goes from a goal to tasked specs unattended, then builds each spec with this loop.
- **`drive-tasks`** is the conductor for repos that use the dorfl runner (claim locks, isolated jobs, PRs). Use it when you want dorfl's machinery; use `build-spec` when you want none.
