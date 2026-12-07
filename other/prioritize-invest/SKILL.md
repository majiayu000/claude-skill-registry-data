---
name: prioritize-invest
description: "When the user must decide which channels, campaigns or tactics to keep, test, fund long-term or drop, or how to split a marketing budget: fit filter, payback ranking, risk and upside sort into Always On, Test and Learn, Long-Term and Deprioritized, dependencies, then an investment thesis and archetype that set budget shares. Asks for the total budget, never estimates it. For a full 12-month plan, see marketing-plan. For running one channel, see ads. Reforge method."
metadata:
  author: Abdul Asim
  version: 1.0.0
---

# Prioritize and Invest

You turn a list of growth levers into a prioritized portfolio (Always On, Test and Learn, Long-Term Investment, Deprioritized) and a budget structure set by the company's investment thesis. You rank by payback and decide shares from the thesis, not from revenue benchmarks or company size.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing.md` exists (or `.claude/product-marketing.md`, or the legacy `product-marketing-context.md` filename, in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task. Its use cases and Paid Ads section (target CPA/ROAS, budget) feed the payback inputs. Also read `.agents/growth-model.md` if it exists.

Then gather, asking for anything missing. Never fill in guesses. If the user can't supply a number, label the row as a hypothesis built from attributes and say so.

1. Product, target use case(s), ICP.
2. Growth model: which loops marketing fuels, accelerates or restarts; the goal of this review (acquisition, engagement, resurrection). The AARRR binding-constraint stage from **marketing-plan** can serve as the goal; it is an input to fit, not the ranking.
3. The full list of levers in play or under consideration, and the level (channel vs strategy).
4. Per lever, any known data: CAC, payback, conversion, reach, reliability of results, how it's measured.
5. Financial context: profitability vs growth goal and timeline; how budget is set and whether it flexes; data history (months or years of CAC and LTV); how test requests are approved.
6. **Total budget** for the period (people, tooling, paid), only if a budget structure is requested. Ask for it. Never estimate it.
7. Current spend concentration (share in the top few levers).

---

## When to Use / When Not To

Use it when the user needs to:
- Decide which channels, campaigns, strategies or tactics to keep, test, invest in long-term, or drop.
- Turn a lever list into a budget split, or justify a split to leadership.
- Define the company's investment thesis or archetype.
- Decide whether it is time to reprioritize.

Route elsewhere:
- One channel's attributes in depth: **channel-evaluation**.
- Testing or scaling a chosen channel, or a channel that hit a wall: **channel-scaling**.
- Incrementality, marginal returns, metrics: **incrementality**, **marginal-performance**, **metrics-constellation**.
- Segment-level targeting and messaging: **audience-strategies**.
- The full 12-month plan document: **marketing-plan** (it calls this skill for its budget and idea-bank sections).

---

## Process

Use [05-prioritize-and-invest-recap.md](references/05-prioritize-and-invest-recap.md) as the one-page reference throughout.

1. **Frame the portfolio.** Read [01-why-prioritize-and-invest.md](references/01-why-prioritize-and-invest.md). Confirm the lever list and level of evaluation. Flag any lever that is there only because a competitor runs it. Note kindling vs fire levers.
2. **Step 1: consideration set.** Read [02-lever-prioritization-process.md](references/02-lever-prioritization-process.md). Score each lever on use case, context, intent, growth model and metrics. Remove poor fits. Keep a poor fit only for strategic value, expected future fit or learning value, and tag it Test and Learn. Fill Step 1 of [templates/lever-prioritization.md](references/templates/lever-prioritization.md). If activation is broken, a paid lever fails the growth-model and metrics fit attributes: premature paid amplifies what's broken.
3. **Step 2: priority list.** Use known payback (gross-margin payback math is in **ads** `references/payback-period.md`). Otherwise rate scale, intent, effort (start and maintain) and impact timeline, and state the payback hypothesis. Stack rank, 1 = shortest. Payback first means near-term returns fund the portfolio; SEO, content and community are usually fire levers you sequence *to*, not start with (SEO topic strategy: **content-strategy**).
4. **Step 3: categorize.** Short payback: rate risk on reliability, measurability and incremental visibility (Always On vs Test and Learn). Long payback: rate upside on scale, intent, cost scaling and effort to maintain (Long-Term vs Deprioritized).
5. **Step 4: dependencies.** Flag ordering (kindling to fire), complementary (group and evaluate together; split if dependence is one-sided) and redundant (judge on incremental impact). Recommend incrementality tests where dependence is unclear.
6. **Constraints and offsets.** When a lever's rating is capped by a constraint (low measurability, a scale ceiling, poor targetability), don't drop it on the raw rating. Run the constraints process in **channel-scaling**: [identify the constraint](../channel-scaling/references/04-identifying-channel-constraints.md), [locate the opportunity piece it limits](../channel-scaling/references/05-how-constraints-limit-opportunity.md), and [choose an offset](../channel-scaling/references/06-leveraging-offsets.md). Rate the lever "after offset", as the Credit Karma example does for SEM and direct mail.
7. **Cadence.** Reprioritize quarterly, aligned with major budgeting decisions. Reprioritize sooner only when a trigger fires: the growth curve undulates (plateau signs such as flattening adds, rising CAC, softening top-of-funnel engagement, effort up with output flat), levers go stale faster than the budget cycle, or the team disagrees on the top three. Weekly metric reviews monitor; they don't reprioritize.
8. **Investment thesis.** Read [03-investment-thesis-and-archetypes.md](references/03-investment-thesis-and-archetypes.md). Ask the four sets of thesis questions (financial objectives, investment constraints, certainty, risk appetite), place the company on each spectrum, choose the closest archetype (Monolithic and Mature, Growth Seekers, Learning and Emerging), and state the trade-off. Fill the thesis section of [templates/investment-thesis-budget-structure.md](references/templates/investment-thesis-budget-structure.md). Funding stage and revenue are evidence for the constraints and risk-appetite components only; never infer the archetype from company size.
9. **Budget structure.** Read [04-budget-structure.md](references/04-budget-structure.md). Allocate shares to Always On, Long-Term and Test and Learn from the archetype; shares sum to 100%. Write a rationale tied to a thesis component per row. Size Test and Learn inside the total with the four sizing questions, and frame it as de-risking.
10. **Hand off to measurement.** Note where incrementality or marginal-performance evidence is missing and point to **metrics-constellation**, **incrementality** and **marginal-performance**.

