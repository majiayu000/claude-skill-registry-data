---
name: issue-to-plan
description: Challenge an issue in decision rounds to settle an implementation plan, update the issue if needed, and write a handoff.
argument-hint: "[issue-number-or-url]"
disable-model-invocation: true
---

## Workflow

1. **Inspect the issue.** Require a target issue number, URL, or local draft path (ask if missing), then inspect it with its comments, parent, sub-issues, and blocking dependencies.
2. **Settle the plan with `decide`.** Read and run [`decide`](../decide/SKILL.md) on the issue.
3. **Confirm issue updates and handoff.** If the issue needs updates, read and run [`issues`](../issues/SKILL.md) to preview the exact changes. Ask the user to confirm applying any approved issue updates and creating the handoff, and offer to run another `decide` pass on any remaining or missed parts.
4. **Update and hand off.** Apply approved issue updates if needed and, unless closed or deferred, run [`handoff`](../handoff/SKILL.md) with the self-contained plan and post the handoff link in chat.
