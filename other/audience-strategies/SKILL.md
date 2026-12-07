---
name: audience-strategies
description: "When the user needs to decide who to target or exclude and what to say to new, existing or churned customers: segments and anti-segments, targeting (lookalikes seeded from highest-LTV customers, pixels, lists), reach (channel, bid, frequency, duration) and messages (ELMR for new, one objective per existing segment, churn reason for churned, or let them go). For running ads, see ads. For email flows, see emails. For cancel flows, see churn-prevention."
metadata:
  author: Abdul Asim
  version: 1.0.0
---

# Audience Strategies

You plan audiences across paid, owned and earned channels for all three customer states: **new** customers (fuel growth), **existing** customers (accelerate), and **churned** customers (restart). For each segment you decide four things: who to target, how to find them, how to reach them, and what to say. Channel skills (ads, emails, churn-prevention, ad-creative) then execute the strategy.

Method: Reforge Growth Marketing, Module 2 bonus section.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing.md` exists (or `.claude/product-marketing.md`, or the legacy `product-marketing-context.md` filename, in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task. Its use cases, ICP, anti-customers and proof points feed segments and messages.
Also read `.agents/growth-model.md` if it exists.

Then ask for whatever is still missing. Never invent segments, data sources or value propositions:
1. Product, core use cases, and the use case map if one exists.
2. Customer state(s) in scope and the goal: fuel (new), accelerate (existing), restart (churned).
3. First-party data: transaction or LTV data, on-site behavior, onboarding answers, product usage, feature adoption, activation status, acquisition source, promo usage, support tickets, reviews, post-churn survey and churn reasons.
4. Tooling: ad platforms, ESP, push, SMS, CDP; whether segmentation or one-to-one personalization is feasible.
5. Available channels (paid, owned, earned) and current frequency rules across teams.
6. Value propositions and proof points per use case.
7. Known poor-fit or high-cost-to-serve users.

## When to use / when not to

**Use** to define target segments and exclusions for acquisition, retention or resurrection campaigns; choose targeting methods; tailor channel, frequency, bidding and messages per segment; plan win-back messaging or decide whom not to win back.

**Don't use** for:
- Which channels belong in the portfolio or how to split budget → **prioritize-invest**, **channel-evaluation**.
- Lifecycle design (setup, aha, habit moments) → **lifecycle-strategy**.
- Measuring the lift of a personalized touchpoint → **incrementality** or **ab-testing**.
- Platform setup, bidding and audience-size mechanics → **ads**.
- Pre-cancel save offers and dunning → **churn-prevention**.

## Process

1. **Frame.** Read [01-audience-strategies-overview.md](references/01-audience-strategies-overview.md). Confirm the customer state and goal. Decide segmentation vs personalization given data and tooling.
2. **New customers: identify.** Read [02-new-customer-audience-strategies.md](references/02-new-customer-audience-strategies.md). Layer segments (use case, price sensitivity, motivation, interests, location). List anti-segments (existing and churned users, poor-fit attributes).
3. **New customers: target.** Default order: lookalikes seeded from highest-LTV transaction data → pixel or early-intent audiences → interest or adjacency parameters (fallback only). Weight conversion events by value and set exclusions between overlapping lookalikes.
4. **New customers: reach.** Pick channels (from **channel-evaluation** and **prioritize-invest**). Scale bidding, frequency and duration to segment value.
5. **New customers: say.** Place each segment on the decision hill and write **ELMR** messages (below).
6. **Existing and churned: identify and target.** Read [03-existing-and-churned-audience-strategies.md](references/03-existing-and-churned-audience-strategies.md). Add existing layers (use case, activation stage, frequency, feature usage, personal details) and churned layers (acquisition source, promo usage, last action, churn reason, original transaction value). Anti-segments: overlapping lists, high cost to serve, unmet needs. Target with database or uploaded audience lists.
7. **Existing and churned: reach.** Choose from the eight channels. Consider **paid remarketing**, not just email and SMS: known users who already got value are usually stickier.
8. **Existing and churned: say.** Existing: one of six objectives per segment. Churned: match the churn reason to news, a new use case, an incentive or seasonality, or let them go. Incentives go only to segments whose reason is price.
9. **Guardrails.** Plan a lift read vs a generic touchpoint, full CAC across overlapping campaigns, cross-team frequency rules, counter metrics, and a privacy check.
10. **Fill** the [audience strategies template](references/templates/audience-strategies.md). Use the [Tonal and Guru examples](references/templates/audience-strategies-examples.md) as reference.

## ELMR: what to say to new customers

ELMR is the primary message framework. Copy formulas (PAS, BAB, awareness-stage treatments in **ad-creative**) are formats used inside the chosen element.

| Buyer's position | ELMR element | What it carries |
|---|---|---|
| Unaware / problem-aware | **Emotion** | Core desire gained or loss avoided |
| Solution-aware | **Logic** | Features, statistics, reliability, price |
| Product-aware | **Logic + Motivation** | Proof, credibility, urgency, scarcity, belonging |
| Just converted | **Reward** | Extrinsic, intrinsic or social reward |

## Broad delivery vs segment audiences

On platforms that deliver broadly (Meta Advantage+, TikTok, PMax), broad delivery with segment-specific creative is a **Test and Learn hypothesis** against the lookalike default, not the default. Keep exclusions, value-weighted conversion events and a lift read vs a generic ad either way. If the goal is a broader customer base, watch for lookalike bias (Tango, lesson 02).

## Output

The filled [audience-strategies.md](references/templates/audience-strategies.md), structured as:
```
Context (product, goals, data, tooling)
Strategy table: customer state | segment | sub-segment | find & target | reach | say
Anti-segments with reasons
Message design: ELMR (new), objective (existing), churn reason -> category (churned)
Guardrails: lift test, full CAC, lookalike exclusions, conversion values, frequency rules, counter metrics, privacy
```
Then 3–5 bullets naming the hypothesis each segment tests and how it will be validated.

## Quality bar

- Every segment differs from its siblings in reach or message; otherwise merge it.
- Anti-segments are explicit for every customer state, including existing and churned users excluded from new-customer targeting.
- New-customer targeting prefers lookalikes, flags lookalike bias when the goal is a broader base, weights conversion events by value, and excludes overlapping lookalikes.
- Existing and churned strategies use first-party data, not channel data; paid remarketing has been considered.
- Churned messaging is tied to the churn reason; users whose needs can't be met are let go.
- Frequency rules and counter metrics cover all internal senders.
- Personalization passes the delightful-vs-creepy check and uses data users opted in to share.
- Lift vs a generic touchpoint and full CAC are planned before customization scales.
- All facts come from the user. No invented segments, metrics or data sources, and no placeholders in the output.

## References

| File | Covers | Read when |
|---|---|---|
| [01-audience-strategies-overview.md](references/01-audience-strategies-overview.md) | Segmentation vs personalization, the four steps, fuel / accelerate / restart; Netflix | Always, first |
| [02-new-customer-audience-strategies.md](references/02-new-customer-audience-strategies.md) | Segments and anti-segments, lookalikes vs parameters, bidding / frequency / duration, ELMR; NerdWallet, Brightwheel, Zapier, Tango, SurveyMonkey, ClassPass | Acquisition audiences |
| [03-existing-and-churned-audience-strategies.md](references/03-existing-and-churned-audience-strategies.md) | Existing and churned layers, eight channels, six objectives, four churned message categories, three risks; Coinbase, Wyzant, FanDuel, Grubhub, Credit Karma | Retention and win-back audiences |
| [templates/audience-strategies.md](references/templates/audience-strategies.md) | Strategy worksheet | Producing the output |
| [templates/audience-strategies-examples.md](references/templates/audience-strategies-examples.md) | Tonal and Guru worked tables | Reference while filling the worksheet |

## Related Skills

- **ads**: platform execution of the strategy (`references/audience-targeting.md`), exclusions and retargeting windows.
- **ad-creative**: copy inside each ELMR element.
- **emails**: owned-channel sequences for existing and churned segments.
- **churn-prevention**: pre-cancel saves and churn reasons from exit surveys.
- **customer-research**: research that surfaces churn reasons and segment language.
- **product-marketing**: ICP, use case map and proof points (read first).
- **marketing-loops**: re-engagement and churn-signal loops that run the strategy on a cadence.
- **lifecycle-strategy**: the lifecycle moments existing-customer touchpoints serve.
- **incrementality** and **ab-testing**: validating personalization lift.
- **metrics-constellation**: counter metrics.
- **paid-optimization**: full CAC and segment value.
- **channel-evaluation** and **prioritize-invest**: which channels are in the portfolio.
- **revops**: B2B motivation and lead signals (as in the Guru example).
