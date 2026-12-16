---
name: modelchk
description: "Size a task's run before spending it: the cheapest sufficient capability tier (fast, standard, frontier) and the reasoning effort within it, on a neutral scale that binds to whatever levels the model exposes. Use when work seems over- or under-powered, costly, ambiguous, or high-risk, or asks which model class and how much thinking is enough."
---
Size the run before spending it: how strong a model, and how hard it should think.

## Goal
`modelchk` is read-only and advisory: one assessment of risk and complexity sizes two independent dials (**capability tier** and **reasoning effort**) plus a **task domain** label. It never chooses, routes, switches, pins, spawns, sets, or requires any concrete model or level.
- **Capability tier** (cheapest sufficient class): `fast` (local, mechanical, reversible, cheap complete verification), `standard` (ordinary repo reasoning, multi-step drafting, normal code/docs/skills), `frontier` (architecture, high ambiguity, safety/security/privacy/data-loss/release risk, cross-domain, costly wrong assumptions).
- **Reasoning effort** (position on model's ladder, never vendor levels): `glance` (floor: direct path), `measured` (default or middle), `thorough` (above-default: check alternatives/assumptions), `exhaustive` (ceiling: exhaust search and re-check). Effort buys deliberation, not capability.
- **Task domain** (sizes nothing; names what measured capability matters): `coding`, `agentic`, `reasoning`, `writing`, `knowledge`, `general`.
A tier is a capability claim, never a price claim: binders resolve against live enabled evaluations in that domain, breaking ties by cheapest price (unpriced measured models rank after priced ones; higher measurement wins equal price; price rank stands in only when no source is enabled/readable or covers <2 candidates, stated explicitly). Explicit user model-to-tier mappings outrank measurements and price; unlisted models are unmeasured (kept out until user-mapped, stated explicitly); public source terms allow reporting scores/attribution while credentialed data stays internal (report attribution and tier only).

## Workflow & Rules
1. Frame the exact work unit (task, artifact, review, rerun, plan).
2. Assess risk/complexity once: boundary crossings, reversibility/blast radius, safety/security/privacy/publishing/data-loss risk, novelty/ambiguity/context load, external research/adversarial review/release sequencing, cost of wrong answer.
3. Pick cheapest sufficient capability tier; default effort to track tier (`fast`->`glance`, `standard`->`measured`, `frontier`->`thorough`, reserving `exhaustive` for hardest/highest-stakes), raising for ambiguity/long reasoning/adversarial self-check or lowering for bounded work on a strong model.
4. Pick the single dominant task domain (`general` if none dominates) and output the report below, then stop.
- **Rules:** Size only the two cognitive dials (context budget, fan-out, permissions, call count, and skill order stay outside). Collapse missing interior effort rungs to nearest available setting without exceeding range. Never name concrete models, vendors, versions, or eval sources in durable mechanism text. Risk beats size. Neither dial replaces verification. Never execute the task, change config, call another model, or override an explicit user choice (report visible mismatches).

## Verification
```text
recommended_tier: fast|standard|frontier
recommended_effort: glance|measured|thorough|exhaustive
task_domain: coding|agentic|reasoning|writing|knowledge|general
rationale: <one sentence, covering both dials>
move_up_if: <signals that would justify a stronger tier or higher effort>
move_down_if: <signals that would justify a cheaper tier or lower effort>
proof_surface: <verification still required, independent of tier and effort>
```
Confirm the report gives one tier, one effort, one domain, cheapest sufficient tier, move-up/move-down triggers for both dials, and proof surface, with no routing/switching/provider/vendor/concrete-level or extra orchestration claims.
