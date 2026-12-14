---
name: critique-product
description: Evaluate and validate a PM artifact — score for rigor, test riskiest assumptions, and decide if it's ready to ship. Use when reviewing a PRD, spec, increment, strategy, or roadmap.
user-invocable: true
argument-hint: "[artifact]"
---

# Critique Product

## Preparation

Invoke /product-thinking and follow its Context Gathering Protocol (`acumen.py context`).

Then read ALL context files:
- `.acumen.md` — product strategy and positioning
- `.acumen/competitors.md` — competitive landscape
- `.acumen/personas.md` — user segments and behaviors
- `.acumen/features/` — feature map (README index + one file per feature)
- `./DESIGN.md` — visual identity contract (only when critiquing UI-touching artifacts; if missing, flag it)

A critique without context is just opinion.

## Mindset

Read as the engineer who builds it, the exec who funds it, and the designer who makes it real. If any of them would struggle, the artifact needs work.

## Core Reflex

### Step 1: AI Product Slop Test

1. **Run `acumen.py lint <artifact>`.** It reports the mechanical tells (placeholders, unsupported claims, vague scope, missing baselines, free lunch, unprovable, buzzwords, empty sections) and, for increments, every broken template rule. Each lint error is at least a **P1**.
2. **Judge the rest** against the judgment tells in /product-thinking's Slop Test table (#9–24).
3. **Count lint tells + judgment tells.** More than 5 is a problem; more than 8 means rewrite, not revise.

### Step 2: Score Across 10 Dimensions

Score each dimension 0-4. A 4 means genuinely excellent. Most artifacts score 20-31 out of 40.

| # | Dimension | 0 | 2 | 4 |
|---|-----------|---|---|---|
| 1 | **Problem clarity** | Not stated, or a disguised solution | Vague or missing evidence | Specific, with user evidence and quantified impact |
| 2 | **User specificity** | "Users", no segment | Named segment, generic description | Persona with behaviors, context, needs |
| 3 | **Metric rigor** | None, or unmeasurable | Named, missing baselines or targets | Baselines, targets, method, owner |
| 4 | **Scope discipline** | No boundaries | In-scope only, no rationale | Clear in/out with reasoning |
| 5 | **Strategic coherence** | No link to strategy | Hand-wavy link | Clear causal chain from strategy |
| 6 | **Edge case coverage** | None | Major gaps | Comprehensive, with mitigation or deferral rationale |
| 7 | **Communication quality** | Confusing or audience-unclear | One audience served | Engineer, exec, designer each get what they need |
| 8 | **Slop score** | 8+ tells | 3-7 tells | 0-2 tells |
| 9 | **Context grounding** | Vacuum | Shallow references | Grounded in competitors, personas, user signal |
| 10 | **Simplicity** | Bloated: new surfaces, stacked features, toggles instead of decisions | Carries parts nobody would miss | Every part earns its place; cheaper alternatives rejected with a reason |

Full rubric and calibration examples: [pm-heuristics](reference/pm-heuristics.md).

### Step 3: Persona-Based Review

Read the artifact as each persona in [reviewer-personas](reference/reviewer-personas.md). Flag where each would get stuck or push back.

### Step 4: Assumption Validation

Find the assumptions that, if wrong, make everything else irrelevant. For each:

- **State it** as a falsifiable hypothesis: "We believe [persona] will [behavior] because [reason]."
- **Check existing signal** in feedback, analytics, research. Don't propose a test for something you already know.
- **Match method to type:**

| Type | Method |
|------|--------|
| Behavioral (will they do X?) | Observe actions: analytics, session recordings |
| Preference (X over Y?) | Ask with commitment attached ("Would you pay?") |
| Technical feasibility | Timeboxed prototype or spike |
| Market demand | Fake door, landing page, waitlist |

- **Set decision criteria** before testing: "If X, proceed. If Y, pivot. If Z, kill."

Strong signal on every key assumption: say so; no validation needed. No evidence behind them: that is the primary issue.

### Step 5: Subtraction Pass

