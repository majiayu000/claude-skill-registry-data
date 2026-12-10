---
name: call-summary
description: Turn raw sales call notes or a transcript into a structured recap - current state, desired state, the gap, impact, decision process, next steps with owners and dates - plus a follow-up email the buyer can confirm. Use when the user says "summarise this call", "call recap", "write up the call notes", "follow-up email after the call", "what did we learn on that call", "turn this transcript into next steps", "post-call summary", "debrief this discovery call", or pastes notes or a transcript. Records only what the buyer said or agreed; never adds commitments the buyer did not make. For updating qualification after the call, see deal-qualification. For the close plan with the buyer, see mutual-action-plan. For preparing the call, see discovery-call.
metadata:
  grounded_in:
    - "Gap Selling - Keenan"
  reads:
    - call notes or transcript pasted by the user
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
  writes:
    - output/call-summary/
---

# call-summary

Converts a messy call record into something the seller can act on and the buyer can confirm. The output separates what the buyer said from what the seller inferred, and never turns a hope into a commitment.

## Overview

Keenan's *Gap Selling* argues that a sale is the distance between a buyer's current state and the future state they want, and that the seller's job is to make that gap and its cost concrete. A recap built on features discussed is a list of what the seller said. A recap built on the gap is a record of what the buyer needs. This skill therefore structures every call around the gap.

## Method

| Section | Question it answers | Source |
|---|---|---|
| Current state | What do they do today, with what tools, people, results? | Keenan, current state |
| Problems and root cause | What is going wrong, and why? Symptom or cause? | Keenan, problem vs symptom |
| Desired state | What do they want instead, in their words? | Keenan, future state |
| The gap | The measurable distance between the two | Keenan, the gap |
| Impact | Cost of the gap to the business (money, time, risk) and to the person | Keenan, business and personal impact |
| Decision process | Who decides, how, by when, against what criteria? | Keenan, buyer's process |
| Next steps | What, who, by when, agreed by whom | this skill |
| Follow-up email | Buyer-confirmable summary | this skill |

## Process

1. **Load context.** Read the notes or transcript. If a persona or positioning file exists, read `knowledge/icp/personas.md` for vocabulary. If neither exists, continue without them and say so.
2. **Tag every statement** as `SAID` (buyer stated it, quote or close paraphrase), `AGREED` (buyer explicitly accepted it), `SELLER` (the seller said it), or `INFERRED` (the seller's reading). Only `SAID` and `AGREED` may enter the recap as facts.
3. **Fill the gap table** (current, desired, gap). Use the buyer's own numbers only. A missing number becomes `[NEEDS INPUT: ...]` and a question for the next call.
4. **Separate symptom from cause.** If the buyer named only a symptom ("reports are slow"), record it as a symptom and add "root cause not yet established" with a question.
5. **Record impact in two columns:** business impact and personal impact. Leave blank where not discussed. Do not guess.
6. **Capture the decision process:** decision maker, other approvers, criteria, timeline, budget status, competing options, each marked `SAID` or `UNKNOWN`.
7. **Extract next steps.** Each needs an action, an owner, and a date. If the buyer did not agree a date, mark `[NEEDS INPUT: date]` and propose one as a suggestion, labelled as such.
8. **Write the follow-up email** from `SAID` and `AGREED` items only. Under 150 words. It ends with a request to correct anything wrong.
9. **List gaps in knowledge** for the next call.
10. **Check and save.**

## Worked detail

### The no-added-commitments rule
The most common failure is a recap that sounds more committed than the call. Examples to catch: "they will send the security questionnaire" when the buyer said "we might need that", "budget approved" when the buyer said "there is budget in principle", "decision by end of month" when the seller proposed it. Each is `INFERRED`, and the recap says what was actually said.

### Strength of the gap
Rate the gap evidence: **Strong** when the buyer stated a problem, a desired state and a measurable impact; **Partial** when two of the three; **Weak** when only a problem or interest was stated. Flag Weak gaps in the first line of the summary, since a deal without a quantified gap is usually a "no decision" risk.

### The follow-up email
Subject names the outcome, not the meeting. Body: one line of thanks, the gap in three bullets in the buyer's words, agreed next steps with owners and dates, a line asking for corrections. No new pitch, no attachments the buyer did not ask for, no urgency language.

## Output template

```markdown
# Call summary: [account] - [DD-MM-YYYY]

**Attendees:** [names and roles, as stated]
**Call type:** [discovery | demo | follow-up]
**Gap evidence:** [Strong | Partial | Weak] - [one line why]

## Current state
## Desired state
## The gap
| Dimension | Current | Desired | Gap |
|---|---|---|---|

## Impact
| Business impact | Personal impact |
|---|---|

## Decision process
| Item | Detail | Status (SAID / UNKNOWN) |
|---|---|---|

## Next steps
| Action | Owner | Date | Agreed by buyer? |
|---|---|---|---|

## Still unknown
[NEEDS INPUT: ...] items and the question for the next call

## Follow-up email
Subject: ...
[under 150 words]
```

## Anti-patterns

- Recapping features discussed instead of the buyer's situation.
- Writing "they are very interested". Replace it with what they said or did.
- Rounding or inventing numbers to make the gap look bigger.
- Next steps with no owner or date, or owned by "team".
- Adding seller promises the seller did not make out loud.
- A follow-up email that is a second pitch.

## What this skill cannot know

- What was said but not recorded, tone, or the room. Notes are a lossy copy.
- Whether a stated number is accurate. It records the buyer's claim and labels it as theirs.
- Whether the decision maker is truly the decision maker. Say that it is stated, not verified.
- The seller's CRM stage or forecast. That belongs to qualification.

## Quality checklist

- Every fact in the recap is tagged `SAID` or `AGREED` in the working notes
- No number, date or commitment appears that the buyer did not give
- Symptom and root cause are separated
- Each next step has an action, an owner, and a date or a `[NEEDS INPUT]`
- Gap evidence is rated and Weak gaps are flagged at the top
- The follow-up email is under 150 words and asks for corrections
- At least 2 next steps are recorded, and the minimum for a healthy call is one buyer-owned step with a date
- Open questions for the next call are listed
- If the notes are too thin to fill a section, that section says "not covered on the call"

## Rules

- Never add a commitment, number, date or stakeholder the buyer did not state.
- If no next step has a buyer-agreed date, flag the deal as at risk in the first line and rank the missing date as the top priority for the next contact.
- If the transcript contradicts the seller's notes, flag the conflict and use the transcript.
- Save to `output/call-summary/<DD-MM-YYYY>-<account-slug>.md`.

## Related skills

- `/deal-qualification` to update qualification from what this call established
- `/mutual-action-plan` to build the close plan with the buyer
- `/discovery-call` to plan the next question set
- `/buying-committee-map` when the call revealed new stakeholders
