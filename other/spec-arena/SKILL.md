---
name: spec-arena
description: Runs a small, fair A/B to decide whether a spec, architecture, agent brief or new model release earns its place, using the same units, fresh-context workers, measured gates, then a blind two-lab review. Use when asked whether a spec is overprescribed, full versus lean, which architecture or model is better, or whether to switch models.
---

# Spec arena

Settle an argument about a spec, an architecture or a model by running both options on the same small pieces of real work and comparing what comes back. Reading a spec tells you what it says; only a run from an empty machine tells you what a worker does with it.

## When to run one

Run an arena when the choice is expensive to reverse and people disagree, or when a new model arrives and you need to know whether last quarter's instructions still pay for themselves. Typical pairs:

- a full spec against a lean cut of it;
- model X against model Y on the same brief;
- two architectures for the same feature.

Skip it when one cheap run answers the question, or when the options differ in something a lint rule or a test could decide by itself.

Change one thing per arena. If you vary the spec and the model together, cross them (every spec with every model, on the same units) so each effect can be read separately. If the budget leaves a cell empty, say so and compare only like with like.

## Set up the arms fairly

1. **Pick 3 to 5 units** that cover the kinds of work in play: one foundation or tooling unit, one backend-heavy, one UI, one cross-cutting. Each unit needs a stated outcome and checks that can pass or fail.
2. **Build the second arm outside the source of truth**, in scratch space. For a lean arm, keep what a worker cannot derive (what the user sees, why, current behaviour, invariants, acceptance, the rules a check enforces) and drop the rest.
3. **Give every worker a fresh context**: its own machine or session, no memory of the other arm, only its brief and the files the brief names.
4. **Hold everything else equal**: the same units, the same time box, the same harness text (where to work, what is off limits, what to return), the same reasoning effort. Record the brief you sent word for word.
5. **Ask each worker to return** its code, the real output of each gate, and three lists: what it had to guess, what contradicted, what cost effort without protecting anything. Those lists are half the value.

## Measure

Take these for every run, and rerun the gates yourself instead of trusting the worker's account:

| Measure | How |
| --- | --- |
| Lead onboarding cost | Files and tokens the lead read before it could write the first brief |
| Guesses and contradictions | Count and read the worker's lists |
| Gates | Typecheck, lint and tests, rerun by you |
| Drift a gate missed | Search for the banned patterns; switch a rule off and confirm its test fails; read one return end to end |
| Code size | Hand-written lines, excluding generated and vendored files, split into source and test |
| Cost and time | Priced tokens and wall time per run |

Run every gate from a clean install. Record the revision each worker started from, apply the worker's whole return to a fresh checkout of that revision exactly as delivered, lockfile included, then do a clean dependency install on a machine the worker never touched and that holds no credentials, with install scripts off where the stack allows (for example `npm ci --ignore-scripts`). A return's install scripts run with whatever access that machine has. A gate that passes only on the worker's own machine has not passed.

A gate that never fired proves nothing about review. Say so when it happens.

## Blind review

Numbers miss architecture, so have the returns judged blind.

1. Copy the returns to random ids, strip arm and model names, and keep the key where reviewers cannot read it. Gate the returns as delivered before you blind them, and give both reviewers the gate results, so that a return that does not install is not scored as if it ran.
2. Use two reviewers from two different model labs, working independently. When the arena compares models, choose labs that supplied no builder, so that no reviewer is marking its own family's work. If that is not possible, keep the review blind, show each reviewer's scores separately and list the overlap as a limit. Do not tell either who wrote what.
3. Score each return 1 to 5 on the six items in [references/rubric.md](references/rubric.md), each score citing file and line. The file also holds the reviewer brief and the report template.
4. Unblind. Report per return first, then compare like with like: arms on the same unit and model, models on the same unit and arm. In a crossed arena, give the arm-by-model table with the number of runs in each cell, because a pooled mean hides a spec that wins on one model and loses on the other. Say how far the two reviewers agreed. Where they differ by two points or more, read the code and say who is right.

## Decide

Apply one rule to every element of the spec: **it earns its place only as a failing check or as a line the worker's brief names.** Workers read what the brief points at and little else, so prose that nothing enforces and no brief names is cost without effect.

For each element, place it in one bucket:

- **Keep**: a run went wrong without it, or it is itself a check. A check that never fired stays: the run did not test it.
- **Turn into a check**: it mattered, but only as prose, and one arm slipped.
- **Cut**: no run used it, runs matched without it, or it only repeats a rule a check already enforces. Keep wins: never cut a line whose absence made a run go wrong.
- **Fix**: workers reported it as a contradiction.

Cutting removes prose, never a check. Where a check already enforces a rule, the line that repeats it can go and the check stays. The unit that builds the checks is the exception: its brief still has to name every rule, because there the line is the check.

For a model choice, prefer the model whose returns needed the fewest corrections at the size the unit needed, then weigh cost.

## Record the verdict

Open with the answer in one sentence, then what blocks or qualifies it. Follow with the comparison table, the two or three most telling examples side by side, and the keep, check, cut and fix list. End with confidence and limits, stated plainly: how many runs per cell, how long the units took against real work, what was missing from the environment, any reviewer that shares a lab with a builder, and anything that contaminated an arm. One run per cell supports "no difference large enough to see" far better than it supports "A is better".

Save the briefs, the key and the raw scores beside the report so the arena can be rerun when the next model ships.
