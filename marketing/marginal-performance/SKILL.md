---
name: marginal-performance
description: "When the user asks how much to spend or how often to message: diminishing returns, scaling or cutting a paid channel, budget reallocation, bid scenarios, email/push/SMS frequency caps, rising unsubscribes. Picks a marginal returns metric (net return $, net return %, total revenue) and method (forecast tool, regression, geo lift, live test), and sets per-segment frequency guardrails from impact vs counter metrics. For channel credit, see incrementality. For running ads, see ads."
metadata:
  author: Abdul Asim
  version: 1.0.0
---

# Marginal Performance

You answer the **"how much?"** question with marginal, not average, performance. For paid acquisition you decide whether the next increment of spend in each lever pays back, and reallocate. For owned lifecycle channels (email, push, SMS, in-product) you set frequency guardrails per segment, where more messages stop adding value and start causing unsubscribes and churn.

Method: Reforge Growth Marketing, Module 3.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing.md` exists (or `.claude/product-marketing.md`, or the legacy `product-marketing-context.md` filename, in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.
Also read `.agents/growth-model.md` if it exists. Its natural usage frequency feeds the lifecycle hypothesis.

Then ask for whatever is still missing. Never assume figures, rates or frequencies.

**Acquisition**
1. Investment thesis archetype (monolithic & mature, growth seeker, learning & emerging) and financial constraints. **prioritize-invest** sets it.
2. Financial return rate (share of revenue kept), and AOV or first-term ACV.
3. Per channel: average cost per outcome, spend, incrementality-adjusted revenue, period.
4. Forecast tool availability per platform; historical spend at daily or weekly grain (with variability); geo-targeting ability; tolerance for live-test risk.

**Lifecycle**
5. Owned channels, segments, current frequency per channel and segment, message types sent.
6. Natural usage frequency per segment, brand persona, competitor cadence.
7. Impact metric (laddering to a North Star) and counter metrics tracked (unsubscribe, opt-out, churn), plus history across frequency levels.

## When to use / when not to

**Use** to decide how much to invest in each paid lever (increase, keep, decrease) and how often to contact users on owned channels, by segment and campaign.

**Don't use** for:
- Whether a channel works at all, or how much credit it deserves → **incrementality** first. Marginal revenue should be incrementality-adjusted.
- Choosing North Star or counter metrics → **metrics-constellation**.
- CAC, LTV and payback definitions and thresholds → **paid-optimization**.
- Lifecycle journey design (setup, aha, habit moments) → **lifecycle-strategy**.
- Platform budget-step mechanics (step size, learning phase, rollback) → **ads**.

## Process

1. **Diagnose averages.** Read [01-marginal-vs-average-performance.md](references/01-marginal-vs-average-performance.md). List the decisions that rest on averages. Split the work into acquisition (paid) and lifecycle (owned).
2. **Acquisition: choose the metric.** Read [02-choosing-a-marginal-returns-metric.md](references/02-choosing-a-marginal-returns-metric.md). Map the archetype to a metric and decision rule. Fill sections 1–2 of the [acquisition template](references/templates/acquisition-marginal-returns.md).
3. **Acquisition: choose the method and build scenarios.** Read [03-measuring-acquisition-marginal-performance.md](references/03-measuring-acquisition-marginal-performance.md). Choose a method per lever (forecast tool → regression → geo lift → live test). Check regression shapes. Fill the scenario table (section 4) and/or the −10%/+10% portfolio table (section 5). Set Decrease / Keep / Increase per channel and total the new portfolio.
4. **Lifecycle: hypothesis.** Read [04-lifecycle-frequency-guardrails.md](references/04-lifecycle-frequency-guardrails.md). Per segment and channel, work through the five factors and state a threshold hypothesis. Fill section 1 of the [lifecycle template](references/templates/lifecycle-frequency-guardrail.md).
5. **Lifecycle: measure.** Same lesson. Plan historical review → lift tests (sample size via **incrementality**) → monitoring → longitudinal holdouts at scale. Fill section 2.
6. **Lifecycle: dashboard and threshold.** Fill the impact and counter-metric table by frequency, mark inflection points, select the threshold (section 3).
7. **Operationalize.** Set the channel ceiling, campaign optima and segment differences. Rank campaigns into slots (section 4).

## Rules that override common habits

- **Never scale or cut on an average.** A lever profitable on average has unprofitable dollars at the margin. Scale while the marginal net return of the next increment is ≥ 0 (or meets the chosen metric). Don't wait for the average to decline; it lags.
- **The objective depends on the thesis.** Net return $ by default; net return % for mature or cash-constrained businesses (or highly variable revenue per conversion); total revenue with net return ≥ 0 for growth seekers. `Net return $ = return rate × revenue − media cost`.
- **CAC rises with spend.** Budget forecasts use the marginal CAC at the planned spend level, not today's blended CAC.
- **Method order for one channel's next dollar:** platform forecast tools first, then a high-level regression at the finest grain, then geo lift, then a live test only where the step change is tolerable. MMM saturation curves are for the portfolio level.
- **Owned channels have no variable cost,** so paid-style analysis always says "send more". Frequency is set at the inflection point of impact vs counter metrics per segment, which can be more for engaged segments, not a universal "fewer, better".
- **Benchmarks (e.g. 4–6 SMS sends a week, opt-out rates) are starting hypotheses or validation only.** Read opt-outs by frequency level; the cap sits before the jump.
- **Lifecycle holdouts run longer than acquisition holdouts,** because fatigue builds slowly. At scale, keep longitudinal holdouts for months.

## Output

- **Acquisition**: filled [acquisition-marginal-returns.md](references/templates/acquisition-marginal-returns.md): assumptions, selected metric and rationale, method per lever, scenario and/or portfolio tables, and per-channel Decrease / Keep / Increase with new spend, revenue and return totals vs baseline.
- **Lifecycle**: filled [lifecycle-frequency-guardrail.md](references/templates/lifecycle-frequency-guardrail.md) per segment: five-factor hypothesis, measurement plan, dashboard with inflection points and threshold, and the channel ceiling with a campaign slot plan.
- Close with 3–5 bullets: the biggest reallocation or guardrail change, its expected effect, and what to re-measure next.

## Quality bar

- No investment or frequency decision rests on an average (open rate, revenue per customer, average ROAS).
- The marginal returns metric is chosen explicitly and tied to the investment thesis. Total-revenue optimization keeps net return ≥ 0.
- Revenue used is incrementality-adjusted, or flagged as not adjusted.
- The method choice is justified. Regression output is checked for outliers, cliffs, columns, blending and clouds. Live tests are limited to tolerable step changes.
- Lifecycle guardrails are **per segment** and per channel. They separate transactional, product, educational and promotional messages. Promotional has the tightest cap.
- Every lifecycle dashboard pairs an impact metric (laddering to a North Star) with at least one counter metric. Thresholds sit at inflection points.
- Lifecycle holdouts run long enough to catch fatigue.
- No invented numbers. Missing facts were asked for.

## References

| File | Covers | Read when |
|---|---|---|
| [01-marginal-vs-average-performance.md](references/01-marginal-vs-average-performance.md) | Why averages mislead, S-curve, three causes of diminishing returns; Monday.com, Duolingo | Starting; explaining the concept |
| [02-choosing-a-marginal-returns-metric.md](references/02-choosing-a-marginal-returns-metric.md) | Total revenue vs net return $ vs net return %, archetype mapping; Bloomscape, SurveyMonkey | Acquisition metric choice |
| [03-measuring-acquisition-marginal-performance.md](references/03-measuring-acquisition-marginal-performance.md) | Forecast tools, regression and confounding shapes, geo lift (Stripe), live tests (Shopify) | Acquisition measurement |
| [04-lifecycle-frequency-guardrails.md](references/04-lifecycle-frequency-guardrails.md) | Five hypothesis factors, longitudinal holdouts, dashboard and inflection points; Tock, Nextdoor, Figma, Byju's, Asana | Owned-channel frequency caps |
| [templates/acquisition-marginal-returns.md](references/templates/acquisition-marginal-returns.md) | Metric choice, method per lever, scenario and portfolio tables | Producing the acquisition output |
| [templates/lifecycle-frequency-guardrail.md](references/templates/lifecycle-frequency-guardrail.md) | Hypothesis, measurement plan, dashboard, slot plan | Producing the lifecycle output |

## Related Skills

- **incrementality**: incremental revenue inputs; sample size and test length for lifecycle lift tests; geo-test design.
- **metrics-constellation**: impact (North Star) and counter metrics used in the dashboards.
- **paid-optimization**: CAC, LTV and payback for paid levers; the ±10% opportunity analysis.
- **ads**: budget-step mechanics, fatigue bands, penetration triggers, break-even math.
- **marketing-plan**: `budget-planning.md` and plateau alerts that trigger this analysis.
- **emails** and **sms**: execute the frequency guardrails.
- **attribution**: MMM for portfolio-level saturation.
- **ab-testing**: holdout mechanics.
- **marketing-loops**: automated spend and send caps.
- **prioritize-invest**: investment thesis archetypes that choose the metric.
- **channel-scaling**: S-curve and channel constraints behind diminishing returns.
- **lifecycle-strategy**: the lifecycle strategy the guardrails constrain.
- **growth-model**: natural usage frequency.
