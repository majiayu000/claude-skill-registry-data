---
name: increment
description: Scope a single product increment end-to-end — context, spec, implementation, wireframes, and engineering considerations. Use when a feature or bet needs a shippable document before building — typically the option chosen out of /workshop's divergence. Leads to /critique-product.
user-invocable: true
argument-hint: "[feature or bet]"
---

## Preparation

1. **Invoke /product-thinking** and follow its Context Gathering Protocol (`acumen.py context`).
2. **Diverge first — always.** If a `/workshop` report with a chosen path exists, read it and proceed. If not, **run `/workshop` now** and converge on one path before writing. Scope only that path; never re-litigate alternatives. Scale to size: a Small fix gets a quick fork exploration, but it happens.

---

## Mindset

- An increment commits to one complete user outcome: what, why, for whom, how we know it worked. One path; never two increments in parallel.
- Inputs must change the output: competition shapes scope, personas challenge it, signal validates it.
- Scope by outcome, not time: the minimum that changes user behavior. Cut features, not corners.

## Length discipline

- Tables and bullets over prose. Prose only for the Bet and Opportunity.
- One idea per line. Never echo the template's guidance.
- No empty sections: delete rather than pad.
- **Hard caps** (enforced by `acumen.py lint`): Bet = 1 sentence. Tweet ≤ 280 characters. Opportunity ≤ 1 paragraph. Other prose blocks ≤ 60 words. Exactly 1 success metric with a baseline, plus at most 1 guardrail. Product Parts: Small 1, Medium 2–3, Big 3–5.

**First draft is lean.** Think through every section; surface only items needing a decision, shown visually (Option A vs B, ASCII sketch).

## Sizing

Size by scope, not effort. Push back if a requested size doesn't fit.

| Size | When | Skip | Product Parts |
|------|------|------|---------------|
| **Big** | New capability, multiple surfaces | nothing | 3–5 |
| **Medium** | Enhancement to an existing capability | Competitive Context, Wireframes | 2–3 |
| **Small** | Focused improvement or fix | everything except The Bet, Opportunity, Target Audience, Success Metric, Proof, Product Parts, Questions | 1 |

## Context Pull

1. **Product context.** `.acumen.md`.
2. **Personas.** `.acumen/personas.md`: the 1-2 served. None match: flag it.
3. **Competitors.** `.acumen/competitors.md`: behind, ahead, or deliberately different here.
4. **Feature map.** `.acumen/features/README.md`, then files of features touched: entry points, proofs, gotchas.
5. **State machines.** If the increment touches an entity with a file in `.acumen/features/states/`, read it. A scope that adds or changes states or transitions shows them in Product Parts as a before/after transition table, with any new rule (`never:` / `reach:`) the change must respect.
6. **Value chain.** `.acumen/value-chain.md`: strengthen a step, fill a gap, or extend the chain?
7. **Design contract.** If UI is touched, read `./DESIGN.md`; use tokens by name (`{colors.primary}`, `button-primary`). Missing and UI-heavy: suggest `/brand` first.
8. **User signal.** Feedback sources: how many mentioned it, exact words, workarounds. No signal: flag it.

Missing file: note it, proceed, never fabricate.

---

## Output Template

---

# [Increment Name]

**Size:** Big | Medium | Small
**Date:** [today]
**Status:** Draft

---

# Spec

## The Bet
One sentence: what we build and what changes if we're right. Then the bet block ([format](../product-thinking/SKILL.md#the-bet)).

> **Customer Tweet**
> *What a happy customer posts after using it, ≤ 280 characters. Can't write it: the value isn't clear.*

## Opportunity

One paragraph: what is painful or broken today, and why now? Not "users need X" (a solution in disguise).

