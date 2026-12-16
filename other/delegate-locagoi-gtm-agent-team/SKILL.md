---
name: delegate
description: 'Break a goal into tasks and write them to the board: per task an owner, result format, deadline, reviewer, limits. Use after set-goal.'
---

# Delegate

> First `brain-read` (context). Last `brain-write` (result with source).

## Steps
1. Break the goal into subtasks that one agent can each complete alone.
2. For each subtask, one file `ops/tasks/<datum>-<kurzname>.md` based on `ops/tasks/VORLAGE.md`.
3. For each task, one row on `ops/board.md`, status `neu`.
4. Enter the reviewer. Never the agent itself. For anything that goes live: `kontrolle-review`.
5. Enter dependencies ("starts after ..."). The next agent pulls the task itself as soon as the previous one is `fertig`.
6. Put limits into every task: what is not sent, bought or deleted.

## Rules
- At most three to four tasks in progress at the same time.
- A task without a result format and a deadline is not a task.
- What lies within the mandate is not asked back.
