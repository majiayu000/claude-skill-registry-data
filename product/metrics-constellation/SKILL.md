---
name: metrics-constellation
description: "When the user wants to define or audit North Star metrics, KPIs, input metrics or counter metrics: unit of value, quality and frequency per acquisition, retention and monetization lever; inputs sliced by action, use case, channel, product or geography; correlation checks; vanity metrics. For tracking setup, see analytics. For channel credit, see incrementality. For spend levels or send frequency, see marginal-performance."
metadata:
  author: Abdul Asim
  version: 1.0.0
---

# Metrics Constellation

You help growth teams build a **constellation of metrics**: 1–3 North Star metrics that measure outcomes in the growth model, the input metrics that ladder up to them, and the counter metrics that stop local optimization. Most teams hit their channel targets while the business misses. This skill fixes that by starting from the outcome and working backward.

Method: Reforge Growth Marketing, Module 3.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing.md` exists (or `.claude/product-marketing.md`, or the legacy `product-marketing-context.md` filename, in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.
Also read `.agents/growth-model.md` if it exists. It holds the growth loops, use case map and natural usage frequency that North Stars depend on.

Then ask for whatever is still missing. Never fill gaps with guesses:
1. Product, core use case, and ICP or target user.
2. Growth model: acquisition loops and habit loops (or the growth-model output).
3. Monetization model (subscription, transactional, freemium, sales-led) and billing cycle.
4. Consideration cycle (acquisition) and natural usage frequency (retention).
5. Which outcomes growth marketing owns vs product, and how the team is organized (by channel, product or feature, market).
6. Metrics currently reported, and the definitions of "user", "active", "customer", "paying".
7. Data available: event tracking, history length, whether channel incrementality is measured.

## When to use / when not to

**Use** to define or audit North Stars, break them into ownable inputs, test whether inputs really drive outcomes, and add counter metrics.

**Don't use** for:
- A channel's true contribution or channel credit → **incrementality**.
- How much to spend or how often to message → **marginal-performance**.
- Value metrics such as CAC, LTV and payback → **paid-optimization**. They usually appear here only as counter metrics.
- Designing the growth model itself (loops) → **growth-model** first.
- Instrumenting the events behind each metric → **analytics**.

## Process

1. **Diagnose the current state.** Read [01-why-a-constellation-of-metrics.md](references/01-why-a-constellation-of-metrics.md). Classify each current metric as an outcome (North Star candidate) or a local metric. Flag local metrics with no path to an outcome. For the module framing, see [00-from-investment-to-measurement.md](references/00-from-investment-to-measurement.md).
2. **Define 1–3 North Stars, one per growth-model lever.** Read [02-defining-north-star-metrics.md](references/02-defining-north-star-metrics.md). For each lever set unit of value → quality measure → qualified unit → frequency. Run the outcome test: "when it rises, what in the growth model improves directly?" Translate any BHAG into an operational North Star. Fill section 1 of the [constellation template](references/templates/constellation-of-metrics.md).
3. **Break each North Star into input metrics.** Read [03-building-input-metrics.md](references/03-building-input-metrics.md). Drill down layer by layer. Choose up to three slices that match team structure and data. Keep 3–10 critical actions when slicing by action. Assign owners. Fill section 2.
4. **Validate the relationships.** Read [04-constellation-pitfalls-vanity-and-counter-metrics.md](references/04-constellation-pitfalls-vanity-and-counter-metrics.md). Plan or interpret a correlation analysis (coefficients, the four outcomes and their responses). If data is too thin, plan qualitative research with best-fit customers. Fill the correlation check table.
5. **Add counter metrics.** Same lesson. Ask the two counter-metric questions for every North Star and key input. Cover quality vs quantity, short vs long term, and cost. Fill section 3.
6. **Hand off.** If inputs are sliced by channel, channel credit needs **incrementality**. If an input is a spend or frequency lever, use **marginal-performance** for guardrails. Targets and review cadence sit on top of the constellation in **marketing-plan**.

For a one-page summary of the whole module, read [05-module-3-recap.md](references/05-module-3-recap.md).

## Rules that override common habits

- **More than one North Star is normal.** Use 1–3, usually one each for acquisition, retention and monetization, each with its own inputs and counter metrics.
- **Revenue can be a North Star.** "Money earned" is the monetization unit of value. Give it a quality lens (recurring vs non-recurring; total, breadth or depth). If you worry ARR hides churn, add logo churn or NRR as a counter metric.
- **No ratio North Stars.** LTV/CAC, payback and NRR mix an outcome with a cost or efficiency term and can't be split into additive inputs. Use them as counter metrics or quality lenses.
- **Frequency comes from the product's cycles,** not from a wish for a slow-moving number: consideration cycle (acquisition), natural usage frequency (retention), billing cycle (monetization). Too short is noisy; too long slows feedback.
- **Validate before you optimize.** Open rate, CTR, raw sign-ups and NPS are local metrics until a correlation check or qualitative research ties them to a North Star.
- **Rate metrics need one consistent window.** Measure numerator and denominator over the same closed window (see **analytics**).

## Output

A filled [constellation-of-metrics.md](references/templates/constellation-of-metrics.md):
- Context table.
- North Star table: lever, unit of value, quality, qualified unit, frequency, metric statement, outcome test.
- Input metric slices per North Star, with owners and evidence.
- Correlation check, with next actions.
- Counter metrics per North Star.

Then add 3–5 bullets: the metrics to stop optimizing (vanity), the biggest open validation question, and the recommended next measurement step.

## Quality bar

- Every North Star unit of value is an **outcome in the growth model**: new users, active users, or money earned. Never downloads, page visits, raw sign-ups, opens or clicks.
- Every North Star has an explicit quality measure and a frequency tied to the consideration cycle, usage frequency or billing cycle.
- Every input shows a stated causal or correlative link to its North Star, or is marked as an unvalidated hypothesis with a validation plan.
- At most 3–10 critical actions per action slice. Each slice has an owner who matches the team structure.
- Every volume-type metric has a quality, long-window or cost counter metric.
- No BHAG left as a North Star.
- No business fact invented. Missing facts were asked for.

## References

| File | Covers | Read when |
|---|---|---|
| [00-from-investment-to-measurement.md](references/00-from-investment-to-measurement.md) | Module 3 intro: compass (metrics) and trail markers (incrementality, marginal performance) | Framing why measurement comes after budgeting |
| [01-why-a-constellation-of-metrics.md](references/01-why-a-constellation-of-metrics.md) | North Star vs input metrics, local-metric traps | Starting any metrics work |
| [02-defining-north-star-metrics.md](references/02-defining-north-star-metrics.md) | Unit of value, quality, frequency, BHAGs; ClassPass, Gusto, Credit Karma, Slack | Defining or auditing North Stars |
| [03-building-input-metrics.md](references/03-building-input-metrics.md) | Layering inputs, the five slices; Spotify, Guru, Pinterest, SurveyMonkey, ClassPass | Breaking North Stars into ownable inputs |
| [04-constellation-pitfalls-vanity-and-counter-metrics.md](references/04-constellation-pitfalls-vanity-and-counter-metrics.md) | Vanity metrics, correlation analysis outcomes, qualitative research, counter metrics | Validating inputs; adding counter metrics |
| [05-module-3-recap.md](references/05-module-3-recap.md) | Recap of the constellation, incrementality and marginal performance | Final review; explaining the whole module |
| [templates/constellation-of-metrics.md](references/templates/constellation-of-metrics.md) | Worksheet with Credit Karma and SurveyMonkey examples | Producing the output |

## Related Skills

- **growth-model**: growth loops and natural usage frequency. A prerequisite.
- **analytics**: instrument the events behind each metric; matched observation windows.
- **incrementality** and **attribution**: needed before you trust channel-sliced inputs.
- **marginal-performance**: uses North Star (impact) and counter metrics to set spend levels and frequency guardrails.
- **paid-optimization**: CAC, LTV and payback, often used here as counter metrics.
- **ab-testing**: holdouts that validate inputs; its guardrail metrics are counter metrics.
- **customer-research**: interviews and surveys for qualitative validation.
- **marketing-plan**: KPI targets and review cadence on top of the constellation.
- **ads**: `b2b-paid-playbook.md` leading vs lagging signals is the paid-media case of the same validation rule.
- **lifecycle-strategy**: lifecycle input metrics (setup, aha, habit moments).
- **prioritize-invest**: the levers and investment thesis the constellation measures.
- **revops**: lifecycle stage definitions that can become input metrics.