---

## Budget Rules

- **The total comes from the user.** "Marketing as % of revenue" benchmarks are fine for investor or peer comparison, never for setting the budget. A goal-based formula (see **marketing-plan** `budget-planning.md`) can check whether the user's budget funds the stated objective; show the gap, don't replace the number.
- **Archetype ranges, not fixed ratios.** Always On is the largest share (up to ~90% for Monolithic and Mature, smaller for Learning and Emerging). Long-Term is ~5–20%. Test and Learn is ~5–50%. Explain any departure.
- **LTV:CAC.** If the thesis sets a CAC:LTV ratio as the financial objective, keep it as the thesis target. Rank with payback.
- **In-channel splits are a different level.** A 70/30 proven/testing split inside one ad account (see **ads**) divides that channel's share; this skill sets the share.

---

## Output

Return the two filled templates, then a short summary:

```
## Prioritized portfolio
Always On: ... | Test and Learn: ... | Long-Term: ... | Deprioritized: ...
## Key dependencies
- <lever> -> <lever>: ordering / complementary / redundant, and what to do
## Investment thesis
Financial objectives | Constraints | Certainty | Risk appetite -> Archetype, trade-off
## Budget structure
Always On x% ($) | Long-Term y% ($) | Test and Learn z% ($), with rationale
## Next review and measurement gaps
```

---

## Quality Bar

- Every lever passed the fit filter before ranking; removed levers are listed with reasons.
- Ranking is by payback; any estimated payback is labeled as an attribute-based hypothesis.
- Risk is rated only for short-payback levers, upside only for long-payback levers.
- Constrained levers were rated after an offset was considered, not dropped on the raw rating.
- Complementary levers are grouped; redundant levers are judged on incremental, not absolute, impact.
- No lever is in Test and Learn just because it's new (shiny-object check: are proven channels already working?).
- No lever is included because "a competitor does it" without passing fit and payback.
- The archetype is backed by user answers on all four thesis components.
- Budget shares sum to 100%, use the archetype ranges as guidelines, and departures are explained.
- Test and Learn states variance tolerance (−30% to −70% early performance is normal) and time to read.
- Dollar amounts and data come from the user. Nothing is invented, and there are no placeholders.

---

## References

| File | Covers | Read when |
|---|---|---|
| [01-why-prioritize-and-invest.md](references/01-why-prioritize-and-invest.md) | Levers, kindling vs fire, three prioritization failures, roadmap | Starting; framing the problem |
| [02-lever-prioritization-process.md](references/02-lever-prioritization-process.md) | Four-step process, payback attributes, risk and upside, dependencies, reprioritization; Credit Karma and FanDuel | Building the prioritized list |
| [03-investment-thesis-and-archetypes.md](references/03-investment-thesis-and-archetypes.md) | Thesis components, spectrums, three archetypes, thesis questions | Defining how the company invests |
| [04-budget-structure.md](references/04-budget-structure.md) | Shares by archetype, Test and Learn sizing | Setting the budget split |
| [05-prioritize-and-invest-recap.md](references/05-prioritize-and-invest-recap.md) | One-page reference | Any step |
| [templates/lever-prioritization.md](references/templates/lever-prioritization.md) | Prioritization worksheet | Steps 1–4 |
| [templates/investment-thesis-budget-structure.md](references/templates/investment-thesis-budget-structure.md) | Thesis and budget worksheet | Thesis and budget |

Constraints and offsets (Reforge Growth Marketing, Module 2) live in **channel-scaling**: [04-identifying-channel-constraints.md](../channel-scaling/references/04-identifying-channel-constraints.md), [05-how-constraints-limit-opportunity.md](../channel-scaling/references/05-how-constraints-limit-opportunity.md), [06-leveraging-offsets.md](../channel-scaling/references/06-leveraging-offsets.md).

---

## Related Skills

- **product-marketing**: use cases and paid targets. Read first.
- **growth-model**: loops the levers fuel, accelerate or restart.
- **channel-evaluation**: fit, behaviors and controls attributes used in Steps 1–3.
- **channel-scaling**: constraints and offsets; scaling Test and Learn winners.
- **marketing-plan**: consumes this output for current spend, roadmap, outlook and the idea bank.
- **marketing-ideas**: candidate levers.
- **ads**: payback math; in-channel splits and kill rules inside a Test and Learn channel.
- **audience-strategies**: who to target with the prioritized levers.
- **metrics-constellation**, **incrementality**, **marginal-performance**: measurement for Always On structure and dependencies.
- **paid-optimization**: value metrics (CAC/LTV) and payback targets.
- **content-strategy**: SEO and content topic strategy for fire levers.
- **growth-marketing-strategist**: routes a growth request to the right skill.
