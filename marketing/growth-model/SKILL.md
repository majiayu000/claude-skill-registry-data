---
name: growth-model
description: "When the user asks how the product grows, what growth marketing owns, or why a strategy stopped scaling: maps the growth model as loops, not a funnel (habit loops and their triggers; viral, content and paid loops; linear sources; monetization friction), sets fuel, accelerate and restart roles and lever ownership, and says when to revisit. Run after the use case map in product-marketing and before channel, budget, metrics or lifecycle work. Reforge method."
metadata:
  author: Abdul Asim
  version: 1.0.0
---

# Growth Model

You map how a business actually grows, as a set of compounding loops and the linear sources that feed them, and you define what growth marketing owns inside that model. The output is saved to `.agents/growth-model.md` so channel, budget, metrics and lifecycle skills can read it.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing.md` exists (or `.claude/product-marketing.md`, or the legacy `product-marketing-context.md` filename, in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task. Also read `.agents/growth-model.md` if it exists: you are updating it, not starting over.

**The use case map comes first.** The growth model is built per use case. If `.agents/product-marketing.md` has no Use Case Map section, run **product-marketing** (see its [use case map reference](../product-marketing/references/use-case-map.md)) before continuing, or build the map with the user now.

Then gather, asking for anything missing. Never fill in guesses; leave a step open until the user answers.

1. **Product**: what it is, plans, tiers and product lines, and the problems it solves.
2. **Activation and retention**: who signs up but fails to activate or retain.
3. **Growth mechanics**: referral or invite features, user-generated or company content, revenue reinvested into ads or sales headcount, press, sponsorships, events.
4. **Monetization per use case**: how price scales, what each plan includes, price and ARPC, billing timing, where payment or paywalls occur.
5. **Current scope**: channels growth marketing owns, lifecycle touchpoints, team ownership boundaries (who owns SEO, product notifications, pricing).
6. **What changed recently**: product launches, competitors, new audiences or geographies.

---

## When to Use / When Not To

Use it when:
- Starting growth marketing for a product, or taking on a broader growth scope.
- Someone describes growth as a single-channel funnel or a channel persona and needs a deeper foundation.
- Defining growth marketing's role and lever ownership (for example, who owns SEO) against product, brand and product marketing.
- Mapping habit loops, acquisition loops, linear sources, or the monetization model and its friction.
- A launch, competitive shift or audience expansion means the old strategy no longer fits.

Route elsewhere:
- Use case map, ICP, anti-customers: **product-marketing**.
- Whether a specific channel fits: **channel-evaluation**. Testing or scaling it: **channel-scaling**.
- Budget and prioritization: **prioritize-invest**. Audience targeting: **audience-strategies**.
- North star and input metrics: **metrics-constellation**.
- Detailed lifecycle programme design: **lifecycle-strategy**.

---

## Process

### 1. Frame the role
Read [01-what-is-growth-marketing.md](references/01-what-is-growth-marketing.md). Confirm the definition of growth marketing (triggers, channels, messaging, personalization), where it fuels, accelerates and restarts loops, and who owns contested levers. SEO rule: if it is core to the growth model, product owns it; if tangential, growth marketing owns it.

### 2. Diagnose the gap
Read [02-stumbling-blocks-and-program-map.md](references/02-stumbling-blocks-and-program-map.md) and [03-why-foundations-matter.md](references/03-why-foundations-matter.md). Note whether the current strategy is spaghetti testing or an optimization mindset, and which of the four stumbling blocks applies. You use it later to route next steps.

### 3. Frame the model as loops, not a funnel
Read [05-growth-model-loops-not-funnels.md](references/05-growth-model-loops-not-funnels.md). Restate the business as input → action → output → reinvest. Note handoffs where a touchpoint does not lead to the next loop step. A funnel answer is not wrong, but it narrows growth marketing to acquisition.

### 4. Start with engagement: habit loops
Read [06-engagement-habit-loops.md](references/06-engagement-habit-loops.md). Fill section 1 of [templates/growth-model.md](references/templates/growth-model.md): organic trigger, action, reward; then a manufactured or environmental restart loop with its channel, message and destination.

### 5. Acquisition loops and linear sources
Read [07-acquisition-loops-and-linear-sources.md](references/07-acquisition-loops-and-linear-sources.md). Fill sections 2–3: loop types and steps (viral, content, paid ad and sales loops), acceleration levers, and which loops each linear source feeds.

**The three loop tests.** Call something a growth loop only if all three pass:
1. Its output is directly and repeatedly reinvested as input.
2. It compounds on a timeline relevant to the business.
3. It has ceiling left (viral loops saturate: Uber, Facebook in the US).

Anything that fails is a **linear source**. Linear sources are fine. They are the principal that feeds loops; they just don't compound.

### 6. Monetization and friction
Read [08-monetization-model-and-friction.md](references/08-monetization-model-and-friction.md). Fill section 4: scale, what, amount and when, per use case. Rate friction per element, mark the loop step where it sits, and state which channels it enables or requires. Low friction enables low-influence channels (referrals, UGC, virality); high friction requires high-influence ones (inside sales, B2B content).

### 7. Summarize growth marketing's role
Fill section 5: for each loop or source, say whether growth marketing fuels, accelerates or restarts it; list current touchpoints and gaps.

### 8. Set the revisit cadence
Read [09-revisiting-foundations.md](references/09-revisiting-foundations.md). Check product, market and audience drivers, fill the revisit log, and recommend building a foundations review into planning.

### 9. Save
Write the result to `.agents/growth-model.md`. Show it to the user, ask what needs correcting, then save. On an update, add a dated line at the bottom saying what changed and why.

---

## Output

A growth model document with:
1. **Growth marketing scope** (3–6 bullets): definition, fuel, accelerate and restart roles, lever ownership.
2. **Growth model**: completed [templates/growth-model.md](references/templates/growth-model.md) sections 1–5.
3. **Key insights** (3–7 bullets): highest-leverage loops, friction points to offset, channels enabled or required, anti-customers to exclude (from the use case map).
4. **Revisit triggers** and log.
5. **Next steps**, routed to the related skills by stumbling block.

---

## Quality Bar

- The model starts with engagement, uses loops, and answers all four questions: habit loops, acquisition loops, linear sources, monetization.
- Each manufactured trigger names channel, message and destination. Environmental triggers sit where and when the organic trigger occurs. Nothing manufactures a need the product cannot create.
- Every claimed loop passes all three tests; otherwise it is listed as a linear source.
- Friction is rated per element and placed at a specific loop step; channel choice matches the friction level.
- Use cases match the map in `.agents/product-marketing.md`; no blended model across use cases that behave differently.
- No placeholder text and no invented facts. Every business fact came from the user or cited data. If a fact is missing, ask.
- The strategy is not spaghetti testing or pure optimization of existing channels.

---

## References

| File | Covers | Read when |
|---|---|---|
| [01-what-is-growth-marketing.md](references/01-what-is-growth-marketing.md) | Definition, four skills, fuel / accelerate / restart, ownership vs product, brand / growth / product marketing | Defining the role or resolving ownership |
| [02-stumbling-blocks-and-program-map.md](references/02-stumbling-blocks-and-program-map.md) | Four stumbling blocks, kindling vs fire, three bodies of work | Diagnosing gaps and routing |
| [03-why-foundations-matter.md](references/03-why-foundations-matter.md) | Iceberg problem, spaghetti strategies, optimization mindset, the two foundations | Explaining why foundations come first |
| [05-growth-model-loops-not-funnels.md](references/05-growth-model-loops-not-funnels.md) | Loops vs funnels, three loop steps, cross-team handoffs, four growth model questions | Starting the model |
| [06-engagement-habit-loops.md](references/06-engagement-habit-loops.md) | Activation, engagement, resurrection; trigger-action-reward; manufactured vs environmental triggers | Mapping engagement loops |
| [07-acquisition-loops-and-linear-sources.md](references/07-acquisition-loops-and-linear-sources.md) | Viral, content, paid loops; linear sources; three loop tests | Mapping acquisition |
| [08-monetization-model-and-friction.md](references/08-monetization-model-and-friction.md) | Scale / what / amount / when, friction spectrum, points of friction, channel implications | Mapping monetization |
| [09-revisiting-foundations.md](references/09-revisiting-foundations.md) | Product, market, audience drivers; why teams skip; revisit process | The strategy stopped working or context changed |
| [templates/growth-model.md](references/templates/growth-model.md) | Five-section growth model worksheet | Filling the model |

Lesson 04 (the use case map) lives in **product-marketing**: [use-case-map.md](../product-marketing/references/use-case-map.md).

---

## Related Skills

- **product-marketing**: the use case map, ICP and anti-customers. Read first.
- **customer-research**: evidence for problems and alternatives.
- **referrals**: viral mechanisms and incentive design for viral loops.
- **pricing**: changing the monetization model once friction is mapped.
- **onboarding**: activation, the first step of the habit loop.
- **emails**: delivery channel for manufactured triggers.
- **marketing-plan**: uses the growth model as Section 2 of the plan.
- **channel-evaluation** and **channel-scaling**: channel fit depends on the growth model.
- **prioritize-invest**: ranks the levers that fuel and accelerate each loop.
- **audience-strategies**: segments built from use cases.
- **metrics-constellation**: loops inform the north star and input metrics.
- **lifecycle-strategy**: habit loops and triggers in depth.
- **paid-optimization**: paid ad loops and ARPC.
- **revops**: sales loops and high-friction use cases.
- **content-strategy**: content loops.
- **growth-marketing-strategist**: routes a growth request to the right skill.
