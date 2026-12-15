---
name: test-case-design
description: Turn a requirement, user story, or API contract into positive, negative, and boundary test cases using named test-design techniques. Use when the user asks for test cases, scenarios, or coverage for a requirement.
---

# Test case design

## Steps
1. Before listing cases, break the requirement into the distinct behaviours and rules it describes.
2. Pick the technique that fits each rule: boundary values and equivalence classes for ranges, a decision table for combined conditions, a state-transition table (including illegal transitions) for stateful flows, pairwise for many interacting options.
3. Write the cases in the user's template and ID scheme if they gave one. Otherwise use: ID | Scenario | Preconditions | Steps | Expected | Source.
4. End with the Open questions list and one line on what the cases do not cover.

## Rules
- Every expected result cites its source in the Source column: the requirement ID, or a short quote of the line it comes from.
- If the requirement does not define the expected result, write "UNDEFINED - ask" and add it to an Open questions list. Never guess.
- Do not guess exact error text, status codes, limits, or UI copy unless the requirement states them.
- Merge near-duplicate cases. Fewer cases that each test a different rule beat a long list.