---
name: manage-project-tasks-select
description: >
  Delta of manage-project-tasks for queue-first task selection, explicit
  promotion into the current milestone, and read-back verified claiming.
metadata:
  author: Literate AI maintainers <literate-ai-maintainers@users.noreply.github.com>
---

# Select and claim a project task

Inherits `skills/agent/manage-project-tasks/SKILL.md`.

1. Inspect the active queue before scanning general backlog or starting new work:
   - `litai task queue --actor <actor-id>`
   - Resume your own `in_progress` task first unless redirected by the user.
2. When no task is claimed for you, inspect `ready_unclaimed` tasks for the
   configured current milestone. Use `litai task backlog` only when explicit
   triage or promotion is requested, and `litai task promote WORK_ID` to admit a
   roadmap item into the current milestone as `unclaimed`.
3. Claim before changing code or running task work:
   - `litai task claim WORK_ID --actor <actor-id> [--use-tracker]`
   - Record the returned `claim_token`, `generation`, and `claim_generation`.
   - Re-verify before expensive mutations or handoffs with
     `litai task verify-claim WORK_ID --actor <actor-id> --claim-token <token>`.
4. On `task.claim_conflict`, stand down immediately, do no task work, and select
   another unclaimed task from `litai task queue`.
