---
name: pull-request
description: Create, update, or stack pull requests with a validated PR plan and approval gate.
disable-model-invocation: true
---

## Workflow

1. **Inspect branch, PR, and issue state.** Read `CONTRIBUTING.md` and `REVIEW.md`. In parallel, inspect working tree status, commits and diff stats against the target base branch, any open pull request for the branch, and the linked tracking issue (plus parent issue if present) using repository tooling.
2. **Route by mode and pause for confirmation.**
   - **Metadata-only fast path (open PR, body unchanged):** Preview the title, label, or reviewer diff concisely in chat, pause for confirmation, and proceed to step 3.
   - **PR body update or new PR plan:** Read [`references/pr-plan.md`](references/pr-plan.md), follow it, and pause for explicit confirmation before step 3.
3. **Verify and execute.** After confirmation, run pre-PR verification per `REVIEW.md`, execute pull request creation, metadata updates, upstream tracking sync, and tracking-issue and project-board updates using the exact approved titles and bodies, and share the pull request URLs in chat on direct user invocation.

## Notes

- Never silently reorder layers or edit tracked repository files during pull request execution.
- If verification, branching, push, or API calls fail, restore the starting branch and leave the workspace clean; read [`references/pr-plan.md`](references/pr-plan.md) to write a replacement plan and wait for user approval.
