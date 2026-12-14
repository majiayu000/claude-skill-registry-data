---
name: workshop
description: Diverge on a problem or opportunity — generate many genuinely different solution shapes before committing to one. Use after /diagnose surfaces a problem or opportunity, or when you have a problem and want to see the full range of ways to solve it before scoping.
user-invocable: true
argument-hint: "[problem or opportunity]"
---

## Preparation

Invoke /product-thinking and follow its Context Gathering Protocol (`acumen.py context`). No `.acumen.md`: run /teach-acumen first.

---

## Mindset

A workshop is divergence: take one problem or opportunity and expose the full range of solution *shapes*, so the choice of shape is deliberate.

Two failure modes:

- **First-idea lock-in.** The team pictures one solution and scopes it. Prove there were nine other shapes worth seeing first.
- **Ten variations of one idea.** If two options would feel identical in the user's hands, they count as one.

This is not brainstorming. Brainstorming produces 40 ideas and zero decisions. A workshop produces genuinely different options *and* a recommended direction. Push back on weak options. Kill duplicates.

## Input

**One** problem or opportunity, from:

- **`/diagnose`** (the common path). Read the referenced report in `.acumen/reports/`.
- **`.acumen/value-chain.md`**: an opportunity listed against an extension point.
- **Directly stated** in the argument.

Vague input ("engagement is low"): sharpen it to a one-line problem statement before diverging. If context can't sharpen it, run `/diagnose` first and say so.

## Context Pull

Load context as fuel for divergence, not to discover the problem:

1. **Product.** `.acumen.md`: thesis, positioning, stage, constraints. Options that dilute the thesis still go on the board; flag them.
2. **Personas.** `.acumen/personas.md`: whose problem, their workarounds, their daily workflow.
3. **Features.** `.acumen/features/README.md` and the relevant feature files: what an option could repurpose, extend, or replace.
4. **Value chain.** `.acumen/value-chain.md`: where the problem sits, which adjacent steps an option could reach into.
5. **Competitors.** `.acumen/competitors.md`: how others solve this shape of problem, where the white space is.

Missing file: note it and diverge from what you have. Do not fabricate context.

## The Divergence Engine

Generate **10 genuinely different solution options** for the one problem. Steer with two axes and the generators, then prune duplicates.

### Axis 1: Scope (how big a move)

Cover the ladder; don't cluster in the middle. If you skip a band, say why.

- **Band-aid**: config, copy, default flip
- **Tweak**: repurpose an existing capability
- **Feature**: new capability inside an existing surface
- **Surface**: new view, page, or workflow
- **Platform**: changes the product's shape across personas/features
- **Category**: redefines what the product is

**The Band-aid band is never skipped.** At least one option ships without engineering: a config change, default flip, copy edit, support doc, or manual service. It is there to be beaten: if the cheapest option moves the problem almost as much as the boldest, that is the finding.

### Axis 2: Nature (what character it has)

Give each option a distinct character. Don't repeat a Nature without a reason.

UX · automation · AI · integration · content · pricing · ecosystem · service

### Divergence generators

When options converge, force new shapes (borrowed from `/diagnose`'s reframing lenses):

- **Inversion**: do the opposite? Remove the step instead of improving it?
- **Substitution**: a service instead of a feature? A template? A default? A one-time setup instead of an ongoing tool?
- **Audience shift**: only for power users? Only for brand-new users? For the admin, not the end user?
- **Constraint removal**: unlimited eng time, what's the boldest shape? Zero eng time, what ships this week? The extremes are rarely the same option.
- **Steal from adjacent**: how would a product in a completely different category solve this? Borrow their move.

### Plausibility test

Bold is not elaborate. Apply to every option:

- **One sentence, user's words.** If you can't say what the user sees or does in one sentence, cut or sharpen it.
- **Name the mechanism.** Name the single bet it rests on. Several unproven things true at once is a stack of bets, not an option.
- **Bold ≠ many parts.** An option that needs three new surfaces is a roadmap: split it or drop it.

### Collapse test

For every pair: *would these feel like the same product in the user's hands?* If yes, merge them and generate a replacement from an untouched Scope band or Nature. Ten real options beat twelve with two duplicates.

### For each option

- **Shape**: one sentence, what the user would see or do
- **Scope**: one band
- **Nature**: pick one
- **Why this shape**: one line, why this orientation is worth considering
- **ASCII sketch**: the key screen, flow, or interaction, so the *shape* is visible. Bolder options (surface / platform / category) need it most. Keep it loose: layout and the one distinct element. Template in Output Format.

## Converge

1. **Rank on a 2x2**: impact on the problem vs. thesis fit. Focus on the top-right.
2. **Recommend a direction**: one option, or a sequence ("band-aid now to stop the bleeding, surface later to own the workflow"). Say why the shape wins, not just the idea. **When two options land close on the 2x2, the smaller one wins.** If you recommend a bigger shape over a smaller one, state what the extra size buys.
3. **Name what you're deliberately ignoring**, and why, so those shapes don't resurface without new evidence.

## Handoff

- **`/increment`**: scope the chosen option into a shippable spec (default).
- **`/roadmap`**: if the recommendation is a sequence over time.
- **`/diagnose`**: to baseline the metric the chosen shape should move.

## Output Format

### Workshop: [Problem or Opportunity]

**Diverging on:** One-line problem/opportunity statement.
**Source:** `/diagnose` report, value-chain opportunity, or stated directly.

### Options Board

| # | Shape | Scope | Nature | Why this shape |
|---|-------|-------|--------|----------------|
| 1 | | band-aid / tweak / feature / surface / platform / category | UX / automation / AI / integration / content / pricing / ecosystem / service | |

*(10 rows. Coverage across the Scope ladder — note any band deliberately skipped.)*

### Option Sketches

One per option:

**Option [#] — [Shape]** · *[Scope] · [Nature]*
```
+------------------------------------------+
|  [What the user sees for this option]    |
|                                          |
|  [The one element that makes it distinct]|
+------------------------------------------+
```

### Convergence (2x2)

Place the options on impact × thesis-fit. Call out the top-right quadrant.

### Recommendation

Which option (or sequence), and why the *shape* wins.

**Next step:** `/increment` on [chosen option], `/roadmap`, or `/diagnose` to baseline the metric.

### Deliberately Ignored

Options set aside, with reasoning.

---

Save the output to `.acumen/reports/workshop-<topic-slug>-<YYYY-MM-DD>.md`, starting with frontmatter:

```yaml
---
skill: workshop
topic: <topic in plain words>
date: <YYYY-MM-DD>
---
```

Then run `acumen.py lint` on the file and fix every error.

If divergence revealed a new extension point or opportunity not in `.acumen/value-chain.md`, add it there so `/diagnose` and future workshops can pick it up.