Scoring finds what's missing; this finds what shouldn't be there. Name **the 3 things you'd cut**, ranked by how little would be lost. For each, one line on what it costs to keep and what breaks if it goes. If nothing breaks, it goes.

Then ask:

- **Is there a smaller version that gets most of the outcome?** Describe it in one sentence. If it exists and the artifact never considered it, that's a P1.
- **Could this reuse an existing surface instead of adding one?** Check `.acumen/features/`. A new screen with no justification for why the existing one couldn't carry the job is a P1.

### Step 5b: Proof Gate (specs and increments)

Can we prove it works once it ships? `acumen.py lint` already enforces the Proof table for increments. Map its findings to severity:

- **No Proof section, or no functional proof and no usage event** → **P0**. Nothing would tell us it works.
- **Proof named in prose instead of literals** ("track usage", "add tests") → **P1**. It must be an exact event name and a test or verify path.
- **`none` with no reason** → **P1**.
- **Value metric not in `.acumen/value.md`'s registry** → **P2**. Either the metric is new (add it via `/value`) or it's named differently (pick one name).
- **Entry points in Orientation/Product Parts missing from Proof's entry points** → **P2**. A proof that covers one path while the spec ships two is incomplete.
- If a `planned` feature file already exists for it, run `acumen.py check`; any layout error is a **P2**.
- **Lifecycle changes.** If the artifact adds or changes states of an entity mapped in `.acumen/features/states/`, run `acumen.py check`. A broken rule is a **P0**. A new dead end or trap is a **P1**. A changed lifecycle with no updated machine file is a **P2**.

### Step 6: Priority Issues

For each issue, assign severity and the Acumen command that fixes it:

- **P0** — Blocks shipping. The artifact cannot be acted on until this is resolved.
- **P1** — Significant gap. Will cause rework or misalignment if not addressed.
- **P2** — Weakness. Makes the artifact less effective but doesn't block.
- **P3** — Polish. Would make it better but not urgent.

Available fix commands: `/diagnose`, `/scout`, `/persona`, `/features`, `/brand`, `/narrate`, `/workshop`, `/increment`, `/roadmap`, `/orientation`, `/defensibility`

UI-touching artifacts: referenced tokens (`{colors.x}`, `button-primary`) must resolve in `DESIGN.md`. Prose styling ("a blue button") instead of a token is a P2.

## Output Format

### Slop Check
Pass or fail, with tells found and quoted evidence.

### Context Grounding Assessment
How well it references the real competitors, personas, and user feedback.

### Score Table

| Dimension | Score (0-4) | Key Finding |
|-----------|:-----------:|-------------|
| Problem clarity | | |
| User specificity | | |
| Metric rigor | | |
| Scope discipline | | |
| Strategic coherence | | |
| Edge case coverage | | |
| Communication quality | | |
| Slop score | | |
| Context grounding | | |
| Simplicity | | |
| **Total** | **/40** | |

### What's Working
Two or three specific strengths, quoted.

### Cut List

| Cut | Cost of keeping it | What breaks if it goes |
|-----|--------------------|------------------------|
| | | |

**Smaller version:** one sentence, or "none; this is already the smallest shape that solves the problem."

### Riskiest Assumptions

Up to 3:
- **Assumption**: [falsifiable hypothesis]
- **Existing signal**: [what we already know]
- **Validation method**: [if needed — or "Already validated" / "Low risk"]
- **Decision criteria**: [go/pivot/kill thresholds]

### Priority Issues

- **What**: the specific problem
- **Why it matters**: the consequence if not fixed
- **Fix**: concrete suggestion
- **Command**: which Acumen skill would address this

### Verdict

Exactly one:
- **Ship it**: fundamentally sound, minor polish, assumptions validated or low-risk
- **Tighten it**: good bones, gaps that will hurt downstream. Validate before building.
- **Rethink it**: structural issues revision won't fix

## Before sharing

Save the critique and run `acumen.py lint` on it. It checks that scores are 0–4, that there are exactly 10 dimensions and the total adds up, that there is exactly one verdict, 3 cuts, and at most 3 assumptions. Fix every error.
