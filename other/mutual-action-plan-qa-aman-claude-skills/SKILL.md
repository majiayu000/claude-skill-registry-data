---
name: mutual-action-plan
description: Build a shared close plan with the buyer - milestones from today to signed contract and go-live, owners on both sides, dates worked back from the buyer's compelling event, and risks with mitigations. Use when the user says "mutual action plan", "MAP for this deal", "close plan", "mutual close plan", "shared timeline with the buyer", "what are the steps to get this signed", "deal is stalling", "they keep going quiet", "plan backwards from their deadline", "buyer stuck on the decision", "how do I get this over the line". Dates come from the buyer, never invented. For long-term account strategy, see account-plan. For qualifying the deal first, see deal-qualification. For mapping who is involved, see buying-committee-map.
metadata:
  grounded_in:
    - "Mastering the Complex Sale - Jeff Thull"
    - "The JOLT Effect - Matthew Dixon and Ted McKenna"
  reads:
    - call notes, proposal and known buyer dates pasted by the user
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
  writes:
    - output/mutual-action-plan/
---

# mutual-action-plan

Produces a plan the buyer helps write and agrees to: every milestone has an owner on each side and a date tied to something the buyer cares about. It is a working document for both parties, not a seller's pressure tool.

## Overview

Thull's *Mastering the Complex Sale* treats a complex purchase as the buyer's own decision process, which the seller must understand and join rather than override. The plan therefore starts from the buyer's steps and the cost of delay, not from the seller's quarter end. Dixon and McKenna's *The JOLT Effect* adds the second cause of lost deals: indecision. Buyers stall from fear of choosing wrongly, so the plan must reduce risk and limit open-ended exploration as well as set dates.

## Method

| Part | What it does | Source |
|---|---|---|
| Buyer's decision process | The real steps the buyer must take, in their order | Thull |
| Business impact and cost of delay | Why the date matters to the buyer, in their numbers | Thull |
| Compelling event | A buyer-owned date that creates a deadline | Thull |
| Backward planning | Dates set from the compelling event back to today | this skill |
| Judge indecision | Identify whether stall is information, or fear of the wrong choice | Dixon and McKenna |
| Offer a recommendation | Take a clear position on the path, do not hand over options | Dixon and McKenna |
| Limit exploration | Cap further research, comparisons and meetings | Dixon and McKenna |
| Take risk off the table | Pilot, references, phased scope, exit terms | Dixon and McKenna |

## Process

1. **Load context.** Read `knowledge/icp/personas.md` and any pasted call notes. If there is no record of the buyer's process, stop at step 2 and ask, rather than designing a process for them.
2. **Establish the compelling event.** What is the buyer-owned date or consequence that makes this decision time-bound (a contract expiry, an audit, a launch, a budget cycle)? It must come from the buyer. If none exists, record `[NEEDS INPUT: buyer's compelling event]` and say the plan will have soft dates only.
3. **Capture the buyer's decision process.** Steps such as legal review, security review, procurement, budget approval, committee meeting. For each: who owns it, how long it usually takes at that company (buyer's word), and its dependencies. Unknown durations stay unknown.
4. **Work backward.** Start from the go-live or contract date the compelling event requires, subtract each step's duration and buffer, and arrive at today. If the plan does not fit, say so and show the gap. Do not compress by assumption.
5. **Assign two owners per milestone:** one buyer-side, one seller-side. A milestone with only a seller owner is a seller to-do, not a joint step.
6. **Diagnose indecision (Judge).** Look for signs: repeated new requests for information, an unwillingness to name a date, an unclear owner, "let's revisit next quarter". For each, decide whether it is missing information, or fear of making the wrong choice.
7. **Add JOLT moves** where indecision risk is high: a stated recommendation (Offer), a limit on remaining evaluation (Limit), and a risk reducer such as a pilot, phased scope, references or exit terms (Take risk off the table). Mark each as `PROPOSED`, not agreed.
8. **List risks** with owner and mitigation. Rank by likelihood times impact.
9. **Mark status** on every row: `AGREED` (buyer confirmed), `PROPOSED` (seller suggested), or `UNKNOWN`.
10. **Check and save.**

