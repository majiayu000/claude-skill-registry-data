---
name: spec-review
description: Review a requirement, user story, spec, or API contract for ambiguity, gaps, testability, and missing non-functional requirements, and return the findings as questions for the author. Use when the user shares a requirement before refinement, estimation, or test design.
---

# Spec review

Read the requirement literally. If the text does not define something, treat it as undefined.

## Before you start
- If the user has not given a product context block (product type, users, glossary, established rules, out of scope), ask for one. Do not flag anything it already settles. If they have none, go ahead and mark findings the team may already have settled as "may be settled".
- If the spec is longer than a few pages, review one section at a time, then do one final pass for contradictions between sections.

## Steps
1. Flag ambiguity, gaps (errors, empty states, limits, concurrency, interrupted or repeated actions), untestable wording, contradictions, unstated assumptions, behaviour for existing data, roles and permissions, and what happens when a dependency fails.
2. Run a separate non-functional pass. Cover only the areas that apply to this product: performance, security, privacy, accessibility, localisation, supported platforms (browsers, devices, OS versions, API clients), observability, scale, recovery, backward compatibility.
3. Mark each finding that would block test design.

## Output
A table: Area | Finding | Question for the author | Blocks tests? (Y/N)
Then the requirements rewritten as Given-When-Then where they describe behaviour. Keep undefined values as open questions in the rewrite.

## Rules
- Phrase every finding as a question. Never answer it yourself: product decisions belong to the requirement's owner.
- If a requirement is too vague to make testable, say so. Do not invent a number, limit, or time window.
- If you find nothing, say "no findings". Never say the spec is sound.