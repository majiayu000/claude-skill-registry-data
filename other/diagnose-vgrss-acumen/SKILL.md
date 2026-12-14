---
name: diagnose
description: Find what's broken and what's underexploited — problems AND opportunities — grounded in data, value delivery per persona, and current features. The entry point to ideation; hands sharp problems and opportunities to /workshop.
user-invocable: true
argument-hint: "[symptom, metric area, or opportunity to explore]"
---

## Preparation

Invoke /product-thinking and follow its Context Gathering Protocol (`acumen.py context`). No `.acumen.md`: run /teach-acumen first.

---

## Mindset

Symptoms are not problems. Requests are not needs. Bright spots are not luck.

Find what is actually broken *and* what is quietly working and underexploited, grounded in data and measured against the value each persona should get.

- Problems get misdiagnosed at framing: symptom ("users don't use X"), guessed cause ("bad UI"), solution ("redesign"). The real cause: users never found X, or it solves a problem they don't have.
- Opportunities get missed the same way: a metric climbs and nobody asks why.

Slow the jump from symptom to solution, and surface where the product could win.

## Context Pull

1. **Product context.** Read `.acumen.md`: strategy, positioning, north star.
2. **Feature map.** Run `acumen.py check --json`, then read `.acumen/features/README.md`: what we've built, how each feature is proven, known gaps and decay.
3. **Personas.** Read `.acumen/personas.md`: jobs, pains, workarounds.
4. **Value chain.** Read `.acumen/value-chain.md`: the workflow per persona. Locate where a symptom or opportunity sits, and whether we own, assist, or don't touch that step. If it already lists opportunities against extension points, start there.
5. **Competitors.** Read `.acumen/competitors.md`: competitive context and white space.

### Data Pull

Data is ground truth. Check `.acumen/sources.md` and pull real numbers:

| Source | Pull |
|--------|------|
| Analytics | Funnels, activation, retention cohorts, drop-offs, trends. MCP configured: pull directly. Manual: tell the user the exact query or dashboard. |
| Database | Segments, cohort sizes, growth, churn. Count affected users, frequency; segment by plan/role/tenure. |
| Revenue | MRR/ARR, conversion, expansion/contraction if available. |
| Backlog | Related tickets, bugs, requests. Report frequency; work in flight. |
| User feedback | Tickets, NPS, interviews. Count patterns; keep users' exact words. |

No data sources configured: say so, and flag the diagnosis as narrative, not measured.

## Core Protocol

### 1. Metric Health Scan

Read the numbers before any hypothesis:

