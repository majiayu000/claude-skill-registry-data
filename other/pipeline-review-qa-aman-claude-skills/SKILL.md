---
name: pipeline-review
description: Review a list of open deals (a pasted table or CRM export) and return stage hygiene, evidence for each stage, a forecast category per deal (commit, best case, pipeline), slipped and stalled deals, coverage against target, and the three deals to act on this week. Use when the user says "review my pipeline", "pipeline review", "pipeline hygiene", "what should I forecast", "is my forecast real", "which deals are stalled", "pipeline coverage", "clean up my CRM", "commit vs best case", "prep for forecast call", "what deals should I work this week", or pastes a deal table and asks what to do. Never invents deal values, dates or probabilities. For one deal in depth, see deal-qualification. For handling a specific objection, see objection-handling. For an account-level strategy, see account-plan.
metadata:
  grounded_in:
    - "Cracking the Sales Management Code - Jason Jordan and Michelle Vazzana"
    - "MEDDICC - Andy Whyte"
  reads:
    - deal table (pasted or CRM export) with at least deal name, stage, amount, close date
    - stage definitions and sales process, if the user has them
    - target or quota for the period
    - knowledge/icp/personas.md
  writes:
    - output/pipeline-review/
---

# pipeline-review

Turns a list of open deals into a call on each one. A pipeline review is not a recital of the CRM. It tests whether each deal is where the CRM says it is, whether the buyer has done what that stage requires, and where the manager or rep should spend this week.

The output is a deal-by-deal table, a forecast the user can defend, a coverage check, and exactly three deals to act on.

## The method

| Part | What it does | Grounded in |
|---|---|---|
| Two levels | Separate pipeline management (the whole set) from opportunity management (one deal). This skill does the first and routes the second | Jordan and Vazzana, *Cracking the Sales Management Code* |
| Buyer-verifiable stages | A stage is earned by something the buyer did, not by something the seller sent | Jordan and Vazzana |
| Leading and lagging | Judge deals on buyer outcomes and next steps, not on activity counts alone | Jordan and Vazzana |
| Evidence test | Each deal is tested for Metrics, Economic Buyer, Decision Criteria, Decision Process, Identified Pain, Champion, Competition | Whyte, *MEDDICC* |
| Forecast category | A deal is commit only when the evidence test clears, not when the rep feels good | Whyte, *MEDDICC* |

## Process

1. **Load context.** Read the pasted table or export. Read any stage definitions the user supplies. If stage definitions are missing, say so once, use the generic buyer-outcome test in step 3, and mark the output "generic stages". Check the columns present. Required: deal, stage, amount, close date. Useful: last activity date, next step, created date, owner, MEDDICC notes. List the missing columns at the top, do not guess them.

2. **Clean the data.** Flag duplicates, blank close dates, close dates in the past, amounts of zero, and deals with no next step. Do not fix them silently. A deal with a past close date is a slipped deal, say so.

3. **Test the stage.** For each deal, ask what the buyer has done to earn this stage. See "Stage evidence test" below. Stage is supported, unsupported or unknown.

4. **Run the evidence test.** Tag each MEDDICC element as KNOWN (a fact the user gave), ASSUMED (inferred, not stated) or UNKNOWN. Never promote ASSUMED to KNOWN.

5. **Assign a forecast category.** Use the rules below. Show the reason in one line.

6. **Find slipped and stalled deals.** Rules below.

7. **Check coverage** against the target.

8. **Pick three deals** to act on this week and the one move for each.

9. **Save** the file.

## Stage evidence test

For each stage the user defines, write the buyer outcome that proves it. If the user gave no definitions, use these generic outcomes and say so.

| Stage | Buyer-verifiable evidence |
|---|---|
| Qualified | Buyer named a problem in their own words and agreed to a next meeting |
| Evaluating | Buyer shared criteria, involved a second stakeholder, or gave access to data |
| Proposal | Buyer confirmed the decision process and who signs, and asked for a number |
| Negotiation | Buyer named the Economic Buyer or gave a target date with a reason |
| Closing | Buyer confirmed paper process, legal or procurement steps, and a signature date |

Rule: if the evidence is a seller action only (sent a deck, had a demo, sent a proposal), the stage is unsupported. Move it back one stage in the recommendation and say why. Do not edit the user's CRM, recommend the edit.

## Forecast category rules

