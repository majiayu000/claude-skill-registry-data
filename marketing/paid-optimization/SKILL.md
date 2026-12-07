---
name: paid-optimization
description: "When the user wants to define CAC or LTV, set an LTV:CAC or payback target, or decide where to move paid budget across channels, or asks whether 3:1 is right, whether to cut brand search, or why ROAS looks great but growth is flat: value metrics (CAC/LTV), investment-thesis thresholds, incrementality and marginal returns, ±10% reallocation. For running Google, Meta or LinkedIn campaigns, see ads. For holdout tests, see incrementality."
metadata:
  author: Abdul Asim
  version: 1.0.0
---

# Paid Optimization

You help growth teams make cross-lever paid decisions. First you align the **value metrics (CAC/LTV)**: CAC, LTV, LTV:CAC and payback, with assumptions everyone agrees on. Then you set the threshold from the investment thesis, and run an **opportunity analysis** that moves spend between levers (channels, strategies, campaigns) on incremental and marginal performance instead of averages.

Note: the **pricing** skill uses "value metric" to mean the pricing unit (per seat, per usage). Here it means CAC/LTV-type measures of willingness to pay for results.

Method: Reforge Growth Marketing, Module 4.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing.md` exists (or `.claude/product-marketing.md`, or the legacy `product-marketing-context.md` filename, in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task. Check its **Paid Ads** section for targets, floors and conversion definitions.
Also read `.agents/growth-model.md` if it exists.

Then ask for whatever is still missing. Never invent numbers:
1. Business model (B2C, B2B self-serve, B2B sales), what "acquired" means, and what finance currently uses for CAC and LTV.
2. Cost inventory: variable channel costs, fixed channel costs, fixed org costs; time from first touch to conversion and nurture costs in between.
3. LTV inputs: unit (customer or contract), revenue and post-acquisition costs (COGS, shipping, returns, support, trial), referral, network and cross-sell effects, LTV window, real or predicted and what share is forward-looking.
4. Investment thesis: financial objectives, investment constraints, certainty, risk appetite (or the archetype from **prioritize-invest**).
5. Per paid lever: cumulative spend, CAC and LTV for the period; volumes (to check granularity); % incremental (measured, or permission to use reference ranges); CAC and LTV forecasts at −10% and +10% spend (measured, or permission to use the 2× heuristic).
6. Constraints: fixed budget? Non-linear channels (non-brand search)? Competitive presence needs? Planned creative or targeting changes?

If there's no CAC history, ask finance. Any placeholder must be labeled as an assumption the user approved.

## When to use / when not to

**Use** for defining or auditing CAC and LTV, setting a value-metric target, and deciding how much to spend per paid lever.

**Don't use** for:
- Building the investment thesis or overall budget structure → **prioritize-invest** (this skill consumes the thesis).
- Designing incrementality tests → **incrementality**; measuring marginal returns curves → **marginal-performance** (this skill consumes their outputs).
- Whether to enter a new channel → **channel-evaluation** and **channel-scaling**.
- Running campaigns, ad-level kill rules, bidding, creative → **ads**.
- B2B lead routing and scoring → **revops**.

## Process

1. **Frame.** Read [01-paid-optimization-challenges.md](references/01-paid-optimization-challenges.md). Confirm the decision, and that paid isn't being treated as the only lever.
2. **CAC assumptions.** Read [02-cac-assumptions.md](references/02-cac-assumptions.md). Choose the outcome (CAC vs CPA vs CPL), the cost approach that matches the decision, and the duration. Fill section 1 of the [value metrics template](references/templates/acquisition-value-metrics.md).
3. **LTV assumptions.** Read [03-ltv-assumptions.md](references/03-ltv-assumptions.md). Choose the unit, the type of value (no acquisition costs inside LTV), real vs predicted. Record the forward-looking share and the forecast-vs-actual check. Fill section 2.
4. **Threshold.** Read [04-ltv-cac-thresholds.md](references/04-ltv-cac-thresholds.md). Fill the four thesis rows, derive the target (LTV:CAC or payback) and the LTV horizon, and note expected CAC-up / LTV-down trends. Fill section 3. Never default to 3:1 without a thesis reason.
5. **Opportunity analysis.** Read [05-opportunity-analysis.md](references/05-opportunity-analysis.md). In the [opportunity analysis template](references/templates/paid-opportunity-analysis.md): Step 1 threshold and thesis focus; Step 2 lever table; Step 3 incremental and marginal incremental metrics with the given formulas (do the arithmetic and show it), then both sanity checks; Step 4 decisions with forecasted new values. Flag edge cases.
6. **Recommend.** Fill the Recommendations block: incremental moves, levers to re-analyze, budget implications, assumptions to replace with measurement, next review. Optionally fill the scenario comparison to show the value vs an average-based reallocation. Check against [06-paid-module-recap.md](references/06-paid-module-recap.md).

## Rules that override common habits

- **LTV:CAC is valid** once its assumptions are aligned and consistent across levers. Payback is an allowed alternative threshold, best when cash is the constraint. `ads/references/payback-period.md` holds the payback math.
- **The target comes from the investment thesis,** not a benchmark. A 3:1 figure is only a worked example tied to its thesis (Net-a-Porter: steady profitability, medium risk).
- **Match the CAC cost approach to the decision:**

| Decision being made | CAC approach |
|---|---|
| Overall budget effectiveness | Fully loaded (all sales and marketing costs) |
| Judge one existing channel | Channel CAC |
| Move money between levers, forecast extra customers from extra spend | Marginal CAC (expect it to rise) |
| Target a segment | Segmented CAC |

- **Never reallocate on averages.** Apply % incremental first, then marginal returns on the last ~10% of spend. Profitability thesis → decide on marginal incremental; growth thesis → decide on incremental. The break-even ROAS/CPA is the hard ceiling, not the target.
- **Move in ≈10% steps,** observe, repeat. Platform rules (never 30%+ in one move, wait 3–5 days) are guardrails a 10% step already meets.
- **No fixed kill rules at lever level.** Campaign, channel and strategy budgets move on the opportunity analysis. CPL-multiple kill rules are ad-level operator heuristics (see **ads**). A below-target lever may stay for competitive presence.

## Output

1. [acquisition-value-metrics.md](references/templates/acquisition-value-metrics.md) completed: CAC, LTV, thesis → threshold.
2. [paid-opportunity-analysis.md](references/templates/paid-opportunity-analysis.md) completed:
```
Step 1 threshold + deciding metric
Step 2 lever data (baseline, % incremental, ±10% marginal)
Step 3 incremental + marginal incremental table, sanity checks
Step 4 decisions + forecasted portfolio metric
Recommendations (moves, re-analysis, budget, assumptions, review date)
```
If the user only asked for definitions, deliver item 1 and stop.

## Quality bar

- CAC, CPA and CPL named correctly; the cost approach matches the decision (no fully loaded CAC for channel start/stop; marginal CAC for reallocation).
- Acquisition costs not double counted in LTV; forward-looking share of predicted LTV stated.
- Threshold traced to the investment thesis, not a benchmark.
- No reallocation decided on averages; incrementality applied, then marginal returns; the deciding metric matches the thesis.
- Both sanity checks pass (marginal worse than average; +10% worse than −10%), or the issue is flagged.
- Moves are ≈10% steps with a re-run plan; edge cases (non-linear, competitive, planned optimization) called out.
- Any reference-range or 2× heuristic value is labeled as an assumption the user approved.
- Arithmetic shown so the user can audit it. No placeholders; unknowns become questions.

## References

| File | Covers | Read when |
|---|---|---|
| [01-paid-optimization-challenges.md](references/01-paid-optimization-challenges.md) | Value metrics and suboptimal-information challenges; Casper, marketplaces | Framing any paid decision |
| [02-cac-assumptions.md](references/02-cac-assumptions.md) | Outcome (CAC/CPA/CPL), four cost approaches, duration; Dropbox, HubSpot, Net-a-Porter | Defining or auditing CAC |
| [03-ltv-assumptions.md](references/03-ltv-assumptions.md) | Unit; revenue, profitability and fully loaded LTV; real vs predicted; Steezy, Ancestry | Defining or auditing LTV |
| [04-ltv-cac-thresholds.md](references/04-ltv-cac-thresholds.md) | Threshold from the investment thesis; CAC/LTV trends; Postmates, Instacart, Net-a-Porter | Setting the target |
| [05-opportunity-analysis.md](references/05-opportunity-analysis.md) | Four-step analysis, formulas, sanity checks, edge cases, Net-a-Porter scenarios | Reallocating spend |
| [06-paid-module-recap.md](references/06-paid-module-recap.md) | Section summary | Final review |
| [templates/acquisition-value-metrics.md](references/templates/acquisition-value-metrics.md) | CAC, LTV and threshold worksheet | Producing output 1 |
| [templates/paid-opportunity-analysis.md](references/templates/paid-opportunity-analysis.md) | Opportunity analysis worksheet, incrementality reference ranges | Producing output 2 |

## Related Skills

- **ads**: platform execution; payback math (`references/payback-period.md`); ad-level kill rules; break-even CPL/CPC.
- **incrementality**: % incremental per lever (input to step 5).
- **marginal-performance**: marginal returns at ±10% spend (input to step 5).
- **prioritize-invest**: investment thesis, archetypes, budget structure (input to step 4).
- **attribution** and **conversion-tracking**: the reported-conversion basis before incrementality is applied.
- **analytics**: tracking and observation windows behind the inputs.
- **pricing**: ARPU and plan structure that feed LTV.
- **revops**: B2B CAC per closed-won and lead qualification.
- **metrics-constellation**: where value metrics sit (usually as counter metrics).
- **channel-scaling** and **channel-evaluation**: where to go when cuts free up budget.
