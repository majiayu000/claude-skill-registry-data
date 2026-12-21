---
name: stabilization-review
description: Decide whether to continue feature work, pause or stop. Assess review capacity and choose review depth for large changes that mix handwritten and generated code.
---

# Stabilization review

## Purpose

Decide whether the next increment can safely build on the current one. Define the specific evidence that would change the decision.

## When to use

Use this after a substantial increment, when several agents have changed related components or when successive improvements keep reopening the same feature. For a single disputed assertion, audit that test directly.

## Required context

Follow the client's precedence rules for project instructions and local overrides. Check root and scoped `AGENTS.md` or `AGENTS.MD`, the relevant `S.md` and CI for required checks. Match acceptance criteria in `md_specs/` to runs in `md_protocols/` and findings in `md_reviews/`, or their project equivalents. Identify the previous working scenario, candidate revision, local changes and next proposed increment.

## When to ask before acting

If the release candidate, required checks or acceptable failure threshold remain unclear after inspecting records, ask before declaring readiness. For example, “CI tested the commit, but staging contains an additional patch. Which build is the candidate?” Continue checking evidence common to both. Keep the affected decision open until the target is clear.

## Procedure

1. Match each requirement to evidence from the candidate. Confirm the deployed version before using staging results. Inventory the full diff against the base, including deletions, staged, unstaged and untracked files.
2. Read manual changes, including configuration, dependencies and tests. Choose depth by consequences and reversibility. Check correctness, architecture, duplication, test quality, performance, compatibility and maintenance where relevant.
3. For generated output, pin inputs, templates, settings and generator version. Regenerate in a clean disposable copy when safe. Compare the entire output tree, including missing and extra files. Investigate every unexplained difference. Check template changes across consumers. Sample generated files only after reproduction and independent behavior checks. Treat unreproducible bulk edits as manual work.
4. Derive a counterexample before reading the author's conclusion. Give independent reviewers the same revision, requirements and scope. Let them choose inputs independently. Group verified findings by cause and retain each failing case.
5. Compare pending dependent changes with the team's capacity to review their interactions. If the queue grows, review prerequisites before starting work that relies on them. Allow unrelated work to continue.
6. Assess this version separately from the next proposed change. A failed requirement blocks acceptance even if averages improve. If none failed but required evidence is missing, readiness is unknown. Resolve blockers relevant to the next increment before choosing Develop. Weigh the cost of optional improvements against their expected benefit.

| Mode | Decision |
| --- | --- |
| Stabilize | A required behavior fails or a known defect threatens the next step. Define the smallest repair and regression check. |
| Understand | The team cannot explain a critical decision or identify its owner. Trace it before extending it. |
| Review | A required check is missing, stale or contradictory. Name the check that resolves the uncertainty. |
| Develop | Required checks pass, the team can explain the decisions the next change relies on, and no open defect or review gap blocks it. Proceed only for a concrete benefit within scope. |

## Verification

Matching output proves reproducibility. A faulty template also reproduces. For a generated client, exercise an omitted date, an explicit null and a real date against the contract. For a paginated import, compare actual IDs across pages. A count of two pages can hide a repeated first page.

## Common failure modes

- A missing environment leaves a check unverified. Calling it a product defect misdirects the next task.
- Agreement among reviewers who all used the same weak fixture adds little evidence.

## Stop conditions

Stop at the agreed budget or when another iteration has no justified benefit. If the budget expires with a failing requirement, leave the defect open. Name the condition for resuming. For a release, verify the delivered artifact and rollback evidence separately. A readiness assessment grants no deployment authority.

## Report format

Reply in the user's language. When citing the textbook, link to the edition that matches the user's language. The available editions are English (`en`), Russian (`ru`), Spanish (`es`), Simplified Chinese (`zh`) and Korean (`ko`). Replace `/en/` in the URL with the matching language path and keep the section anchor unchanged. For all other languages, keep the English link.

Report the work decision (continue, pause or stop) and acceptance status (criteria met, failed or unknown). Identify the revision, parts read, output reproduced, behavior exercised, gaps and next check.

## Related textbook sections

- [Deciding when to start the next increment](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-entropy-routine)
- [Briefing an independent reviewer](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-review-input)
- [How deeply to review generated and manual changes](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-review-depth)
- [Keeping dependent changes within review capacity](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-review-capacity)
- [When to resume feature work](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-development-pace)
- [Reconciling findings](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-review-decision)
- [Knowing when to stop improving a feature](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-good-enough)