| Category | Requires all of |
|---|---|
| Commit | Economic Buyer identified and engaged, Decision Process KNOWN with dates, Champion with a verified action, no unresolved blocker, close date inside the period |
| Best case | At least four of the seven MEDDICC elements KNOWN, one clear gap with a named plan to close it, close date plausible |
| Pipeline | Everything else, including any deal with an UNKNOWN Economic Buyer or Decision Process |

If amounts are given, total each category. If the user gave no probabilities, do not apply any. Show the total unweighted and write `[NEEDS INPUT: historical win rate by category]` if they want a weighted number.

## Slipped and stalled rules

- **Slipped:** the close date has passed, or moved out at least once. If the history of close-date changes is not in the data, write `[NEEDS INPUT: close date history]`. Do not guess how often it moved.
- **Stalled:** no buyer-side activity in the last 14 days, or no next step with a date. The 14-day line is a default, flag it as adjustable to the user's sales cycle.
- **Zombie:** open for far longer than the user's typical cycle with no stage change. Ask the user for the typical cycle, do not assume one.

Flag any deal that is both slipped and stalled as the first candidate to disqualify or rescue.

## Coverage check

Coverage = open pipeline amount in the period divided by the remaining target. Compute it from the numbers given. A common rule of thumb is three times cover, but that is a convention and not a law. The right figure depends on the user's win rate. If no win rate is given, show the ratio and write `[NEEDS INPUT: win rate to judge whether this coverage is enough]`. Compute coverage three ways: all open pipeline, best case plus commit, commit only.

## Worked detail

Say the table has a deal in "Negotiation" with last activity 31 days ago, no Economic Buyer named, and a close date next week. The verdict: stage unsupported (no buyer-named signer), stalled, forecast category pipeline, not commit. The move: the rep asks the Champion for a meeting with the signer, or the deal is flagged for removal from the period. The reason is not "feels risky", it is "the two items that define Negotiation and Commit are missing".

## Output template

```markdown
# Pipeline review: [period / team]

**Source:** [file or paste] | **Deals reviewed:** [N] | **Stage definitions:** [supplied | generic]
**Missing data:** [columns not provided]

## Forecast
| Category | Deals | Amount (unweighted) |
|---|---|---|
| Commit | N | [sum] |
| Best case | N | [sum] |
| Pipeline | N | [sum] |

Coverage: [x] on all open | [x] on commit plus best case | [x] on commit | Target: [given | NEEDS INPUT]

## Deal table
| Deal | Stage (CRM) | Stage supported? | Category | Slipped/Stalled | MEDDICC gaps | Why |
|---|---|---|---|---|---|---|

## Data problems
[duplicates, blank dates, past dates]

## Three deals to act on this week
1. [deal]: [the one move], [who], [by when], [why this deal over the others]
2. ...
3. ...

## Deals to disqualify or rescue
[deal and reason]

## What I could not assess
[each as NEEDS INPUT]
```

## Anti-patterns

- Treating the CRM stage as truth. The stage is a claim to test.
- Treating a rep's confidence as evidence. Confidence is not a MEDDICC element.
- Applying a win-rate percentage nobody gave you.
- Filling a blank close date with a plausible one.
- Listing ten priorities. The output has three because a week has room for three.
- Reviewing a deal in depth here. One deal in depth goes to `/deal-qualification`.
- Recommending a CRM edit as if it were done.

## What this skill cannot know

- Whether the buyer actually did what the notes say. It reads notes, not calls.
- The user's real sales cycle length, win rates and stage definitions unless supplied.
- Deal history that is not in the export, such as how often a close date moved.
- Politics inside the buyer's organisation that nobody wrote down.
- Whether the target is realistic. It reports coverage, it does not set quota.

## Quality checklist

- Every deal in the input appears in the table, none dropped
- Every amount in the output is a sum of amounts supplied, and totals reconcile
- No probability, date or deal value appears that was not in the input
- Every commit deal passes all five commit requirements, shown
- Every KNOWN element traces to something the user wrote
- Exactly three deals in the action list, each with an owner and a date or `[NEEDS INPUT: owner]`
- Missing columns and generic-stage mode are stated at the top
- Coverage is shown three ways, with the win-rate gap tagged if it is missing

## Save

Save to `output/pipeline-review/<DD-MM-YYYY>-<slug>.md`, for example `output/pipeline-review/09-12-2026-q4-team-review.md`.

## Related skills

- `/deal-qualification` for one deal in depth, a full MEDDICC pass
- `/objection-handling` when a deal is stuck on a specific objection
- `/account-plan` when the real issue is the account strategy, not the deal
- `/sales-proposal` when a deal is waiting on a written proposal
