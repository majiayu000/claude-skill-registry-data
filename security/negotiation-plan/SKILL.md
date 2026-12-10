---
name: negotiation-plan
description: Prepare for a commercial negotiation with a customer or partner. Produces interests versus positions for both sides, BATNA for both sides, the likely ZOPA, a give-get trade list, a walk-away point, an opening, and a concession plan with calibrated questions and labels for the table. Use when the user says "prepare for a negotiation", "negotiation plan", "price negotiation prep", "they want a discount", "contract negotiation", "renewal negotiation", "what is my BATNA", "what can I trade", "walk-away point", "how do I counter this", "procurement is pushing back", or "plan my concessions". Never invents the counterpart's numbers or alternatives. For objections during the deal, see objection-handling. For the written proposal, see sales-proposal. For deal health before negotiating, see deal-qualification.
metadata:
  grounded_in:
    - "Getting to Yes - Roger Fisher and William Ury"
    - "Never Split the Difference - Chris Voss"
  reads:
    - the deal context, current offer, and the counterpart's stated asks (provided by the user)
    - the user's own price floor, costs and authority limits (provided by the user)
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
  writes:
    - output/negotiation-plan/
---

# negotiation-plan

Prepares the user for a specific negotiation before they sit down. The failure this skill prevents is walking in with a number and no map: no sense of what the other side needs, no alternative, no list of things to trade, and no point at which to stop.

The output is a plan the user can hold in one hand: where the deal can land, what to ask for, what to give, and when to leave.

## The method

| Part | What it does | Grounded in |
|---|---|---|
| Interests over positions | Behind every stated position sits an interest. Negotiate the interests | Fisher and Ury, *Getting to Yes* |
| BATNA | Know the best alternative if no deal is reached, for both sides. It sets the walk-away point | Fisher and Ury |
| Options for mutual gain | Invent options before deciding, so the pie grows before it is split | Fisher and Ury |
| Objective criteria | Anchor the outcome in something neither side controls, such as a benchmark or past precedent | Fisher and Ury |
| ZOPA | The zone where both sides prefer a deal to their alternative. Follows from the two BATNAs and reservation values | Standard negotiation analysis, built on Fisher and Ury's BATNA |
| Tactical empathy | Show you understand their position and feelings, which moves them without conceding anything | Voss, *Never Split the Difference* |
| Mirrors, labels, calibrated questions | Short tools that draw information out and put the problem on the counterpart | Voss |
| Accusation audit | Say the worst things they might think first, to defuse them | Voss |
| Structured concessions | Make concessions smaller and smaller, and pair each with a get | Voss, the Ackerman-style bargaining ladder |

## Process

1. **Load context.** Read what the user gave. Read `knowledge/markets/positioning.md` for value points and `knowledge/icp/personas.md` for the counterpart's role. If the user has not given their own floor (the lowest price, the longest payment terms, the heaviest discount they will accept), stop and ask for it. Everything else depends on it. If a number is not provided, write `[NEEDS INPUT: ...]` and carry on with the structure.

2. **State the negotiation in one line.** What is being negotiated, with whom, by when, and who decides on each side.

3. **Map interests and positions** for both sides. See below.

4. **Set both BATNAs.** The user's BATNA is real alternatives, not hopes. The counterpart's BATNA is inferred and must be labelled as inferred.

5. **Estimate the ZOPA.** Only from numbers given.

6. **Build the give-get list.**

7. **Set the walk-away point, target and opening.**

8. **Write the concession plan** and the table language.

9. **Rehearse the hard moments**: the three things the counterpart is most likely to say, with a response for each.

10. **Save** the file.

## Interests versus positions

A position is what they say they want ("15 percent off"). An interest is why ("my boss asked me to show savings this quarter"). Build a table:

| Side | Position (said) | Likely interest (why) | Evidence |
|---|---|---|---|

Tag each interest as STATED (they said it), OBSERVED (from their behaviour) or INFERRED (your guess). Never present INFERRED as fact. For every position, list at least one other way to satisfy the same interest. That list is the raw material for trades.

## BATNA and walk-away

| Side | Best alternative if no deal | Strength | Source |
|---|---|---|---|

- The user's BATNA must be a specific, available option: another customer, another channel, a smaller deal, doing nothing. If the user's only alternative is "nothing", say so plainly, because the user then negotiates from weakness and the plan must be adjusted.
- The counterpart's BATNA is inferred: a competitor, the status quo, building in-house. Mark it INFERRED and list how to learn it at the table with a calibrated question.
- **Walk-away point:** the worst terms the user would accept, set from the BATNA and decided before the meeting. If the user has not set one, flag it as the first decision to make. Write it down. A walk-away point set during the meeting is not a walk-away point.

## ZOPA