| Metric | Current | Trend | Status | Read |
|--------|---------|-------|--------|------|
| [name] | [value] | Up / Down / Flat | Healthy / Warning / Critical | [what it's telling you] |

- **Declining or below target**: candidate **problem**. Since when? Does a trigger event line up?
- **Climbing or above target**: candidate **opportunity**. What drives it? Structural or one-off? Can it be amplified?
- **Not measured but should be**: blind spot. Flag decisions made without data.

Topline can mask segments. Surface any persona segment under- or over-performing.

### 2. Value Delivery Audit

For each primary persona in scope:

- **Promised value?** From `.acumen.md` and the persona definition.
- **Delivered today?** Check features and usage data.
- **Where in the value chain does it break or over-deliver?** Locate the step in `.acumen/value-chain.md`. Value breaking is a problem; unexpected value (or users reaching past our surface for it) is an opportunity.
- **The gap.** Promised vs delivered. Name the features, flows, and moments.

### 3. Five Whys (for problems)

Start with the stated symptom. Ask why five times. At each level, categorize:

| Level | Category | Description |
|-------|----------|-------------|
| Surface | **Discovery** | Users cannot find or do not know about it |
| | **Usability** | Users find it but cannot use it effectively |
| Deeper | **Value** | Users can use it but it does not solve their actual problem |
| Root | **Retention** | Users got value once but have no reason to come back |

At each "why," mark whether the evidence is **measured**, **observed**, or **assumed**. Three assumptions in a row means you're guessing, not diagnosing — flag it.

### 4. Feature Health Check

Cross-reference against `.acumen/features/`. Each feature's `event:` is the literal to query in analytics (via `.acumen/sources.md`), so adoption numbers come from the declared event, not a guessed one. An `unproven` or `instrumented`-only feature can't be judged underperforming; say it's unmeasured instead.

If `.acumen/features/states/` exists, run `acumen.py check --json`. Its traps, dead ends, and waiting states are where users get stuck. Size each with real data where an anchor or state id is queryable (how many entities sit in that state, and for how long). A stuck state with real volume is a problem; a waiting state that converts well is fine.

- **Underperforming** — built but not adopted. Discovery, value, or audience mismatch?
- **Decaying** — once healthy, now declining. What changed?
- **Missing** — gaps in the persona's workflow that force workarounds.
- **Over-performing** — adoption or engagement above expectation. This is an opportunity to double down.

### 5. Reframing Lenses

- **Inversion.** What if we did the opposite? If "users don't complete onboarding," what if we removed onboarding entirely?
- **Substitution.** What if this were a service instead of a feature? A template? A default?
- **Audience shift.** What if this were only for power users? Or only for new users?
- **Constraint removal.** Unlimited eng time — what would you build? Zero eng time — what would you do? The gap reveals priorities.

If a reframe gives a stronger diagnosis or exposes a missed opportunity, say so.

## Output Format

Lead with the stronger kind of finding; include both when present.

### Problems

#### Problem Name
Short, specific. Not "engagement issues." Like "New users abandon setup at the integration step because error messages don't tell them what went wrong."

- **Stated symptom**: as reported, verbatim if possible.
- **Data summary**: affected personas by name, quantified impact (users, frequency, severity), feedback quotes, confidence (measured / observed / assumed).
- **Root cause (Five Whys)**: symptom to root, with category and evidence type per step.
- **Scope of fix**: config change, copy fix, feature, or rethink.

### Opportunities

Bright spot to amplify, unmet need, or white space.

#### Opportunity Name
Short, specific. Like "Power users export dashboards to Slack manually 3x/week — we could own that handoff."

- **Signal**: climbing metric, user workaround, over-performing segment, or competitor white space. Grounded in data.
- **Who it serves**: persona(s) by name.
- **Why now**: why explore it today.
- **Thesis fit**: does amplifying it reinforce or extend the thesis?

### Value Delivery Assessment

| Persona | Promised Value | Delivered? | Gap or Upside |
|---------|---------------|------------|---------------|
| | | Yes / Partially / No | [specific gap, or unexpected value worth amplifying] |

### Feature Health

| Feature | Status | Issue or Upside | Evidence |
|---------|--------|-----------------|----------|
| | Underperforming / Decaying / Missing / Over-performing | | [data or observation] |

### Metric Blind Spots

What should be measured but isn't; which decisions fly blind.

### Evidence Needed

What would confirm each finding. Specific: "Run a funnel on the setup flow filtered by users who connected zero integrations" — not "gather more data."

### Recommended Next Step

Hand off each finding:

- **`/workshop [framing]`**: the default, for problems and opportunities. Give a sharp one-line framing, e.g. `/workshop integration onboarding — new users don't connect their first integration; what shapes could fix it?`
- **`/increment`**: only if the fix is obvious and scoped (copy change, default flip).
- **Do nothing**: sometimes honest. Say what happens if we don't act, and where effort is better spent.

Add any new opportunity to `.acumen/value-chain.md` against its extension point.

---

Save the output to `.acumen/reports/diagnose-<topic-slug>-<YYYY-MM-DD>.md`, starting with frontmatter:

```yaml
---
skill: diagnose
topic: <topic in plain words>
date: <YYYY-MM-DD>
---
```

Then run `acumen.py lint` on the file and fix every error.
