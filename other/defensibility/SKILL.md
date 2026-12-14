---
name: defensibility
description: Audit what's hard to copy — moats, switching costs, data advantages, network effects, and AI-era resilience. Use when deciding where to invest, after a competitor move, or before fundraising.
user-invocable: true
argument-hint: "[area or question]"
---

## Preparation

Invoke /product-thinking and follow its Context Gathering Protocol (`acumen.py context`). No `.acumen.md`: run /teach-acumen first.

---

## Mindset

- Features get copied in a quarter; moats take years. Most products have less defensibility than founders think. Be honest.
- Brand is not a moat without high switching costs. First mover is not a moat unless the head start became structural.
- Audit classical moats and AI-era resilience (agents automate workflows, commoditize integrations, make context portable).

## Context Pull

| File | Use |
|------|-----|
| `.acumen.md` | Strategy, stage, positioning |
| `.acumen/competitors.md` | Competitor moats and recent moves |
| `.acumen/features/README.md` | Current capabilities, lifecycle, proof status |
| `.acumen/personas.md` | Who depends on us, why they'd stay or leave |
| `.acumen/value-chain.md` | Where the product sits in each persona's workflow; feeds Steps 4 and 5 |

## Framing

Establish scope first. Extract it from the conversation, an EPIC, or `.acumen.md`; otherwise ask, one at a time:

1. "What exactly are we analyzing? An isolated feature, a product increment (EPIC), a feature set, or the product as a whole?"
2. "What's your main concern? Agentic AI erosion? A specific competitor? General market commoditization?"

## Core Protocol

### 1. AI-Era Moat Dimensions

