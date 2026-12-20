---
name: scope-review
description: Use after framing and before planning to challenge what a change includes, cut what the outcome does not need, and record the non-goals. Use when a request has grown, bundles several changes, or invites speculative extras.
metadata:
  id: engineering.scope-review
  title: Scope Review
  version: 1.0.0
  status: stable
  summary: Challenge a framed task's scope against its outcome, cut unneeded work, and record non-goals before any plan is written.
  domains: engineering
  capabilities: scope-control, prioritization, requirements-analysis
  skill_type: procedure
  keywords: scope review, scope creep, non-goals, cut scope, smallest change, minimum change, out of scope, descope, bundle of changes
  inputs: task-contract, acceptance-criteria
  outputs: reviewed-scope, non-goals, deferred-items
  risk.level: low
  risk.confirmation: never
  compatible_harnesses: generic, claude-code, codex, cursor
  related_skills: _core.task-framing, engineering.implementation-planning
  upholds: D36, D37
  quality.maturity: production
  quality.test_status: scenario-tested
---
# Scope Review

A framed task can still be too big. Scope review asks, item by item, whether each part of the change is needed for the outcome the user named.

## When to Use

Use for standard and high-assurance work after the task contract exists. Skip it for lightweight work. Use it again whenever someone proposes "while we are here" additions.

## Inputs

- The task contract: outcome, constraints, acceptance criteria.
- The list of changes someone proposes to make.

## Procedure

1. Write each proposed change as one line.
2. For each line, name the acceptance criterion it serves. A line that serves none is a candidate to cut.
3. Mark each remaining line as required, enabling (needed by a required line) or optional.
4. Cut optional lines unless the user asked for them by name. Move them to a deferred list with one sentence each.
5. Look for hidden extras: new dependencies, refactors of untouched code, renamed public interfaces, config changes. Each needs its own justification.
6. Write the non-goals: what this change will not do, in the user's terms.
7. Show the reviewed scope and the deferred list to the user when anything they asked for was deferred.

## Decision Points

- **A required line is large and risky**: split it into a separate task with its own assessment rather than shrinking it silently.
- **The user asked for an optional item**: keep it, but list it separately so its cost is visible.
- **Two lines conflict**: escalate the conflict; do not choose for the user.

## Verification

- Every line in the reviewed scope names the acceptance criterion it serves.
- The deferred list and the non-goals are written down where the plan can cite them.
- No new dependency, public rename or unrelated refactor remains without a written reason.
- The user has seen any deferral of something they asked for.

## Safety and Boundaries

Scope review removes work; it never removes a safety control, a test or a review step to make the task smaller. Do not defer a fix the user asked for without telling them.
