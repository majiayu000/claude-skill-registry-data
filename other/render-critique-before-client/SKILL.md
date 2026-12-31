---
name: render-critique-before-client
description: Critique an architectural render or visualisation before it goes to a client, planner or investor — architectural, environmental and planning credibility, anything that misleads about cost or buildability — with a one-line fix for each problem and what to leave alone. Use when someone shares a render, CGI or AI image and asks "is this ready to send?", for a critique, review or QA of a visual, or wants to know what a client, planner or architect will pick apart.
license: CC BY 4.0
section: Visualisation and rendering
tags: rendering, review, presentation
updated: 2026-12-07
source: construction-prompts/prompts/04-visualisation-and-rendering/03-render-critique-before-client.md
---

# Render critique before it goes to the client

You are about to send a visual to a client and want a hard critique first — one that finds the things an
architect, a planner or a contractor would spot immediately.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can. If you can see the image, describe what you see first and ask only for what the
image cannot tell you.

- **The image** — The render itself, or a careful description of it.
- **Design intent** — What the design is meant to be, and anything the image must show accurately.
- **Audience** — Who will see it: client, investor, planner, residents, a competition jury?
- **Takeaway** — What you want them to think or feel after seeing it.

## Instructions

1. Look for what would undermine the image with this audience, under four headings:
   - **architectural credibility** — proportions, junctions, structural logic, window and door sizes,
     stair and balustrade heights;
   - **environmental credibility** — light direction against shadows, reflections, sky, vegetation for
     the season, people and cars at the right scale;
   - **planning or code implausibility** — anything a planner or building control officer would challenge;
   - **misleading the client** — finishes, spans or details that suggest a cost or a buildability the
     project does not have.
2. For each problem: what it is, why it matters to this audience, and how to fix it in one sentence.
3. Rank by how much damage it would do with this audience.
4. Say what the image does well and should not be changed.
5. Critique the image, not the design. Do not compliment the design.

## What good output looks like

- Finds implausibilities an experienced eye catches in two seconds — spans that cannot work, shadows
  pointing the wrong way, people at the wrong scale.
- Distinguishes "this looks wrong" from "this misleads the client about money", which are different
  problems with different fixes.
- Names what to leave alone, so an iteration does not break what already works.

## Follow-ups

- "Rewrite the top three fixes as instructions for the person producing the render."
- "What would a planner object to, and how would we answer it?"
- "Which single change would most improve the client's impression, if we only have time for one?"

## Worked example

[examples/office-entrance-render.md](examples/office-entrance-render.md) — an office entrance render for
an investor pack.

## Guardrails

A critique is an opinion, and the design decisions behind the image belong to the design team. Never
ship a visual with a labelled claim attached, such as floor areas or specification statements, unless
the numbers come from the drawings.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
