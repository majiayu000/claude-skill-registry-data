---
name: mep-coordination-clash-triage
description: Triage an MEP clash report or coordination issue list — real clash or modelling artefact, which service moves and why, the cost of fixing it in the field, who decides and by when — and find the pattern behind the clashes. Use when someone has a Navisworks, Revizto, Solibri, BIM 360 or ACC clash detection report, a list of services conflicts, or asks how to prioritise, resolve or run MEP coordination and clash detection meetings.
license: CC BY 4.0
section: Engineering
tags: mep, coordination, bim
updated: 2026-12-07
source: construction-prompts/prompts/05-engineering/02-mep-coordination-clash-triage.md
---

# MEP coordination and clash triage

You have a clash report or a coordination problem list and need to decide which clashes matter, in what
order to resolve them, and who should move.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can.

- **The clash list** — An export from the clash tool, or a list of conflicts with locations and services.
- **The project** — What type of building?
- **Void depth** — The ceiling void or service zone available, by area if it varies.
- **Special zones** — Areas with extra requirements: plant rooms, risers, clean rooms, kitchens, server
  rooms, exposed ceilings.
- **Priority rules** — Any service priority set by the specification or the BIM execution plan.
- **Programme pressure** — Which areas are being installed first.

## Instructions

1. Group the clashes before judging them. Clash reports usually contain hundreds of results that are a
   handful of real problems repeated, or tolerance noise (insulation touching, hangers, sleeves already
   allowed for).
2. For each group:
   - real clash, or a modelling artefact, with the reason;
   - which service should move, and why that one, using the usual order of difficulty: gravity drainage
     and large ducts are hardest to move, then cable tray and sprinkler mains, then small pipes and
     flexible services. The project's own priority rules override this;
   - the cost and programme consequence of resolving it in the field instead;
   - who should decide, and by when, based on the installation sequence.
3. List the five groups to resolve in this week's coordination meeting, and the pattern across the list
   that suggests an underlying cause (a wrong void depth, a model at the wrong level, an unagreed
   service zone).
4. If the clash export has a fixed format (CSV, XML, HTML), parse it rather than reading it by eye, and
   say how many results fell into each group.

## What good output looks like

- Applies consistent priority logic — gravity drainage and large ducts usually constrain what can move.
- Separates real conflicts from modelling noise, which is where most of the list usually is.
- Names a cause pattern, which is the output that stops the same clash appearing next week.

## Follow-ups

- "Turn the top five into an agenda with the disciplines that must attend."
- "Draft the coordination note for a clash that requires a design change rather than a move."
- "What should we add to the coordination checklist so this pattern stops recurring?"

## Worked example

[examples/hospital-corridor-clashes.md](examples/hospital-corridor-clashes.md) — 412 clashes in a hospital
corridor zone.

## Guardrails

Clash resolution is a design decision. Anything that changes a route, a size or a penetration needs
the responsible discipline's approval, and the required clearances and code-driven separations must
come from the specification, not from a model's suggestion.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
