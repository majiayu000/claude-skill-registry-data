---
name: work-on-ticket
description: End-to-end ClickUp ticket execution workflow. Use when Codex is asked to work on, take, implement, or complete a ClickUp ticket/task through planning, implementation, testing, PR creation, CI repair, human review request, ClickUp status/comment updates, and PR merge watching.
---

# Work On Ticket

## Overview

Use this skill as the orchestrator for taking one ClickUp ticket from "not started" to "ready for human review". The orchestrator owns ticket/PR writes, maintains shared memory, delegates planning/implementation/testing to subagents, and posts progress comments to ClickUp.

Treat an explicit request like "work on this ticket" with a ClickUp task ID or URL as authorization to update that ClickUp task, create/update a branch and PR for the task, request review from `human-reviewers`, and set the task to review status. Do not merge the PR, approve the PR, dismiss human reviews, delete branches, or change repo settings unless the user explicitly asks.

## Required Tooling

Discover tools before using them when they are not already available:
- Use ClickUp tools for task lookup, task status updates, and task comments.
- Use multi-agent tools for the planner, implementer, and tester agents.
- Use GitHub tools or `gh` for PR creation, reviewer requests, PR comments, review threads, and CI state.
- Use `automation_update` for five-minute PR watch heartbeats after the main implementation turn.
- Use repository-local commands and obey all `AGENTS.md`, README, and package-script validation requirements.

Prefer connector tools for ClickUp writes:
- `clickup_get_task` or equivalent to resolve the task.
- `clickup_update_task` to set status.
- `clickup_create_task_comment` for every progress event.

Prefer connector tools for GitHub writes when available:
- Create/open the PR using the GitHub app, `github:yeet`, or `gh pr create` as fits the repo.
- Request `team_reviewers: ["human-reviewers"]` with the GitHub reviewer request tool when available.
- Inspect checks with GitHub tools or `gh pr checks`.

## Shared Memory

Maintain a compact shared memory block in the main thread and pass the current version into every subagent prompt and automation heartbeat:

```text
Shared memory:
- ticket: <ClickUp task id/url/title/status>
- repo: <owner/name or local path>
- branch: <branch name>
- pr: <url/number or none>
- plan: <current implementation plan summary>
- attempts: implementation=<n>, testing=<n>, ci=<n>
- current state: <planning | implementation | testing | pr-open | ci | review | watching | blocked | merged>
- last result: <latest command/check/comment result>
- blockers: <none or explicit blocker>
```

Update this memory after every major event. If an automation heartbeat is created, include the latest shared memory and exact next check to perform in the heartbeat prompt.

## Workflow

### 1. Resolve and claim the ticket

1. Resolve the ClickUp task from the user-provided URL, task ID, or custom ID. If no task can be resolved, ask for the ticket link/ID.
2. Read the task title, description, comments, subtasks, status, assignees, linked branches/PRs, and any acceptance criteria.
3. Set the task status to the list's in-progress status. Prefer exact existing labels when known; otherwise try `IN PROGRESS`.
4. Add a ClickUp comment:

```text
Working on this now. I will post progress here for planning, implementation, testing, PR, CI, and review.
```

5. Initialize shared memory.

### 2. Plan with a planner agent

Spawn one planner subagent. Give it the ClickUp task context, relevant repo path, and shared memory. Ask for:
- concise understanding of the ticket
- files/modules likely involved
- implementation plan
- validation plan
- risks, unclear requirements, and any suggested branch name

The planner should not edit files. When the plan returns, update shared memory and post a ClickUp comment starting with:

```text
Planning complete:
```

Include the short plan and intended validation. If the planner identifies a blocking ambiguity that cannot be resolved from repo/ticket context, comment the blocker and ask the user instead of guessing.

### 3. Implement and test, max 3 cycles

Run at most 3 implementation/testing cycles. Stop early when tests pass and the implementation is ready for PR.

For each cycle `N`:
1. Spawn or reuse one implementer agent. Give it shared memory, the planner plan, current failing tests if any, and clear ownership. Tell it:
   - edit the code directly in its workspace
   - avoid unrelated refactors
   - preserve user changes and other agents' changes
   - list changed files and important decisions in its final response
2. After implementation returns, integrate/review the changes locally. Update shared memory and post a ClickUp comment starting with:

```text
Implementation N complete:
```