## Worked detail

### Dates the buyer did not give
A date the seller invented is not a milestone, it is a hope. Show proposed dates in a separate column from agreed dates, and label every proposed one. If the buyer will not agree any date, that is a finding for deal qualification, and the plan says so in its first line.

### Cost of delay
State the buyer's own cost of delay if they gave one (their numbers, their words). If they did not, write `[NEEDS INPUT: cost of delay per month]` and add it to the questions for the next call. Never compute it from a guessed number.

### Limiting exploration
Indecision grows with more options and more evaluation. Propose a cap on the number of vendors compared, on remaining stakeholder meetings, and on the deadline for the final questions. Frame it as protecting the buyer's own date.

### Taking risk off the table
Match the reducer to the fear. Fear of failure to adopt: phased rollout. Fear of lock-in: exit terms. Fear of wrong choice: references, pilot with success criteria and a pass or fail date.

## Output template

```markdown
# Mutual action plan: [account] - [opportunity]

**Compelling event:** [buyer-owned event and date | NOT ESTABLISHED]
**Target go-live:** [date] | **Contract signed by:** [date]
**Status of plan:** [Co-written with buyer | Draft for buyer review]
**Indecision risk:** [Low | Medium | High] - [evidence]

## Milestones
| # | Milestone | Buyer owner | Seller owner | Date | Status (AGREED / PROPOSED / UNKNOWN) | Depends on |
|---|---|---|---|---|---|---|

## Indecision moves (JOLT)
| Move | What | Status |
|---|---|---|
| Offer | ... | PROPOSED |
| Limit | ... | PROPOSED |
| Risk off the table | ... | PROPOSED |

## Risks
| Risk | Likelihood | Impact | Owner | Mitigation |
|---|---|---|---|---|

## Open questions
[NEEDS INPUT: ...]

## Message to the buyer
[short note proposing the plan, under 120 words]
```

## Anti-patterns

- Setting dates from the seller's quarter end and presenting them as the buyer's.
- A plan with only seller tasks.
- Building the plan alone and sending it as final. It is a draft until the buyer edits it.
- Cramming all milestones into a timeline the buyer's process cannot support.
- Treating "no objection" as agreement.
- Pushing urgency with a fake deadline. The compelling event is the buyer's or there is none.
- Giving the buyer a menu of five options when one recommendation would help them decide.

## What this skill cannot know

- How long the buyer's legal, security or procurement steps really take. Only the buyer knows.
- Whether the compelling event is real or still current. Verify with the economic buyer.
- Whether the buyer will share the plan internally.
- What approvals are needed beyond those the user has told it about.
- Any discount, pilot or exit term you are allowed to offer. Confirm internally before proposing it.

## Quality checklist

- A compelling event is stated and sourced, or the plan says there is none
- Every date is marked AGREED, PROPOSED or UNKNOWN
- Every milestone has a buyer owner and a seller owner
- Dates reconcile backward from the buyer's date, and the gap is shown if they do not fit
- Indecision is diagnosed with evidence, and each JOLT move is labelled PROPOSED
- No invented duration, approver, cost, or deadline
- Risks are ranked with a mitigation each
- The buyer message is under 120 words

## Rules

- Never invent a date, a buyer step, or a cost of delay. Use `[NEEDS INPUT: ...]`.
- If no buyer-owned date exists, do not create urgency. Flag it and plan with soft dates.
- Do not present PROPOSED rows as agreed anywhere in the output.
- Save to `output/mutual-action-plan/<DD-MM-YYYY>-<account-slug>.md`.

## Related skills

- `/account-plan` for long-term strategy across the account
- `/deal-qualification` to test whether the opportunity is real before planning the close
- `/buying-committee-map` to name buyer-side owners
- `/call-summary` to record what the buyer agreed
- `/sales-proposal` for the written recommendation the plan points to
