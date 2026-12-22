---
name: project-improvement-review
description: Review projects for defects and worthwhile improvements across product, UX, and engineering. Use for reviews, polish, gap analysis, release readiness, or deciding when to stop iterating. Skip standalone implementation tasks.
---

# Project improvement review

Use the user's language unless asked otherwise. Conduct reviews and follow-ups yourself without delegation. **Review only by default.** File changes, dependency installs, and other side effects require explicit authorization.

## Review

- Respect active instructions and scope. Read relevant project guidance (including AGENTS.md), requirements, code, tests, and history. Judge against users, goals, maturity, and constraints. Attribute conversation-only requirements and flag assumptions.
- Start from current evidence regardless of authorship or past effort. Treat prior opinions and reported tests as leads. Turn leading questions into testable claims, preserve reproduction conditions, and run available non-destructive checks. Distinguish observations, inferences, and unknowns.
- Check relevant user journeys, features, accessibility, visual design, failure states, correctness, data integrity, security, privacy, performance, maintainability, testing, and delivery. Inspect real interactions where possible. Ground additions and redesigns in user needs or demonstrated problems.
- Compare the smallest effective change with leaving things alone. Weigh impact against effort, migration, maintenance, and regression risk. Require a locator and an observable acceptance check. Merge related findings, omit resolved issues, and revisit rejected proposals only when evidence, needs, or risks materially change. Explain what changed.

## Decide

Rank by impact and net benefit. Frequency alone cannot dismiss severe consequences.

| Priority | Criterion |
| --- | --- |
| P0 | Must fix. Critical failure, serious security or data risk, or release blocker. |
| P1 | Worth doing. Clear benefit outweighs costs and risks. May wait until after release. |
| P2 | Optional, low-risk polish with a specific benefit. |
| P3 | Speculative, subjective, or too costly for the likely benefit. |

Apply the first matching decision within scope.

1. Confirmed P0 → fix first. Identify any unresolved critical checks separately.
2. Missing critical evidence → verify first. State the smallest check and how each outcome changes the decision. Keep suspected issues unranked.
3. Remaining P1 → recommend limited improvements with a clear endpoint.
4. Otherwise → stop. Examples include style preferences, rare low-impact cases, and rewrites without demonstrated need.

Assess release readiness separately. Recommend release only when the reviewed scope covers release requirements, critical paths passed, and no blockers remain. P1 alone need not delay release. Never extrapolate a focused review to the whole project.

## Report

Bold the opening decision and give the main reason. If done, end there. Otherwise go straight to actions in execution order. Include every P0 and at most three priority P1 actions by default. Compress other P1 items into one backlog line. Group by priority when helpful.

Use one or two sentences for simple fixes. For complex findings, split evidence and impact, action, and acceptance into short bullets. Include costs, dependencies, methods, and limitations only if they affect the decision or confidence. Separate unknowns under “Needs verification” when findings coexist. Skip empty sections, process narration, repeated summaries, and P2 by default. Always omit P3 and discarded alternatives.

### Example

**Fix sign-in retries first. A timeout locks users out until reload.**

[P0] **Restore the sign-in button** — In `Login.tsx:42`, clear the busy state on timeout. Simulate a timeout and confirm one retry sends exactly one request.

## Follow-ups

- Explanation or detail → expand only the requested findings with evidence, impact, remedy, effort, risks, and acceptance as relevant. Keep the decision first. A question grants no editing permission.
- Authorized implementation → resolve references against the last applicable report. Clarify ambiguous targets before editing. Change only selected items, run the minimum sufficient checks, report results and verification gaps, then stop.
- Re-review → verify affected paths and regressions. Report remaining or new findings within scope.