Evidence, one line each, skip if empty:
- **Observed:** [finding from feedback/analytics/interviews, in the user's words]
- **Inferred:** [what behavior data suggests]
- **Unknown:** [what we're assuming]

## Target Audience

Behaviors, not demographics.

| Persona | Behavior that makes them the fit | Current workaround | Why they'd switch |
|---------|----------------------------------|--------------------|-------------------|
| | | | |

## Competitive Context

*(Big only)* The 2-3 most relevant.

| Competitor | What they do here | Their strength | Their weakness | Our angle |
|------------|------------------|----------------|----------------|-----------|
| | | | | |

## Success Metric

One success metric (the number that rises if we're right) plus one guardrail.

| Metric | Type | Baseline | Target | Revenue connection |
|--------|------|----------|--------|--------------------|
| [the one metric] | Success | [current] | [target] | [how it drives $$$] |
| [guardrail] | Counter | [current] | [do not exceed] | [what breaks if this moves] |

## Proof

Declared before building, every size. Use the literal strings engineering will write: they land in the feature map and are script-checked once shipped.

| Proof | Declaration | Lands in |
|-------|-------------|----------|
| Functional: does it run? | test or verify path, e.g. `e2e/saved-search.spec.ts` | `test:` / `verify:` |
| Usage: is it used? | exact event name, e.g. `saved_search_run` | `event:` |
| Value: does it matter? | the Success Metric above, named as in `.acumen/value.md` | `metric:` |
| Entry points | each way the user reaches it, e.g. route `/search/saved`, nav `Saved` | `route:` / `nav:` / `command:` |

`none` is allowed only with a one-line reason (e.g. "no analytics in this surface yet"). It still lands in the map as unproven.

## Trade-offs

Trade-offs, not effort tiers, decide shape. For each real fork, make the call:

| Decision | Option A | Option B | Functional trade-off | Technical trade-off | Call |
|----------|----------|----------|----------------------|---------------------|------|
| | | | [UX / behavior cost of each] | [architecture / data / risk cost of each] | [what we pick + why] |

**Deliberately not building:** [what we leave out] and why (focus, not effort). Mandatory: nothing cut means the scope isn't real.

---

# Implementation

## Existing Context

Bullets per feature ID from `.acumen/features/` (`search-notes`): reuse, change, gotchas.

## Questions

Blocking decisions only.

| Question | Owner | Decide by | Impact if delayed |
|----------|-------|-----------|-------------------|
| | | | |

*Parked:* [Question], revisit when [trigger]

## Orientation

1. **How did I get here?** Entry point.
2. **What do I do?** Primary action ("User clicks X").
3. **Where will I be next?** The natural next step.

## Product Parts

Each part is a specific, default-oriented UX decision with an ASCII sketch of what it puts on screen. Cut half your first list.

### [Part Name]

**What it does:** One sentence.
**Default behavior:** How it works out of the box.

```
+------------------------------------------+
|  [the control, state, or layout it adds] |
+------------------------------------------+
```

**Key interactions:** [interaction 1] · [interaction 2]
**Out of scope:** [what this part does NOT do yet]

## Wireframes

*(Big only)* ASCII key screens, enough to follow the flow end-to-end. Format: `reference/wireframes.md`.

- **BEFORE / AFTER flow:** today's screens (or their absence), then shipped screens in order.
- **JTBD line per screen**, in the persona's words. Elements that don't serve it are cut.
- **≤ 7 interactive elements per screen.** Over: split or cut.
- **One primary action per screen.**
- **No settings as a fallback.** Pick one behavior and say why.
- **Cut list** under the AFTER screens: what you kept off and why.
- **DESIGN.md tokens** by name (`button-primary`, `card-elevated`); flag any net-new token.

## Engineering

*(Skip for Small)* Think through architecture, data, integration, risk; surface only forks needing a decision. Sketch forks the user would see.

| Technical decision | Option A | Option B | Implication of each | Recommendation |
|--------------------|----------|----------|---------------------|----------------|
| | | | | |

## Edge Cases

Only feature-specific scenarios that force a decision, each with implication and handling options. Obvious handling: leave it out.

---

## After Writing

1. **Lint.** Save and run `acumen.py lint <file>`. Fix every error. Then judge the judgment tells from /product-thinking.
2. **Cut test.** Name 3 things you'd remove if forced. If that wouldn't hurt the bet, remove them now.
3. **Standalone test.** If the next increment never ships, does this still deliver value? If not, rescope.
4. **Tweet test.** Re-read the Customer Tweet. Does it still hold?
5. **Write the feature file.** Create `.acumen/features/<feature-id>.md` with `lifecycle: planned` per the `/features` contract, filling Serves, How users reach it and What proves it works from Target Audience and Proof. Modified feature: update its file, keep its lifecycle. Run `acumen.py check --write` and fix every layout error. Once shipped, `/features` flips it to `shipping` and its proofs must resolve.
6. **Update the state machine.** If Product Parts changed a lifecycle, update its `.acumen/features/states/` file and run `acumen.py check --write`. A broken rule is a P0 before sharing.
7. **Run `/critique-product`** before sharing.