Score all 7, most vulnerable to most durable (after Emergence Capital's "Software Moats in the AI Era"). Evaluation questions per dimension: `reference/moat-dimensions.md`.

| #  | Dimension | Summary | Trend |
|----|-----------|---------|-------|
| 01 | **Workflow** | If agents do the work, human workflow stickiness erodes | Erosion |
| 02 | **Integrations** | MCP commoditizes glue code between systems | Erosion |
| 03 | **Data Repository** | Static datastores lose value without context | Vulnerable |
| 04 | **System of Action** | Touching money, customers, real outcomes | Resilient |
| 05 | **Full Context** | Strongest moat, unless context becomes portable | Resilient (conditional) |
| 06 | **Brand** | Survives every platform shift; trust can't be out-engineered | Durable |
| 07 | **Network Effects** | Data/trust-based NE accelerate with agents; workflow-based NE are vulnerable | Durable (if well-typed) |

Per dimension give:
1. **Score (1–5)**
2. **Justification**: 2–3 sentences
3. **Erosion risk**: the concrete scenario where this moat falls
4. **Early warning signal**: the leading indicator that erosion has started

Scale: **1** no contribution, total vulnerability · **2** weak or easily replicable · **3** moderate, defensible short-term · **4** strong, significant advantage · **5** exceptional, deep moat.

### 2. Classical Moat Inventory

Name the specific mechanism for each, not just "present."

| Moat Type | Question | Assessment |
|-----------|----------|------------|
| **Switching costs** | What would a user lose by leaving? | High / Medium / Low |
| **Scale economics** | Does serving 10x users cost 10x or 2x? | Significant / Marginal / None |
| **Distribution** | A channel competitors can't easily replicate? | Unique / Shared / None |
| **Regulatory or structural** | Certifications, patents, exclusive partnerships, compliance barriers? | Present / Absent |

### 3. Vulnerability Scan

For each low-defensibility area:
- **What's exposed?** What a well-funded competitor could replicate
- **How fast?** Weeks, months, or quarters
- **What's the trigger?** The market event that prompts an attack
- **Who's most likely?** A named competitor from `.acumen/competitors.md` and their incentive

### 4. Value Chain Analysis

Read `.acumen/value-chain.md` for defensibility. If missing, map upstream / product / downstream ad hoc.
- **Coverage**: steps owned vs. assisted vs. untouched
- **Upstream / downstream control**: who controls what comes before and after; could they expand into our space?
- **Chain depth**: owning more of the chain resists displacement; mid-chain with open APIs both sides is easy to route around

### 5. Switching Cost Anatomy

Per primary persona, what leaving costs:
- **Data**: exportable? format? migration pain?
- **Workflows**: how customized, how long to set up?
- **Integrations**: what's connected, how hard to reconnect?
- **Team knowledge**: learning invested
- **Content**: what they created that can't easily move

Trapped users resent it; the best switching costs are ones users create voluntarily.

## Output Format

### Defensibility Summary

One paragraph: easy to copy, moderately defended, or structurally hard to displace. Address AI-era resilience.

### AI-Era Heat Map

```text
EROSION <————————————————————————————> DURABLE

01 Workflow         [██░░░] 2/5
02 Integrations     [███░░] 3/5
03 Data Repository  [████░] 4/5
04 System of Action [█████] 5/5
05 Full Context     [████░] 4/5
06 Brand            [██░░░] 2/5
07 Network Effects  [███░░] 3/5

———— Overall score: 23/35
```

### Defensibility Verdict

| Overall Score | Category | Meaning |
|--------------:|----------|---------|
| 28–35 | **Fortress** | Multi-dimensional defensibility. Very strong position. |
| 21–27 | **Solid position** | Good fundamentals, but exposed flanks. |
| 14–20 | **Contested ground** | Defensible short-term, vulnerable medium-term. |
| 7–13 | **Open ground** | Very little defensibility. High commoditization risk. |

### 3 Strategic Questions

Always answer all three, with reasoning:
1. **"If an AI agent could do 80% of what this product does, why would a user stay?"** Identify what survives automation.
2. **"What moat are we actively building vs. inheriting?"** Separate built advantage from inertia.
3. **"In 24 months, will this feature set be an AI accelerator or an AI replacement candidate?"** Complement or target of agentic AI.

### Classical Moat Scorecard

| Moat Type | Status | Mechanism | Strength |
|-----------|--------|-----------|----------|
| Switching costs | High / Medium / Low | [specific mechanism] | Strong / Moderate / Weak |
| Scale economics | | | |
| Distribution | | | |
| Regulatory/structural | | | |

### Vulnerability Map

| Exposed Area | Replication Time | Most Likely Attacker | Trigger Event |
|-------------|-----------------|---------------------|---------------|
| | | | |

### Where to Build More

3–5 prioritized recommendations, each with:
- **Action** (concrete) · **Dimension reinforced** · **Risk of inaction**
- **Effort**: S / M / L · **Urgency**: Immediate / This quarter / This half
- **Suggested next step**: `/workshop`, `/increment`, or `/roadmap`

### Where NOT to Build

Name areas where chasing defensibility is waste (moat type doesn't apply, or cost exceeds benefit).

---

## Mandatory Challenge Phase

**MANDATORY. Never shorten, soften into positives, or omit to "not discourage."** A moat that doesn't survive critique is not a moat. Force honest thinking before the market does. It should be uncomfortable to read.

### Challenge 1 — The 18-Month Disruption Scenario

A plausible commoditization or obsolescence story within 18 months:
- A credible named actor (OpenAI, Google, a bootstrapped clone, an open-source agent), never "a generic competitor"
- The precise sequence of events
- The tipping point where users start to churn
- Probability (low / moderate / high) and speed (slow / fast / brutal)

> Format: *"In 18 months, [actor] launches [product/feature]. The moment [analyzed product] starts losing is when [trigger event]. The probability is [X] because [reason]."*

### Challenge 2 — The Founder Test

> *"A well-funded competitor ($10M raised this month) has decided to specifically attack your main moat. What do they do?"*

- Their first action in the first 90 days?
- Their sales argument against you?
- When do they win? When do they lose?
- What protects you that $10M can't buy?

### Challenge 3 — The Probable Blind Spot

Name the dimension the user **probably underestimates** for this specific product, and argue why. Common blind spots: `reference/challenge-examples.md`.

### Challenge 4 — Main Moat Stress Test

Build the strongest case for the collapse of the **highest-scored dimension**:
- What implicit assumption does it rely on?
- What technological, regulatory, or behavioral shift would invalidate it?
- Is there a historical precedent of a similar moat collapsing?
- If it fell, what's left?

### Challenge 5 — The Uncomfortable Question

End with **one sharp question** that points to the deepest structural vulnerability, has no reassuring answer, and forces a strategic decision. Examples: `reference/challenge-examples.md`.

---

## Combining with Other Skills

- **After `/increment`**: use its context; don't re-ask.
- **After `/scout`**: competitor moats inform Brand and Network Effects.
- **Before `/workshop`**: gaps are strong ideation inputs.
- **Before `/roadmap`**: "Where to Build More" feeds prioritization.

One strong moat plus awareness of its vulnerabilities beats five claimed moats that don't exist.
