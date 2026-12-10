---
name: battlecard
description: Build a one-page competitive battlecard a seller can use live on a call - when you meet this competitor, why you win, why you lose, discovery questions that surface your strengths, honest answers to the claims they make, proof, and when to walk away - from sourced facts only. Use when the user says "battlecard", "battle card", "competitive card", "how do we beat X", "sales keeps losing to X", "kill sheet", "competitor one-pager for sales", "what do I say when they mention X", or "competitive enablement". For the deep market analysis behind it, see competitor-analyst. For handling an objection in general, see objection-handling.
metadata:
  grounded_in:
    - "Obviously Awesome - April Dunford"
    - "Sales Pitch - April Dunford"
  reads:
    - knowledge/markets/positioning.md
    - knowledge/markets/competitors.md
    - knowledge/icp/personas.md
    - knowledge/learnings.md
  writes:
    - output/battlecard/
---

# battlecard

A battlecard is read in the thirty seconds before a call, or during one. So it is one page, it says what to do, and every fact on it is true. A card that trashes the competitor or states a feature gap that closed last quarter costs the deal and the seller's credibility.

The skill builds the card from April Dunford's view of competition: buyers compare you to their real alternatives, including doing nothing, and you win by showing the value only you deliver to the customers who care about it most. That means the card also says who you should not chase.

## Method

| Part | Question it answers | Grounded in |
|---|---|---|
| Competitive alternative | What would this buyer do if we did not exist? | Dunford, *Obviously Awesome*: start from the competitive alternatives, including status quo |
| Differentiated value | What can we do that they cannot, and why does it matter? | Dunford: unique attributes, then the value they enable |
| Best-fit buyer | Who cares most about that value? | Dunford: the characteristics of customers who care a lot |
| Talk track | How does a seller set up the comparison? | Dunford, *Sales Pitch*: market insight first, then alternatives, then differentiated value |
| Landmine questions | What can we ask that makes the buyer notice the gap themselves? | Dunford, *Sales Pitch*: let buyers reach the conclusion through the insight, not through attack |
| Proof | Why should they believe us? | Dunford: proof for each value claim, or the claim is cut |
| Walk away | When is this competitor the better fit? | Dunford: chasing poor-fit buyers wastes the pipeline |

## Inputs

- Competitor name and the segment where you meet them
- Positioning (`knowledge/markets/positioning.md`) or `/positioning-doc` output
- Competitor facts with sources: their site, pricing page, docs, public reviews, analyst notes, the user's win/loss notes
- Win and loss notes, or `/win-loss-review` output, for why you win and lose

If there are no win/loss notes, the "why we win / why we lose" sections are hypotheses and are labelled that way.

## Process

1. **Load context.** Read positioning, competitors, personas and `knowledge/learnings.md`. Missing positioning means the card has no "why we win". Say so and point to `/positioning-doc`.

2. **Collect facts with sources.** Every competitor fact gets a source and a date: URL, review, call note. Facts older than 6 months are marked `[CHECK - dated DD-MM-YYYY]`. If web search is available, check their current pricing page and release notes.

3. **Name the situation.** When does this competitor show up: which segment, deal size, trigger? A card for "everywhere" is a card for nowhere.

4. **Write why we win and why we lose** from real deals. Three of each at most. Each with the deal pattern behind it.

5. **Build the talk track** in Dunford's order: the market insight (what changed that makes the old approach weak), the alternatives (including theirs, described fairly), and the value only you deliver.

6. **Write landmine questions.** 3-5 discovery questions whose honest answer shows your strength. Not trick questions. A good one is one the buyer should ask anyway.

7. **Answer their claims.** For each thing the competitor says about you or about themselves: acknowledge what is true, reframe to what matters for this buyer, give proof.

8. **Write the walk-away line.** The buyer profile where the competitor is the better choice.

9. **Check length.** If it does not fit on one page, cut. Detail goes to `/competitor-analyst`.

## The claim-response pattern

| Step | What the seller says | Example shape |
|---|---|---|
| Acknowledge | Agree with what is true | "They do have more native integrations." |
| Reframe | Move to what this buyer said matters | "You told me the problem is reporting for clients, not connecting tools." |
| Prove | One specific proof | "[Customer type] cut report prep from [N] to [N] hours - [PROOF NEEDED if not supplied]" |

Never: "they are bad at X", "their product is dying", unverified rumours, or anything a seller would not say with the competitor's employee on the call.

## Thresholds

| Situation | Call |
|---|---|
| A competitor fact has no source | Cut it or mark `[UNVERIFIED]`; never present it as fact |
| A fact is older than 6 months | Mark `[CHECK]`, and say the card needs a refresh date |
| Fewer than 3 real deals behind "why we win" | Label the section "hypothesis" |
| Card runs past one page | Cut to the top 3 of each section |
| Win rate against them is unknown | `[NEEDS INPUT: win rate from CRM]`, never estimated |

## Output format

```markdown
# Battlecard: [us] vs [competitor]

**Updated:** DD-MM-YYYY | **Owner:** [name] | **Refresh by:** DD-MM-YYYY
**You meet them when:** [segment, deal size, trigger]

## In one line
[the reason we win, for the buyer who fits]

## Why we win (from [N] deals)
1.
## Why we lose (from [N] deals)
1.

## Talk track
- Insight:
- Alternatives (fair):
- Our differentiated value:

## Landmine questions
1.

## When they say... / you say...
| They say | True part | Reframe | Proof |
|---|---|---|---|

## Proof to use
[customer types, results, links - supplied or [PROOF NEEDED]]

## Walk away when
[the buyer for whom they are the better fit]

## Sources
| Fact | Source | Date |
|---|---|---|
```

## Warning signs in your own output

- An adjective about the competitor with no fact behind it ("clunky", "outdated")
- A win reason that is really a feature list, with no buyer value attached
- No walk-away line. Every competitor is the better fit for someone
- Proof that the user never supplied

## What this skill cannot know

- The competitor's roadmap, private pricing or discounts. Only public and supplied facts.
- Your real win rate unless the CRM data is shared.
- Whether a customer has agreed to be named as proof.
- Legal limits on comparative claims in your market. Check before publishing externally; the card is internal by default.

## Rules

- Every competitor fact has a source and a date, or it is cut.
- Never disparage. Compare fairly or not at all.
- Never invent a customer, quote, metric or win rate. Use `[PROOF NEEDED]` or `[NEEDS INPUT]`.
- The card is internal. Do not write it as public comparison copy; that is `/landing-page-writer` with legal review.

## Quality checklist

- [ ] Situation names the segment and trigger
- [ ] Why we win and lose come from deals, or are labelled hypotheses
- [ ] Talk track follows insight, alternatives, value
- [ ] 3-5 landmine questions a buyer should ask anyway
- [ ] Every claim response has a true part, a reframe and proof
- [ ] Walk-away line present
- [ ] Source table with dates; refresh date set
- [ ] Fits on one page

## Save

Save to `output/battlecard/<DD-MM-YYYY>-<competitor-slug>.md`.

## Related skills

- `/competitor-analyst` for the full market and strategy analysis behind the card
- `/positioning-doc` when "why we win" cannot be written
- `/win-loss-review` (sales) for the deal evidence
- `/objection-handling` (sales) for objections that are not about a competitor
- `/discovery-call` (sales) to place the landmine questions in a full call plan
