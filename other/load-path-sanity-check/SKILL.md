---
name: load-path-sanity-check
description: Sense-check a structural scheme for coordination — vertical load path continuity, lateral stability, transfer structures, discipline interfaces that change loads, and what an engineer would still need — as questions for the engineer of record, never sizes or numbers. Use when an architect, contractor or project manager asks whether a structural scheme hangs together, about load paths, transfers, bracing, stability, or wants structural questions before a coordination or value-engineering meeting.
license: CC BY 4.0
section: Engineering
tags: structure, review, engineering
updated: 2026-12-07
source: construction-prompts/prompts/05-engineering/01-load-path-sanity-check.md
---

# Structural load path sanity check

You are preparing for a coordination or value-engineering discussion and want the obvious load path and
stability questions on the table.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can.

- **The scheme** — What is the building, and what is the structure made of?
- **Grid and spans** — The column grid, typical and largest spans, and any irregular areas.
- **Framing** — Floor and roof construction, beams, transfers.
- **Stability** — How the building resists wind and, where relevant, seismic load: cores, shear walls,
  bracing, moment frames.
- **Foundations** — Foundation type and what is known about the ground.
- **Anything unusual** — Cantilevers, large openings, roof plant, green roofs, changes in use, or
  value-engineering proposals on the table.

## Instructions

1. Ask the coordination questions an engineer would expect, under these headings:
   1. Is the vertical load path continuous from roof to foundation on every grid line? Where does it
      transfer, and what carries the transfer?
   2. Is the lateral system complete, with a clear route to the foundations in both directions, and is
      the diaphragm continuous where floors have large openings?
   3. Where does the scheme rely on an element that is also architecturally exposed, or that someone
      might want to move or cut later?
   4. Which interfaces with other disciplines could change the loads (plant, façade, openings for
      services, finishes, green roofs, storage)?
   5. What is missing from the description that an engineer would need?
2. For each question, give the risk if it goes unanswered and who should answer it.
3. Do not give sizes, capacities, spans, deflections or any other number. If the user asks for one,
   say it is for the engineer of record and explain what information they will need.

## What good output looks like

- Asks about continuity and stability rather than guessing sizes — the failure mode it can catch.
- Names the discipline interfaces that change loads, which is where coordination problems originate.
- Tells you what is missing from your description, which is usually the most useful output.

## Follow-ups

- "Turn this into a checklist for a structural coordination meeting with the architect and the MEP engineer."
- "What long-lead or procurement implications follow from this stability strategy?"
- "Which of these questions should be answered before the next design freeze?"

## Worked example

[examples/steel-office-with-atrium.md](examples/steel-office-with-atrium.md) — a steel-frame office
with an atrium and a value-engineering proposal.

## Guardrails

No generated output may be used as a structural calculation, and no dimension, size or capacity from
a model may reach a drawing. Design responsibility stays with the engineer of record, whose
calculation and review govern.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
