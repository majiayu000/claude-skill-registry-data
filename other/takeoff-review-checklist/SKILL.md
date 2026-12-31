---
name: takeoff-review-checklist
description: Build a trade-specific checklist for reviewing a quantity takeoff — revision control, double counts, commonly missed scope, measurement rules and arithmetic traps — with a column for the source sheet. Use when someone needs to check, QA, audit or review a takeoff, quantity survey, measurement or BOQ produced by a person or by takeoff software or AI, or asks "what should I check in this takeoff?".
license: CC BY 4.0
section: Estimating and takeoff
tags: takeoff, quantities, quality
updated: 2026-12-07
source: construction-prompts/prompts/02-estimating-and-takeoff/02-takeoff-review-checklist.md
---

# Takeoff review checklist

A takeoff has been produced — by a person, by software, or by one of the tools in our
[open source construction tools](https://github.com/constructelligence-lab/open-source-construction-tools)
list — and it needs a review that is actually systematic.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can. Never invent quantities.

- **Trade and scope** — Which trade or package was measured?
- **The job** — What type of project?
- **The takeoff** — The summary of quantities, or the file.
- **Sources** — Which drawings and revisions were used, and how was it measured (by hand, on-screen,
  from a model, by an AI tool)?
- **Exclusions** — What did the person who measured it leave out on purpose?

## Instructions

1. Build the checklist under these headings, specific to this trade and project type:
   - revision and superseded-sheet checks;
   - scope commonly double counted in this trade;
   - scope commonly missed in this project type;
   - measurement rules to confirm against the specification or the method of measurement;
   - arithmetic, rounding, waste factor and unit traps.
2. If the takeoff came from a model or an automated tool, add the checks that apply to it: elements
   modelled twice, elements not modelled at all, and quantities that depend on how the model was built.
3. Format it as a checklist the user can tick, with columns for the check, the source sheet, the
   result and the initials of whoever checked it.
4. If the user gave you actual quantities, apply the quick ratio checks you can (for example, wall area
   against floor area) and say which numbers look out of line.

## What good output looks like

- Names the double-count traps for that specific trade, not a generic audit list.
- Includes revision control as a step, which is where most takeoff errors actually come from.
- Gives each check a place to write down the evidence, so the review leaves a record.

## Follow-ups

- "Which five checks would you run first if I only had an hour?"
- "Turn this into a one-page template I can reuse on every job."
- "What does this checklist look like for a design-build job where we own the quantities?"

## Worked example

[examples/drywall-takeoff.md](examples/drywall-takeoff.md) — reviewing a drywall and ceilings takeoff from
an on-screen tool.

## Guardrails

This is a process aid, not a measurement. Somebody competent still owns the quantities, and any
takeoff that feeds a bid must be reconciled against a known number before it is trusted.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
