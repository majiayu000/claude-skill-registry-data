---
name: win-loss-review
description: Analyse won, lost and no-decision deals (buyer interview notes, CRM loss reasons, call notes) to find the real causes, separate buyer indecision from losing to a competitor, and turn each cause into a change to messaging, qualification or enablement. Use when the user says "win loss analysis", "why did we lose", "why are we losing deals", "lost deal review", "no decision deals", "stalled deals analysis", "loss reasons", "why did they go with the competitor", "what separates our wins from losses", "quarterly win-loss", or pastes interview notes or a list of closed deals. Flags sample size and refuses to generalise from one or two deals. For competitor research, see competitor-analyst. For one live deal, see deal-qualification. For a live objection, see objection-handling.
metadata:
  grounded_in:
    - "The JOLT Effect - Matthew Dixon and Ted McKenna"
    - "The Challenger Sale - Matthew Dixon and Brent Adamson"
  reads:
    - closed deal list, CRM export, buyer interview notes or call notes (provided by the user)
    - sales process and stage definitions, if the user has them
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
  writes:
    - output/win-loss-review/
---

# win-loss-review

Finds out why deals actually closed or did not, and changes something because of it. Most win-loss work fails in one of two ways: it accepts the CRM loss reason ("price") as the cause, or it draws a rule from two memorable deals. This skill treats the CRM reason as a claim to test and refuses to state a pattern the sample cannot carry.

## The method

| Part | What it does | Grounded in |
|---|---|---|
| Three outcomes, not two | Split closed deals into won, lost to a competitor, and no decision. They have different causes and different fixes | Dixon and McKenna, *The JOLT Effect* |
| Indecision diagnosis | For no-decision deals, find the type of indecision: fear of making the wrong choice, or lack of information and confidence | Dixon and McKenna |
| JOLT lens | Did the seller Judge the indecision, Offer a recommendation, Limit exploration, Take risk off the table | Dixon and McKenna |
| Challenger lens | For wins and losses, did the seller Teach something the buyer did not know, Tailor it to this buyer, and Take control of the process | Dixon and Adamson, *The Challenger Sale* |
| Stakeholder consensus | Check whether the buying group was aligned, since complex deals stall when it is not | Dixon and Adamson |

## Process

1. **Load context.** Read the deals and notes supplied. Read `knowledge/markets/positioning.md` and `knowledge/icp/personas.md` if they exist. If neither exists, say so, and note that messaging recommendations will be generic. List the fields you were given for each deal and the fields you were not given.

2. **Count the sample first.** State N for each outcome before analysing anything. See "Sample size rules". This goes at the top of the output, not at the end.

3. **Classify each deal** as won, lost to competitor, no decision, or lost to status quo (the buyer chose to do nothing and said so). Classify from the evidence, not the CRM label. If the evidence does not decide it, mark it `[UNCLASSIFIED: reason]`.

4. **Test the stated reason.** For each lost deal, ask what evidence supports the stated reason. "Price" is supported only if the buyer said so, or a competing price was seen. Price is often the reason given when the real reason is unclear value or fear of risk.

5. **Diagnose no-decision deals** using the indecision types below.

6. **Compare outcomes** on the factors in the comparison table. Look for differences between wins and losses, not for a single cause.

7. **Convert findings into changes**, one per finding, each tagged messaging, qualification or enablement, each with an owner `[NEEDS INPUT: owner]` and a way to check it worked.

8. **Save** the file.

## Never invent

Never invent a buyer quote, a competitor price, a win rate or a deal value. Where the notes do not say, write `[NEEDS INPUT: ...]` and continue. Do not fill a comparison cell by guessing.

## Sample size rules

| Deals showing a pattern | How to write it |
|---|---|
| 1 to 2 | An anecdote. Report it as a story, never as a finding, never as a cause |
| 3 to 4 | A signal to watch. Say "n=[N], too few to act on alone" |
| 5 to 9 | A tentative pattern. Say what would confirm it |
| 10 or more | A pattern worth changing something for |

These cut-offs are adjustable defaults, say so in the output. Also check selection bias: interviews skew towards buyers who agree to talk, and CRM reasons skew towards what reps find easy to type. Say which bias applies to the data given. If the user wants a rule from two deals, decline politely, report the two as anecdotes, and say what additional deals would make it a signal.

## Indecision types (no-decision deals)

