---
name: reconcile-epic
description: Reconcile an in-progress GitHub epic against its linked issues and pull requests, review open PRs, and update progress for maintainers. Use for /reconcile-epic or when asked to refresh a partially delivered epic and review its remaining work.
license: MIT
metadata:
  author: ArnavBallinCode
---

# Reconcile an epic

Use the epic URL or number to scope the work. Read the actual delivery state, review each open PR, and bring the epic, child issues, and relevant open PRs up to date. Honor report-only requests by keeping all findings in the conversation. Publish only the updates or reviews the user authorized. Treat merge, close, reopen, code changes, and review-thread resolution as separate actions.

## Map the work

1. Read the epic's goal, acceptance criteria, and delivery order. Follow native sub-issues, issue dependencies, and explicit references in bodies and timelines. Include each PR linked to the epic or a child, including fork and stacked PRs. Follow intermediate stack targets when needed to understand delivery. Use repository-qualified issue and PR numbers. Flag uncertain relationships and avoid treating unrelated mentions as tracked work.
2. For every child, record issue state, scope, dependencies, and associated PRs. For every PR, record its state, merge destination, base and head, checks, and review status. Read review conversations and note unresolved findings. Follow pagination. When access is missing, identify the gap and leave its status unverified.
3. Trace merged changes to the intended delivery branch. A PR merged into an intermediate branch may still need another merge before delivery. An issue marked closed may be deferred or closed without implementation. Classify each child from the evidence as delivered, integrated pending delivery, in review, needs changes, blocked, or not started. Explain postponed work and closed unmerged PRs explicitly. Use the epic's acceptance criteria to identify remaining work and the next dependency to unblock.

## Review the open PRs

- Read the change at its current head against its actual base. For stacked PRs, review the incremental diff and check that the dependency still fits. Compare the behavior to the child issue and epic criteria. Trace affected callers, test paths, and relevant failure cases. Record what you verified and what you could not run.
- Separate actionable code findings from missing checks, draft status, merge conflicts, and dependency gates. A review-ready diff can still have a merge blocker. Give a verdict for every open PR: ready, changes needed, or waiting with the reason. A PR with unverified material behavior stays waiting.
- Put new actionable feedback on the relevant changed lines where possible. Explain the scenario, actual behavior, impact, and expected result. Consolidate findings into a review and reference existing threads instead of repeating them. Use [leaving-pr-comments](../leaving-pr-comments/SKILL.md) for review wording and attribution, including `no attribution` and `no-att` when requested.
- Before publishing, check that the head still matches the reviewed commit. Review changed code again if it moved. When authorized to submit a review, request changes for verified blockers or material defects. Approve a verified, review-ready PR when GitHub and the repository permit it. Use a comment or report when a formal verdict is unavailable, including for your own PR. Keep verdicts attached to the correct head and preserve other reviewers' decisions.

## Update the records

Write issue updates and review summaries using ASD-STE100 principles. Use short active sentences, one idea per sentence, and one term per meaning. Define acronyms at first use. Give readers the result, the evidence link, and the next action in that order.

- **Child issues** — Record what is complete, what remains, the PR links, and the next action or blocker. Preserve the goal, scope, and acceptance criteria. Update an existing progress section when present. Use a concise comment when you lack permission to edit the body or the repo tracks updates in comments.
- **PRs** — Use the review as the update for an open PR when it covers the relevant status. Repair missing issue references where authorized and useful. Record merged and closed PR outcomes in the issue summaries. Add a PR update only when it contributes information there.
- **Epic** — Update the progress section in place. Preserve the agreed design and scope. Give a short summary of what reached the intended branch, then list each child with its current status, PR links, and next action. State the remaining merge or delivery order and the most important blocker. Derive any progress count from the verified child states.

For an orchestrated phased goal, also compare `arnstack status --compact` with GitHub. Report a merged phase PR that the run has not recorded as shipped, and the next phase that is ready.

Use the host's issue and PR tools when available. Before editing an issue body, read its latest version and preserve changes outside the progress section. When rerun, compare the current status and review head with the last published update. Skip unchanged records and avoid duplicate comments or reviews. Check what succeeded before retrying a failed write.

Read back the updates and review states. Report the epic link, delivered work, remaining work, PR verdicts, the next action, and any updates you could not publish or verify.
