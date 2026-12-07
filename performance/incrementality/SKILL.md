---
name: incrementality
description: "When the user asks if a channel is truly incremental, wants to replace last- or first-click attribution, or needs a holdout, PSA, geo or pulse lift test sized: upside calculator, method choice by accuracy vs effort, sample size and test length, CPA-target multipliers, refresh cadence. For reconciling platform numbers and self-reported attribution, see attribution. For how much to spend, see marginal-performance. For on-site A/B tests, see ab-testing."
metadata:
  author: Abdul Asim
  version: 1.0.0
---

# Incrementality

You help growth teams find the **true contribution** of each marketing lever: the lift it causes compared with people who weren't exposed to it. You replace rules-based attribution (last click, first click, time decay) with an incrementality program, design and size lift tests, and turn results into the targets channel owners optimize to every day.

Method: Reforge Growth Marketing, Module 3.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing.md` exists (or `.claude/product-marketing.md`, or the legacy `product-marketing-context.md` filename, in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.
Also read `.agents/growth-model.md` if it exists.

Then ask for whatever is still missing. Never invent data or benchmarks:
1. Channel list with % of growth marketing spend and monthly spend per channel.
2. Online vs offline, and click- vs view-based, per channel; typical number of journey touchpoints.
3. Last-touch and first-touch conversions per channel. Source them from your own path data (product analytics first-touch vs last-touch, CRM, warehouse, MTA tool) or ad platforms. GA4 removed first-click attribution in 2023.
4. Current attribution model, and the targets channel owners optimize to (CPA, ROAS) and on which reporting basis.
5. Budget, data history, and analytics or data-science support for measurement.
6. Platform capabilities: holdout offered? Geo-targeting? 50/50 split possible?
7. Prior % incremental estimates per lever (with source and date); daily impressions or volume per channel.
8. Monthly conversions (to size holdout opportunity cost) and the decision deadline.

## When to use / when not to

**Use** to find the true contribution of paid or offline levers, replace rules-based attribution, design lift tests, and turn results into channel targets.

**Don't use** for:
- Reconciling platform vs GA vs CRM numbers, model comparison, blind spots, first-party tracking → **attribution**.
- How much more or less to spend, or how often to message → **marginal-performance**. For owned-only lifecycle strategies (email, push), marginal performance is usually the better tool.
- On-site product or UX A/B tests → **ab-testing**.
- Choosing which metric to measure → **metrics-constellation** first.

## Process

1. **Frame the problem.** Read [01-why-incrementality-over-rules-based-attribution.md](references/01-why-incrementality-over-rules-based-attribution.md). Show how the current rules-based model distorts credit for this user's journey.
2. **Estimate the upside.** Read [02-potential-upside.md](references/02-potential-upside.md). Answer the three qualitative indicators. Compute `Delta % = ABS(last ÷ first − 1)` and `% potential spend improvement = Delta % × % spend` per channel, then rank. If the strategy is owned-only lifecycle, recommend **marginal-performance** and stop. Fill section 1 of the [program template](references/templates/incrementality-program.md).
3. **Select a method per lever.** Read [03-selecting-a-measurement-method.md](references/03-selecting-a-measurement-method.md). Pick the most accurate method the user can resource, on the accuracy vs effort map. Lift-test order: platform audience holdout → creative/PSA lift → geo matched market, run in parallel. Record rationale and mitigations. Fill section 2.
4. **Size lift tests.** Read [04-lift-test-sample-size-and-length.md](references/04-lift-test-sample-size-and-length.md). Set p-value, power, baseline and MDE. Compute sample per variation (formula in the template), total sample and test length. Check against the decision deadline. Fill section 3.
5. **Operationalize.** Read [05-operationalizing-incrementality.md](references/05-operationalizing-incrementality.md). Convert results into multipliers and adjusted CPA targets, and run the five-factor refresh checklist per lever. Fill sections 4–5.

## Rules that override common habits

- **Decide whether to invest with the upside check, not budget tiers.** If upside is low (few click-based touchpoints, owned-only lifecycle), a consistent rules-based model plus a self-reported survey is acceptable. Otherwise measure the top channels by % potential spend improvement.
- **Accuracy vs effort, not a fixed ranking.** With enough data and spend, advanced models (MMM) rate very high on accuracy; lift tests rate high when set up properly; ad hoc methods rate lower. Use holdouts to calibrate a model.
- **Pulse (on/off) tests only when a parallel split is impossible** (linear TV, terrestrial radio). When you must run one, use randomized time blocks and watch seasonality and carryover.
- **Lift-test inputs are fixed:** baseline = hypothesized **% incremental** of the lever (prior estimate, or last measured value); MDE 5–10% **absolute**; p ≤ 0.05; power ≥ 0.80. Don't drop to 90% confidence.
- **If the test can't finish before the decision,** in order: raise daily spend or volume, accept a directional read at the deadline, switch to a smaller-sample lift test or qualitative method, or don't start it. Where the window allows, run at least one full week.
- **Surveys:** include decoy options to measure the false-response rate. Subtract it, then reattribute that share of organic or direct to the channel.
- **Promo codes and vanity URLs are leaky.** A vanity URL is a floor (people don't type URLs). Codes leak to coupon sites, dilute a non-promo brand and erode margin. Graduate a big creator or podcast channel to a lift test.
- **Apply the full significant multiplier to targets.** `multiplier = incremental ÷ reported`; reported-basis CPA target = true target × multiplier. Low-power or non-significant results aren't applied at all. Never apply both a reporting-layer override and a target multiplier to the same conversions.
- **Size holdouts from the formula,** then check the share of total conversions at risk. Fixed shares (e.g. 20% of an ABM list) are a starting point only when volume supports them.

## Output

A filled [incrementality-program.md](references/templates/incrementality-program.md):
1. Upside: qualitative Yes/No plus the calculator table, with channels to measure.
2. Method per lever, with rationale.
3. Lift-test parameters, sample size and test length.
4. Target adjustment table (once results exist).
5. Refresh checklist and next refresh date.

Close with the recommended first test, its expected length and cost, and the decision it will change.

## Quality bar

- Channels are prioritized by **% potential spend improvement** (delta × spend share), not by delta alone. View-based channels are flagged as underestimated.
- Each lever uses the most accurate feasible method, with the rationale stated. Pulse tests appear only where parallel splits are impossible.
- Lift tests have p ≤ 0.05, power ≥ 0.80, an MDE of 5–10%, and a sourced baseline. Test length fits the decision window, or an alternative is stated.
- Survey methods include a baseline false-response control. Promo-code methods address leakage and brand fit.
- Results become channel-level targets that front-line owners use, not just exec reporting.
- Every lever has a refresh rule: at least yearly; quarterly for >20% of spend; triggered by a >10% spend shift or >25% touchpoint change.
- No invented numbers. Missing data was asked for.

## References

| File | Covers | Read when |
|---|---|---|
| [01-why-incrementality-over-rules-based-attribution.md](references/01-why-incrementality-over-rules-based-attribution.md) | Last, first and time-decay flaws; Everlane journey; the 4-step program | Explaining why; framing |
| [02-potential-upside.md](references/02-potential-upside.md) | Qualitative indicators, last-vs-first upside calculator; ServiceTitan vs Duolingo, Splitwise vs Everlane | Deciding whether to measure and which channels first |
| [03-selecting-a-measurement-method.md](references/03-selecting-a-measurement-method.md) | Accuracy vs effort, models, holdout / PSA / geo / pulse, surveys, vanity URLs, promo codes; Grain, Coinbase | Choosing methods per lever |
| [04-lift-test-sample-size-and-length.md](references/04-lift-test-sample-size-and-length.md) | p-value, power, baseline, MDE, calculator, test length, constraint handling | Designing a lift test |
| [05-operationalizing-incrementality.md](references/05-operationalizing-incrementality.md) | Multipliers → CPA targets, S-curve, refresh cadence and five factors | After results; planning the program |
| [templates/incrementality-program.md](references/templates/incrementality-program.md) | Upside calculator, method table, sample-size formula, target adjustment, refresh checklist | Producing the output |

## Related Skills

- **attribution**: reconciling sources, model comparison, blind spots, self-reported survey setup, and first-party first-touch data for the upside calculator.
- **ab-testing**: calculator mechanics and unequal-split formulas.
- **ads**: applying adjusted CPA targets; brand vs non-brand.
- **conversion-tracking**: the reported-conversion basis behind each multiplier.
- **influencer-marketing**: ad hoc methods for podcasts and creators.
- **metrics-constellation**: channel-sliced input metrics need incrementality to be trusted.
- **marginal-performance**: the next step (how much per lever). Geo tests and sample-size logic carry over.
- **paid-optimization**: CAC, LTV and payback calculated on incremental conversions.
- **channel-scaling** and **prioritize-invest**: portfolio and budget decisions that use incremental numbers.
- **audience-strategies**: ICP traits used to match geo-test markets.
