---
name: channel-scaling
description: "When the user wants to test or scale a new marketing channel, or asks when to call a channel test, how to set a test budget and targets, whether to start broad or narrow, or why a channel hit a wall or keeps stalling: foundations for scale, sensitivity analysis, audience-first inputs, pre-launch test brief, constraints and offsets. For whether a channel fits at all, see channel-evaluation. For paid-ads kill and scale mechanics, see ads. For lift tests, see incrementality."
metadata:
  author: Abdul Asim
  version: 1.0.0
---

# Channel Scaling

You design new-channel tests that survive the learning curve, and you diagnose channels that have "hit a wall" by naming the constraint and finding an offset. A constraint does not make a channel a bad opportunity.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing.md` exists (or `.claude/product-marketing.md`, or the legacy `product-marketing-context.md` filename, in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task. Also read `.agents/growth-model.md` if it exists.

Then gather, asking for anything missing. Never fill in guesses.

1. Product, target use case, ICP, and the growth-model metric the channel should move.
2. The channel's attribute assessment, or the facts to make one (otherwise run **channel-evaluation** first).
3. Current portfolio and its concentration; existing channels with similar context and intent.
4. Budget: available test budget, whether it can be kept separate, finance's view of blended performance, the next budgeting period date.
5. Return targets (CAC, ROAS, payback, cost per closed-won) and any early results.
6. Team skills and capacity, creative assets, risk appetite.
7. For a stalled channel: performance trend, optimizations already tried and their typical lift, controls in use, objections from other teams.
8. For B2B: how sales treats leads from new sources.

---

## When to Use / When Not To

Use it to design or rescue a new-channel test, choose which channel to test first, define a channel's inputs, decide when to call a test, or find offsets for a constrained channel.

Route elsewhere:
- Whether a channel fits at all, emerging channels: **channel-evaluation** first.
- Portfolio ranking and budget allocation: **prioritize-invest**.
- Designing the lift test itself: **incrementality**.
- Creative and value-prop A/B tests inside the channel: **ab-testing**.
- Day-to-day paid mechanics (scaling steps, ad-level kill rules, graduation): **ads**.

---

## Core Rules

- **Read the curve at point B, not point A.** CAC rises at launch, then levels off. Launching at −30% to −70% against return targets is normal. Calling a channel at point A kills viable channels.
- **A sensitivity analysis sets the call.** Project performance after improvements to creative, targeting, landing page and team learning. Call the channel only if a gap remains after the learning period, read before the next budgeting period.
- **Separate test budget, separate targets.** Judge a test channel on its own targets, never inside blended ROAS or core portfolio CAC, or finance will shut it down when the blend dips.
- **Size the test to the channel's effort to start.** Paid search may read for about $300; linear TV may need about $100K. A ~$100 probe learns real CPC/CPM and feeds the sizing; it is not the go/no-go read.
- **Broad vs narrow is a test-design choice.** Start broad when prior tests failed or conviction is high, there are many levers, risk appetite is high and resources are aligned (set learning milestones). Start narrow when attributes match a known channel, there are few levers, risk appetite is low, or you need credibility (watch frequency).
- **Agree success criteria before launch.** A test brief signed off by finance and sales prevents revisionist history. Impression channels need an incrementality plan.
- **Measurability is a constraint, not a verdict.** Offset it (geo holdouts, proxy metrics, surveys) or build lower measurability into willingness to pay. Discount codes leak to coupon sites; never use them as the only podcast or PR measure.

---

## Process

1. **Frame the risk.** Read [01-why-scale-new-channels.md](references/01-why-scale-new-channels.md). Note portfolio concentration and exposure to platform rule changes.
2. **Set the foundations.** Read [02-foundations-for-scale.md](references/02-foundations-for-scale.md). Fill section 1 of [templates/new-channel-test-plan.md](references/templates/new-channel-test-plan.md): timing against the budgeting cycle and seasonality (avoid the US late November–December cost peak), separate test budget, effort at scale, sensitivity analysis with a call-the-channel rule, and channel choice (targeting × intent grid, fastest read over cheaper, peer review of sizing by someone less invested).
3. **Build inputs audience-first.** Read [03-audience-first-approach.md](references/03-audience-first-approach.md). Fill section 2 (six inputs: audience, objective, targeting, value prop, creative, measurement, each with a confidence level) and section 3 (test brief). Low-confidence inputs set the scaling timeline. Creative must be native to the format (a TV ad is not a YouTube ad).
4. **If the channel hit a wall or draws objections, identify the constraint.** Read [04-identifying-channel-constraints.md](references/04-identifying-channel-constraints.md). Fill sections 1–2 of [templates/constraints-and-offsets.md](references/templates/constraints-and-offsets.md). Apply the optimization-lift rule: a stall that survives normal optimization is a constraint.
5. **Locate the opportunity piece.** Read [05-how-constraints-limit-opportunity.md](references/05-how-constraints-limit-opportunity.md). Map attribute → component → upside, effort or likelihood of success.
6. **Choose offsets.** Read [06-leveraging-offsets.md](references/06-leveraging-offsets.md). Check whether the constraint is worth evaluating. Fit constraints can't be offset: adjust the objective or willingness to pay. Behavior and control constraints: direct offset first, then indirect, then adjust. Complete sections 3–4 of the constraints template.
7. **Sanity-check end to end.** Use [07-diverse-portfolio-recap.md](references/07-diverse-portfolio-recap.md) as the checklist, then hand off (budget → **prioritize-invest**; measurement → **incrementality** / **marginal-performance**).

---

## Paid Offsets Already in Other Skills

For paid behavior constraints, **ads** holds ready-made direct and indirect offsets: frequency-based "hitting the wall" fixes and the +20%-every-3–5-days scaling protocol (`meta-decision-system.md`), penetration-based LinkedIn scaling, and the budget-vs-effort scaling quadrant. Ad-level kill rules and graduation criteria apply inside a channel; for a channel in test, its target is the test budget's own target.

Channel-specific first-run discounts: judge a first event against a discount and on a 2–3 event trend (**events**); expect a second creator post to beat the first (**influencer-marketing**).

---

## Output

A markdown deliverable with:
1. **Context recap** (user-supplied facts only).
2. **New channel test plan** ([templates/new-channel-test-plan.md](references/templates/new-channel-test-plan.md)): timing and runway; separate budget and targets; effort at scale; sensitivity analysis and the explicit call criterion; channel choice rationale; six-input map with confidence; pre-launch test brief.
3. **Constraints and offsets** ([templates/constraints-and-offsets.md](references/templates/constraints-and-offsets.md)) when a channel is stalled: symptom, constraint tier and component, opportunity piece, offset type and hypothesis, owner.
4. **Next steps**: low-confidence inputs to test next, learning milestones, hand-offs.

---

## Quality Bar

- The test reads out before the next budgeting period and avoids, or accounts for, seasonal cost peaks.
- Test spend sits in a separate budget with its own targets; finance alignment is noted.
- Effort to operate at scale is estimated before launch, including owned channels' strategy time and unsubscribe risk (sending more email or SMS raises unsubscribes permanently).
- A sensitivity analysis exists and defines when to call the channel. No test is judged at point A.
- Channel choice is not driven by novelty; fastest-read and peer-review checks were done.
- Every input is built from how the audience experiences the channel.
- The broad vs narrow choice cites the conditions above; frequency or learning milestones are addressed.
- Success criteria and measurement were agreed before launch; impression channels have an incrementality plan.
- Constraints are labeled by tier, component and opportunity piece. Fit constraints are not "offset".
- No placeholders. Missing facts were asked for.

---

## References

| File | Covers | Read when |
|---|---|---|
| [01-why-scale-new-channels.md](references/01-why-scale-new-channels.md) | Risks of a concentrated portfolio; Facebook pivot-to-video | Making the case for new channels |
| [02-foundations-for-scale.md](references/02-foundations-for-scale.md) | Right time, right-sized expectations, right channel | Planning any new-channel test |
| [03-audience-first-approach.md](references/03-audience-first-approach.md) | Six inputs, broad vs narrow, creative fit, measurement; Tonal and Guru | Defining the channel strategy and test brief |
| [04-identifying-channel-constraints.md](references/04-identifying-channel-constraints.md) | Hitting a wall; fit / behavior / control constraints; diagnostic questions | A channel stalls or draws objections |
| [05-how-constraints-limit-opportunity.md](references/05-how-constraints-limit-opportunity.md) | Upside, effort, likelihood of success; symptoms | After naming the constraint |
| [06-leveraging-offsets.md](references/06-leveraging-offsets.md) | Direct, indirect, adjust objective or willingness to pay | Choosing what to do about a constraint |
| [07-diverse-portfolio-recap.md](references/07-diverse-portfolio-recap.md) | The whole channel module as a checklist | Final end-to-end check |
| [templates/new-channel-test-plan.md](references/templates/new-channel-test-plan.md) | Test plan with sensitivity analysis | Any new-channel test |
| [templates/constraints-and-offsets.md](references/templates/constraints-and-offsets.md) | Constraints and offsets workbook | A stalled channel |

---

## Related Skills

- **channel-evaluation**: upstream; attributes and emerging-channel conviction feed this skill.
- **prioritize-invest**: ranks channels and offsets and sets the Test and Learn budget.
- **ads**: paid offsets, ad-level kill and graduation mechanics after test.
- **attribution** and **incrementality**: holdouts and surveys for measurability offsets.
- **marketing-plan**: plateau alerts that trigger the constraints process.
- **events**, **public-relations**, **influencer-marketing**: channel-specific measurement.
- **co-marketing**: complementary-channel offsets (joint webinars, syndication).
- **ab-testing**: creative and value-prop tests inside the channel.
- **audience-strategies**: deeper targeting and messaging inputs.
- **marginal-performance**, **paid-optimization**: marginal returns and value metrics (CAC/LTV) targets for the test.
- **revops**: B2B lead quality from a new source (cost per closed-won).
- **growth-marketing-strategist**: routes a growth request to the right skill.
