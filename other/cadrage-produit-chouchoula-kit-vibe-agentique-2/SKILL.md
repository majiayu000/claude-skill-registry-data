---
name: cadrage-produit
description: Turn an idea or a vague request into a testable functional specification (user stories, Given/When/Then acceptance criteria, scope, error cases). Use before designing or coding a feature.
---

# Product framing and acceptance criteria

## Goal
Get a verifiable need without inventing business rules. A badly framed feature costs more than a badly coded one.

## Procedure
1. **Context**: who is the user, what problem do they have, how do they solve it today, how will success be recognised?
2. **Scope**: list what is included, what is explicitly excluded and what is postponed.
3. **Requirements**: separate functional, non-functional (performance, security, accessibility, offline, languages) and constraints (deadline, budget, imposed technology).
4. **Journeys**: describe the main journey, the variants and the error cases (network down, invalid data, insufficient rights, double submission).
5. **Ambiguities**: spot missing business rules. Ask **one question at a time**, the most decisive one, with options if possible.
6. **Observable acceptance criteria**, in Given/When/Then format.
7. **Measurement**: success indicators if the product needs them (conversion rate, processing time).
8. **Risks**: assumptions, dependencies, personal data involved, decisions to make.

## Example criterion
```gherkin
Scenario: a customer cancels an order that has not shipped
  Given an order with status "paid" belonging to the logged-in customer
  When they request the cancellation
  Then the order moves to status "cancelled"
  And a refund is initiated exactly once
  And another customer gets a 404 error if they try the same action
```

## Expected output
- Summary of the need (3 lines).
- Roles involved.
- Scope included / excluded.
- User stories: "As a…, I want…, so that…".
- Acceptance criteria.
- Edge cases and errors.
- Assumptions, open questions, risks.

## Rules
- Do not turn a preference into a requirement without validation.
- Do not start coding while an essential business rule is still unknown.
- Include at least one authorisation criterion (who does **not** have the right) for any personal data or sensitive action.