3. Spawn or reuse one tester agent. Give it shared memory, changed files, expected behavior, and repo validation requirements. Ask it to run targeted tests first, then required local validation for the touched area. It may fix only test harness or clearly test-owned issues; code behavior fixes should go back to the implementer.
4. Update shared memory and post a ClickUp comment starting with:

```text
Testing N complete:
```

Include commands run and pass/fail status.

If tests fail:
- Post a ClickUp comment starting with `Test failed after cycle N:`.
- Feed the failure output and tester analysis back to the implementer for the next cycle.
- After 3 failed cycles, stop, post a `Blocked:` ClickUp comment with the remaining failures, and ask the user for direction.

If tests pass:
- Post a ClickUp comment starting with `Tests passed:`.
- Continue to PR creation.

### 4. Open the PR

Before creating the PR:
- Run the repository's required pre-PR validation sequence.
- For this Hosanna Transpiler repo, follow `AGENTS.md`: `npm run lint`, `npm run type-check`, `npm run build`, and `npm run test:sanity`; for compiler/source-map/codegen/diagnostic/runtime-emission changes, also validate the `../hosanna-ui` consumer path before committing, pushing, or opening the PR.

Create a semantic branch name from the ticket ID and title. Do not use automatic agent prefixes unless the repo explicitly requires them.

Create the PR with:
- title tied to the ticket
- body containing ticket link, plan summary, implementation summary, tests run, and risks
- draft/ready state according to repo conventions and validation confidence

Post a ClickUp comment starting with:

```text
PR opened:
```

Include the PR URL and validation summary.

### 5. Wait for CI and fix failures

Watch PR checks until CI reaches a terminal state.

If CI passes:
- Post a ClickUp comment starting with `CI passed:`.
- Continue to review request.

If CI fails:
- Post a ClickUp comment starting with `CI failed:`.
- Inspect failing jobs/logs/annotations.
- Use a bounded CI fix loop, default max 3 CI fix attempts unless the user specified another limit.
- Run local reproduction/validation for each fix, push updates, and re-check CI.
- Comment `CI fix N pushed:` after each pushed fix.
- If the failure is external/flaky/infrastructure-only or still failing after the max attempts, post a `Blocked:` ClickUp comment and ask the user.

Do not claim CI is fixed until GitHub reports the relevant checks passing or no longer failing.

### 6. Request review and mark Review

After CI passes:
1. Request review from the GitHub team slug `human-reviewers`. If the team request fails, try to identify the correct team from repo context; otherwise ask the user and comment the blocker.
2. Set the ClickUp task status to the review status. Prefer exact existing labels when known; otherwise try `REVIEW`.
3. Post a ClickUp comment:

```text
Ready for review: CI passed, review requested from human-reviewers, and this ticket is now in REVIEW.
```

### 7. Watch human review every 5 minutes

Create a heartbeat automation with `automation_update` to check the PR every 5 minutes. Use a prompt that includes shared memory and tells the future run to:
- inspect PR review comments, review state, and CI
- fix actionable human comments using the same bounded implementation/testing loop when authorized by the original ticket workflow
- post ClickUp comments for review comments found, fixes pushed, CI changes, and merge state
- keep the ClickUp task in review while the PR is open
- stop watching when the PR is merged by a human

Use a five-minute RRULE such as `FREQ=MINUTELY;INTERVAL=5` for a thread heartbeat. Prefer a heartbeat attached to the current thread, not a separate cron, unless the user asks for a standalone automation.

When the PR is merged:
- Post a ClickUp comment starting with `Merged:`.
- Delete or pause the heartbeat automation so the watcher stops.
- Do not change the ticket to done unless the user or ClickUp workflow explicitly says to do so.

## Comment Discipline

The orchestrator must add a ClickUp comment for each major event:
- initial claim
- planning complete
- implementation cycle complete
- testing cycle complete
- test failed or tests passed
- PR opened
- CI failed, CI fix pushed, or CI passed
- review requested and task moved to review
- human review comments found or addressed
- PR merged or workflow blocked

Keep comments concise and factual. Include links and command names where useful. Avoid dumping long logs into ClickUp; summarize and offer the local/CI command or job name.

## Stop Conditions

Stop and ask the user when:
- the ClickUp ticket cannot be found or updated
- required repo context is missing
- planning reveals ambiguous product behavior that would be risky to guess
- implementation/testing fails after 3 cycles
- CI repair fails after the configured max attempts
- GitHub or ClickUp permissions block required writes
- human review requests a product decision rather than a mechanical fix

Never silently continue without updating ClickUp when the workflow becomes blocked.