| Type | Evidence in the notes | Response in the plan |
|---|---|---|
| Fear of making the wrong choice | Buyer asked for more references, more comparison, another stakeholder review, or went quiet after a long evaluation | Recommendation clarity, limiting scope of the choice, risk reversal |
| Lack of information or confidence | Buyer could not explain the problem or the value to their own boss | Better teaching and a business case the buyer can reuse |
| Real priority change | Budget cut, reorg, project cancelled | Not a seller failure, do not build a fix |
| Not a real opportunity | No named problem, no Economic Buyer, no date | A qualification fix |

Never assume the type. If the notes do not say, write `[NEEDS INPUT: buyer's stated reason for not deciding]`.

## Comparison table

Fill one row per factor, only from evidence supplied.

| Factor | Wins | Losses to competitor | No decision |
|---|---|---|---|
| Problem named by buyer in own words | | | |
| Seller taught something new (Challenger: Teach) | | | |
| Pitch tailored to this stakeholder (Tailor) | | | |
| Seller controlled the process and next steps (Take control) | | | |
| Economic Buyer engaged | | | |
| Buying group aligned | | | |
| Seller gave a clear recommendation (JOLT: Offer) | | | |
| Scope or risk reduced (JOLT: Limit, Take risk off) | | | |

Use counts such as "4 of 7", not words like "most". If a cell cannot be filled, write "no data", not a guess.

## Converting findings into changes

A finding without a change is a report nobody uses. For each finding write:

- **Finding:** what the evidence shows, with n.
- **Change:** one specific change in messaging (what to say differently), qualification (what to ask before advancing, what to disqualify) or enablement (what to train, what asset to build).
- **Check:** what you would see in the next 10 deals if it worked.
- **Confidence:** by the sample size rules.

If the finding is about a competitor, say what you saw in the notes and route deeper research to `/competitor-analyst`. Do not assert competitor facts that are not in the notes.

## Output template

```markdown
# Win-loss review: [period / segment]

**Sample:** [N] deals: [n] won, [n] lost to competitor, [n] no decision, [n] unclassified
**Data:** [CRM export | interviews | call notes] | **Bias risk:** [stated]
**Positioning file:** [loaded | MISSING]

## Headline
[Two or three sentences. Only findings that clear the sample rules.]

## Outcome split
| Outcome | N | Share of sample |

## Stated reason vs evidence
| Deal | CRM reason | Evidence | Verdict |

## Comparison
[table above, filled]

## Findings
### 1. [finding] (n=[N], confidence: [anecdote | signal | tentative | pattern])
**Change:** [messaging | qualification | enablement]: [specific change]
**Check:** [what to see in the next 10 deals]

## Anecdotes (not findings)
[single-deal stories, labelled as such]

## What I could not assess
[each as NEEDS INPUT]
```

## Anti-patterns

- Accepting "lost on price" without evidence.
- Treating no-decision as a loss to a competitor. It is a different problem and needs a different fix.
- Writing a rule from one memorable deal.
- Using words such as "most" and "often" with no count.
- Inventing a quote from a buyer. Quote only what is in the notes, verbatim, with the deal reference.
- Recommending ten changes. Rank by sample strength and impact, and cut to three.
- Blaming the rep. The review is about the system, the message and the qualification.

## What this skill cannot know

- What the buyer really thought. It reads what they said to a rep or an interviewer.
- Whether a competitor's claims, prices or features are as stated in the notes.
- Whether the sample represents all deals. It can only flag the bias risk.
- Win rates, deal values or cycle lengths not provided.
- Whether a change worked. Only the next batch of deals can show that.

## Quality checklist

- N is stated for every outcome before any finding
- Every finding carries its n and a confidence label that matches the sample rules
- No finding rests on fewer than 3 deals, those are listed under anecdotes
- No-decision deals are analysed separately from competitor losses
- Every buyer quote is verbatim and traced to a deal in the input
- Every change is tagged messaging, qualification or enablement, with a check
- Competitor facts come only from the notes, with research routed to `/competitor-analyst`
- Missing positioning file and selection bias are both stated

## Save

Save to `output/win-loss-review/<DD-MM-YYYY>-<slug>.md`, for example `output/win-loss-review/09-12-2026-q4-losses.md`.

## Related skills

- `/competitor-analyst` for deeper research on a competitor that keeps appearing
- `/deal-qualification` when the fix is a qualification change, to apply it to a live deal
- `/objection-handling` when a finding is a recurring objection that needs a response
- `/pipeline-review` to apply the findings to the open pipeline
- `/battlecard` (marketing) to turn competitor patterns into a seller card
