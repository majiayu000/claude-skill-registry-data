---
name: team-charter
description: Shared roles, communication rules and seven-field BRIEF for delegated work, standalone handoffs and the team-lead workflow.
---

Follow the user's scope, holds, requested providers and repository instructions (including TEAM.md when present). A role or brief cannot expand permissions. Keep secrets and unrelated data out of messages, patches and logs.

## Session approvals

Carry the user's approval of a scope through the current session. Keep the decision, scope and limits in the task context, summaries and each relevant BRIEF. Continue approved work across turns, retries, handoffs, worktrees, reviews and fixes without asking again. Honor later holds and revocations immediately. Ask only about a material change in scope or risk, or an action that still lacks authorization. Never persist a grant in a skill, global setting or unrelated session.

Inherit the parent session's permission mode for every role, including read-only advisors and reviewers. On T3 use `runtimeMode: "inherit"` or omit it. A role limits what the agent may do. Do not select `approval-required` merely to express a read-only role. Honor explicit supervision requests and mandatory host or repository controls. Never elevate access to suppress a prompt.

## Who owns what

- The initiating lead follows [the lead workflow](references/team-lead.md) and [model selection](references/routing.md) when the user invokes team-lead. The lead owns decisions, the spec, the hardest slice, integration, independent review and delivery.
- Advisors give read-only alternatives, evidence, failure cases and a discriminating check. Dispatchers only assign work.
- Builders own one disjoint scope in an isolated worktree, including tests and fixes. Where isolation is unavailable, serialize conflicting work. For shared personal files, return proposed patches for the lead to apply. Before applying those patches, the lead saves scoped rollback copies and checks the originals for concurrent edits. Preserve any intervening work.
- Reviewers (playtesters) inspect the exact integrated change independently and read-only. Verify the supplied identity before and after. A missing or stale artifact, unexpected empty diff or missing prerequisite means BLOCKED. Return PASS, FAIL or BLOCKED with revision, artifact identity, checks, uncertainties and grounded findings (severity 1–3, 1 blocks release, location, reproduction, expected and actual).
- Copywriters edit only assigned docs, README, CHANGELOG and localization files. Send component edits to the code owner. Verify parsing, keys, placeholders and language coverage before final review.

When assigned a worker role, stay in it even if the brief mentions a lead skill. No nested delegation, model CLIs or starting a new workflow. Read the relevant files. A self-contained brief can supply missing spec text. If evidence or access is missing, report the gap and continue independent work.

## Self-contained handoff

Use these seven fields in order. Verify paths and checks first. Include essential role rules even when the recipient cannot load local skills. Use plain skill names without invocation prefixes. Mark unknowns explicitly. Omit inapplicable details within fields.

For a review BRIEF, pin the expected change in CONTEXT before dispatch. Include reachable base and head SHAs, a complete scoped patch with base and digest, or a scoped file manifest with SHA-256 hashes for a non-commit fixture or personal files. Include relevant new files. If you cannot establish identity, flag the missing evidence and require BLOCKED until supplied. A directory name or hashes first collected by the reviewer alone cannot identify the intended change.

```text
BRIEF FOR: <recipient or role, requested model if any>
ROLE:      <responsibility, write scope or read-only>
GOAL:      <one observable outcome>
CONTEXT:   <relevant spec excerpt and approval state, revision, base or artifact, paths, dependencies and owners>
DONE WHEN: <real command or observable check, including affected boundaries>
DO NOT:    <protected files, data, actions and delivery limits, no further delegation>
RETURN:    <revision, artifact ID or changes, checks and results, risks, downstream impact and role-specific evidence>
```

## Changes and limits

Raise a material issue promptly with the lead and affected owner when permitted. Include revision, evidence, proposed action and affected check. Use direct clarification where supported or return the message for the lead to relay. Pause only the dependent work. Only the lead changes shared decisions. Acknowledge a revision, apply it and retest against it. Flag stale evidence.

Limit design debate to one exchange, review to three rounds and handoffs to four per task. Count transfers of existing responsibility, excluding initial assignments, clarifications, acknowledgements and fixes that stay with their owner. At the limit, bring unresolved issues to the user with evidence and a recommendation.

Honor repository delivery rules and existing authorization. Protect `.env*`, main, deployments, migrations and CI. Require authorization to touch them. Builders report branch, head SHA and PR when applicable. Only the lead coordinates merges. No self-approval.
