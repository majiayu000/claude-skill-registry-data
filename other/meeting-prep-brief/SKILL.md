---
name: meeting-prep-brief
description: "Use when the user has a meeting booked and names a person AND a company. Produces a structured pre-call brief on the contact and their company. Reveals contact data: confirm before enriching."
---

# Meeting Prep Brief

Use when the user has a meeting booked with a specific named contact and wants to walk in with structured context. Reveals contact data, so this always confirms with the user before enriching.

## Procedure

1. Resolve the person and company in Firmable; if either is ambiguous, list the candidate matches and ask which to use.
2. Confirm before enriching: tell the user this reveals contact data and may spend credits, then stop and wait for a yes.
3. Call get_person, then get_company, in that order.
4. Fill the output format exactly: contact summary, company overview, tech stack, conversation hooks, data completeness, next action.
5. If Firmable returns thin data, mark data completeness as sparse and label every conversation hook as a hypothesis.
6. Offer suggested follow-ups.