If both sides' reservation values are known or estimated, the ZOPA is the range between them. Show it as a simple line: user's floor, counterpart's estimated ceiling. Three cases:

- **Overlap exists:** the deal is possible, the fight is about where in the range.
- **No overlap:** a deal on price alone is impossible. The plan must change the shape of the deal (term, scope, payment timing, volume) or accept no deal.
- **Unknown:** the counterpart's reservation value is not known. Say so. Do not invent it. Use calibrated questions to find it.

## Give-get list

List every item that could move, with its cost to the user and its value to the counterpart. The best trades cost you little and are worth a lot to them.

| Item | Cost to us | Value to them | Give or get | Trade for |
|---|---|---|---|---|

Typical items: price, discount tied to volume, contract length, payment timing, scope, support level, reference rights, case study rights, notice period, pilot terms. Include only items the user can actually offer. Never give without a get. A concession with nothing in return teaches the counterpart to ask again.

## Opening, target and concessions

- **Target:** the outcome the user is aiming for.
- **Opening:** where to start, set so that the concessions still land on the target. If the user opens at the target, there is no room to concede.
- **Concession ladder:** each concession smaller than the last, each paired with a get, ending on a non-round figure so the counterpart reads it as the floor. Do not state concession amounts the user has not approved. Propose a shape, such as four steps of shrinking size, and fill the numbers only from the user's own floor and target.
- **Authority:** who can say yes on each side. If the person at the table cannot decide, plan for the second round.

## At the table

Provide short lines in the user's voice for each of these. Keep them plain.

- **Mirror:** repeat the last one to three words they said as a question, to invite more. "Fifteen percent?"
- **Label:** name the feeling. "It sounds like the budget is under pressure this quarter."
- **Calibrated question:** start with how or what, so the problem becomes theirs. "How am I supposed to get that approved on my side?" "What would make this work for you?"
- **Accusation audit:** open the hard conversation by saying the worst. "You probably think we are going to hold on price whatever you say."
- **Objective criteria:** "What benchmark are you using for that figure?"

Avoid questions that start with why, they sound like blame. A calibrated question never asks for a yes or no.

## Output template

```markdown
# Negotiation plan: [counterpart / deal]

**One line:** [what, with whom, by when, who decides on each side]
**Our floor:** [given | NEEDS INPUT] | **Counterpart numbers:** [given | inferred | unknown]

## Interests and positions
[table]

## BATNA
[table, our walk-away point stated]

## ZOPA
[overlap, no overlap or unknown, with the reason]

## Give-get list
[table]

## Target, opening, concessions
[numbers only from the user, the rest as NEEDS INPUT]

## Likely hard moments
1. They say: [x] | We say: [label or calibrated question] | We hold: [y]

## At the table: lines to use
[mirrors, labels, calibrated questions]

## What we still need to learn
[each as a calibrated question to ask]

## What I could not assess
[each as NEEDS INPUT]
```

## Anti-patterns

- Setting the opening and walking away points at the same number.
- Treating the counterpart's BATNA as known.
- Giving a discount with no get.
- Trading on price alone when term, scope and timing are also available.
- Treating what the counterpart says they want as the thing they need.
- Using the tools of Voss as tricks. Mirrors and labels only work when the user listens to the answer.
- Inventing a "typical" discount or market price. Use a benchmark the user supplies or mark it `[NEEDS INPUT: benchmark]`.
- Negotiating against a deadline without checking whose deadline it really is.

## What this skill cannot know

- The counterpart's real alternatives, budget or authority.
- Whether the user's floor is commercially sensible. It structures the user's decision, it does not make it.
- Legal, tax or regulatory terms in a contract. Those need counsel.
- Cultural or personal factors in the room. It plans from what was reported.
- How the other side will react. A plan is a preparation, not a prediction.

## Quality checklist

- The user's floor and walk-away point are stated, or the plan stops with `[NEEDS INPUT]`
- Every counterpart interest is tagged STATED, OBSERVED or INFERRED
- The counterpart's BATNA is labelled INFERRED unless the user has evidence
- ZOPA is based only on numbers given, with the unknown case written out
- Every give in the list has a matching get
- No price, discount percentage or benchmark appears that the user did not supply
- Opening leaves room above the target for concessions
- At least three hard moments are rehearsed with a response
- Table lines use how or what questions, not why

## Save

Save to `output/negotiation-plan/<DD-MM-YYYY>-<slug>.md`, for example `output/negotiation-plan/09-12-2026-renewal-procurement.md`.

## Related skills

- `/objection-handling` for responses to specific objections raised during the deal
- `/sales-proposal` for the written proposal that opens or follows the negotiation
- `/deal-qualification` to check the deal is real, and the buyer is engaged, before negotiating
- `/account-plan` when the negotiation sits inside a longer account relationship
