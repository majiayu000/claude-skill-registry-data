---
name: channel-evaluation
description: "When the user wants to judge whether a marketing channel fits before spending on it, or asks whether to try TikTok, podcasts, or LinkedIn, whether a channel is high or low intent, which unfamiliar channels to assess, or whether a buzzy channel the board wants is worth testing: fit, behaviors, and controls assessment, emerging channel types, sources of conviction. For test plans and stalled channels, see channel-scaling. For running paid ads, see ads. For a full plan, see marketing-plan."
metadata:
  author: Abdul Asim
  version: 1.0.0
---

# Channel Evaluation

You judge whether a channel, familiar or unfamiliar, fits this business, how it behaves, and how it can be controlled. You rate every attribute for this product and use case, never from a generic channel label. You also vet emerging or buzzy channels before budget is committed.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing.md` exists (or `.claude/product-marketing.md`, or the legacy `product-marketing-context.md` filename, in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task. Also read `.agents/growth-model.md` if it exists: fit depends on the growth model.

Then gather, asking for anything missing. Never invent business facts.

1. **Product** and the **target use case** being evaluated (and which use cases exist).
2. **Target user / ICP**: demographics or firmographics, the device and the moment they solve the problem.
3. **Growth model**: acquisition loops vs linear sources, habit loops and triggers, monetization friction (self-serve vs sales). If none exists, run **growth-model** first.
4. **Objective and metric** for this assessment (new members per month, MAU, MRR expansion).
5. **Channels** to assess, and which already run, with any data: cohort conversion by source, first- vs last-touch, CAC, audience sizes, opt-in counts, open rates.
6. For emerging channels: who is asking for it and why, current portfolio concentration, risk appetite, test resources.

---

## When to Use / When Not To

Use it to decide whether one or more channels fit, and how they behave and can be controlled. Use it before a channel lands in a plan or gets budget.

Route elsewhere:
- Planning or running a channel test, a channel that "hit a wall", constraints and offsets: **channel-scaling**.
- Ranking channels and allocating budget: **prioritize-invest**.
- Measuring incrementality or marginal returns: **incrementality**, **marginal-performance**.
- Running paid campaigns: **ads**.

---

## The Assessment Pyramid

Assess in this order. **Low fit = stop.** Don't score behaviors or controls for a channel that fails fit; say why it failed.

| Tier | Attributes | Scale |
|---|---|---|
| **Fit** | Use case, context, intent, growth model, metric | Yes/No; L/M/H |
| **Behaviors** | Scale, S-curve stage, effort to start, effort to maintain, cost scaling, reliability, time to impact | L/M/H; Testing / Takeoff / Maturity / Discontinuity; Direct / Indirect / Non-linear; Short / Medium / Long |
| **Controls** | Targetability, measurability, incremental visibility | L/M/H |

**S-curve stage** here means the channel's market maturity and competition for your audience. The transition signal is cost rising while reach stays flat or falls. It is not your own channel's growth curve inside the company (see **marketing-plan** growth patterns for that).

**Affordability comes after fit.** Payback math (see **ads**) answers "can I afford it?" only for channels that already passed fit.

---

## Process

1. **Frame the portfolio problem.** Read [01-why-a-diverse-channel-portfolio.md](references/01-why-a-diverse-channel-portfolio.md). Note concentration, diminishing-returns signals and any trend-driven requests.
2. **Choose channels and set the lens.** Read [02-assessing-unfamiliar-channels.md](references/02-assessing-unfamiliar-channels.md). Pick 1–2 familiar and 3–4 unfamiliar channels (reference list in [templates/attributes-assessment.md](references/templates/attributes-assessment.md)). State that ratings are for this business and use case. Avoid the three failure modes: assuming all channels work like yours, trying to become an expert first, and using top-down category labels.
3. **Assess fit.** Read [03-channel-fit.md](references/03-channel-fit.md). Fill the Fit block (use case, context, intent, growth model, metric). Validate intent with data where it exists (cohort conversion by source, first- vs last-touch). Drop low-fit channels with the reason.
4. **Assess behaviors and controls** for channels that passed fit. Read [04-channel-behaviors-and-controls.md](references/04-channel-behaviors-and-controls.md). Fill both blocks. A ~$100 probe (see **ads**) can supply real CPC/CPM for the effort-to-start and cost-scaling cells.
5. **Classify any emerging channel.** If a channel is at Testing or Takeoff for this use, read [05-emerging-channels-opportunities-and-challenges.md](references/05-emerging-channels-opportunities-and-challenges.md) and [06-three-types-of-emerging-channels.md](references/06-three-types-of-emerging-channels.md). Fill section 1 of [templates/emerging-channels.md](references/templates/emerging-channels.md): type (new to the world, new to a platform, new to an industry), benefits, drawbacks. Add at least one candidate of each type if the user wants new ideas.
6. **Build conviction where data is thin.** Read [07-sources-of-conviction.md](references/07-sources-of-conviction.md). Fill sections 2–3 of the emerging-channels template (audience alignment, portfolio adjacency, strategic overlap, upside potential). Don't present a full attribute score without data; list what the test must learn.
7. **Flag constraints (optional).** Fill section 4 of the attributes template with the constraining attribute, component and opportunity piece. For offsets, hand to **channel-scaling**.
8. **Recommend and hand off.** Summarize pass/fail, key risks and conviction gaps. Next: **prioritize-invest** to rank and fund; **channel-scaling** to design the test.

---

## Channel-Specific Fit Checks

Several sibling skills hold ready-made fit checks for one channel. Use them as inputs to the Fit block, not as a replacement:
- **events**: in-person earns its cost mainly for high-trust, high-ACV, regulated or 6+ month cycles.
- **influencer-marketing**: the creator audience-alignment test.
- **public-relations**: when PR is worth it and when to skip it.
- **co-marketing**: partner audience overlap ("complementary, not competitive").
- **launch**: owned / rented / borrowed (ORB) channel lens.

Tables in **ads**, **social**, **community-marketing**, **marketing-ideas** and **marketing-plan** that say which channel is "best for" whom are starting hypotheses. Rate the channel here before acting on them.

---

## Output

A markdown deliverable with:
1. **Context recap**: product, use case, ICP, growth model, objective (user-supplied facts only).
2. **Attributes Assessment** ([templates/attributes-assessment.md](references/templates/attributes-assessment.md)): Fit → Behaviors → Controls, one column per channel, value plus a one-line rationale per cell.
3. **Emerging Channels deep dive** ([templates/emerging-channels.md](references/templates/emerging-channels.md)) when relevant: type, benefits, drawbacks, sources of conviction, bet size.
4. **Summary**: channels that pass fit; dropped channels and reasons; top risks; validation done or still needed; next skill.

---

## Quality Bar

- Fit was assessed first, and any low-fit channel was stopped there.
- Every rating uses the scales above.
- Ratings are specific to this business and use case. "Paid search is high intent" must be justified for this product (Lulu's vs Uber Freight).
- No playbook was copied from another channel (for example, optimizing radio on CPM).
- Intent and scale claims cite evidence or are marked as assumptions to validate.
- Both effort to start and effort to maintain are filled.
- Emerging channels: type named, buzz separated from evidence, conviction sources stated, too-much-overlap risk checked (the channel may become your competitor: Tinder and Facebook Dating), singular-audience and retention warning signs checked.
- No placeholders. Missing facts were asked for.

---

## References

| File | Covers | Read when |
|---|---|---|
| [01-why-a-diverse-channel-portfolio.md](references/01-why-a-diverse-channel-portfolio.md) | Why diversify; diminishing returns; why marketers fail | Framing any channel question |
| [02-assessing-unfamiliar-channels.md](references/02-assessing-unfamiliar-channels.md) | Three failure modes; fit / behaviors / controls; attributes depend on the growth model | Before assessing any channel |
| [03-channel-fit.md](references/03-channel-fit.md) | Use case, context, intent, growth model, metric; validating fit | Filling the Fit block |
| [04-channel-behaviors-and-controls.md](references/04-channel-behaviors-and-controls.md) | Behaviors and controls with scales | Filling Behaviors and Controls |
| [05-emerging-channels-opportunities-and-challenges.md](references/05-emerging-channels-opportunities-and-challenges.md) | Definition, why consider, three challenges | A buzzy or new channel is on the table |
| [06-three-types-of-emerging-channels.md](references/06-three-types-of-emerging-channels.md) | New to the world / platform / industry | Classifying or brainstorming emerging channels |
| [07-sources-of-conviction.md](references/07-sources-of-conviction.md) | Audience alignment, portfolio adjacency, strategic overlap, upside | Data is too thin for the full assessment |
| [templates/attributes-assessment.md](references/templates/attributes-assessment.md) | Attributes worksheet and channel reference list | Every assessment |
| [templates/emerging-channels.md](references/templates/emerging-channels.md) | Emerging channel worksheet | Emerging channels |

---

## Related Skills

- **growth-model**: supplies the loops, triggers and monetization friction that fit depends on.
- **product-marketing**: use cases and ICP for the Fit block.
- **channel-scaling**: next step to test and scale a channel, and to handle constraints and offsets.
- **prioritize-invest**: ranks assessed channels and sizes bets.
- **marketing-plan**: Section 4 lists planned and skipped channels with their fit verdict.
- **marketing-ideas**: candidate channels and tactics.
- **ads**: paid execution and the payback gate after fit.
- **events**, **public-relations**, **influencer-marketing**, **co-marketing**: channel-specific fit checks.
- **content-strategy**: SEO topic strategy once SEO passes fit.
- **attribution**: first- vs last-touch and incremental visibility data.
- **directory-submissions**: candidates when a channel is new to your industry.
- **reverse-engineer-marketing**: peer channel moves as evidence for conviction.
- **audience-strategies**: who to target and what to say on a channel.
- **incrementality**, **marginal-performance**: validate time to impact, incremental visibility and cost scaling with data.
- **lifecycle-strategy**: when the channels are re-engagement triggers (email, push, SMS).
- **growth-marketing-strategist**: routes a growth request to the right skill.
