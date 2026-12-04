---
name: fast-run
description: "快跑 — split the goal into tasks that each own their files and name a verify command, then hand the graph to the fast-run dispatcher: it runs headless Claude Code, Codex and Kimi workers at once, each in its own worktree, checks every attempt itself, gates and merges each task as its own pull request, and keeps going after this chat ends"
when_to_use: "快跑, 快跑这个, 并行开发, 开最多的agent一起推进, 派worker并行做, fast run, fast-run this, run this build in parallel, fan out workers across claude codex kimi — NOT for TODO.md steps (use /batch-tasks), a goal-file loop (use /loop), coordinating sessions without starting any (use /tasks), or one read-only fan-out inside this session"
argument-hint: '[goal — default: the goal already stated in this conversation]'
user_invocable: true
---

# 快跑 (fast-run)

Run the workflow in `prompt.md`; read `references/planning.md` before cutting
tasks.

One word starts it. The lead reads the goal from the conversation, cuts the
work into tasks that touch different files, and starts `fast-run.py`. A daemon
outside the chat gives every ready task its own worktree and worker, judges
each attempt itself (commits, a clean tree, scope, the task's `verify`, the
repository gate) and lands each task as its own pull request. A failure becomes
the next attempt's brief, so nothing waits on a person unless a task says
`BLOCKED:`.

## What it does

1. Turns the goal into a plan: tasks, the files each owns, a verify command
   each, and the dependencies between them.
2. Validates the plan with `tasks.py`'s compiler and starts the dispatcher.
3. Watches the run while this session lasts and clears the blockers it can.

## Usage

Say 快跑 once the goal is in the conversation, or name it with the goal:
`/fast-run <goal>` in Claude Code, `$clade:fast-run <goal>` in Codex,
`/skill:fast-run <goal>` in Kimi Code.
