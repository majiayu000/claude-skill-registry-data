---
name: constructability-risk-review
description: Review a design or drawing set the way an experienced superintendent would, and list the buildability problems ranked by how expensive they are to find late, each with the trade affected and the question that resolves it. Use when someone asks for a constructability review, buildability check, preconstruction risk review, "what will go wrong building this?", or wants questions for a first coordination meeting before pricing or planning a job.
license: CC BY 4.0
section: Preconstruction
tags: preconstruction, drawings, risk
updated: 2026-12-07
source: construction-prompts/prompts/01-preconstruction/02-constructability-risk-review.md
---

# Constructability risk review of a drawing set

You are pricing or planning a job and want a structured list of buildability questions before the bid
goes in. The output is an agenda for the first coordination meeting, worst problems first.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can. Never invent dimensions, details or site facts: mark gaps `[confirm]`.

- **The job** — What type of building or structure, and roughly how big?
- **Structure** — Frame, floors, foundations: what is it made of and how is it supported?
- **Envelope** — Cladding, roofing, glazing: what systems and how are they fixed back?
- **Site** — Neighbours, access, ground conditions, utilities, anything that limits how you build.
- **Programme** — Start, finish and any phasing or occupied areas.
- **Logistics** — Crane position, deliveries, laydown, working hours.

If the user shares drawings or a specification, read them first and ask only for what is missing.

## Instructions

1. Work through the job in build order: enabling works, substructure, frame, envelope, services
   first fix, finishes, commissioning. At each stage ask what a foreman or fabricator would
   challenge.
2. For each problem, record:
   - the issue, in one sentence, with the drawing or detail reference if you have one;
   - the trade or discipline it affects;
   - the consequence if it is missed: cost, programme, safety or quality;
   - the question that resolves it, addressed to the party who can answer it.
3. Rank the list by how expensive the problem is to fix after the fact, worst first.
4. Finish with the three items that need a shop-drawing or fabrication-level review.
5. Do not pad the list with generic advice ("coordinate MEP"). If you only find six real problems,
   list six, then say what information would let you find more.

## What good output looks like

- Questions that a fabricator or foreman would actually raise, not generic "coordinate MEP" filler.
- Sequenced by cost-of-late-discovery, which is the only ordering that changes behaviour.
- Each item names the party who answers it, so the list becomes an agenda rather than a worry.

## Follow-ups

- "Which of these would be cheapest to resolve now at concept stage, and which are unavoidable?"
- "Rewrite the top five as RFIs in our format, with a reference to the drawing or detail needed."
- "What should I have told you about this project that I have not?"

## Worked example

[examples/mid-rise-residential.md](examples/mid-rise-residential.md) — a five-storey timber-frame block
over a concrete podium.

## Guardrails

Do not upload or paste documents that a client has marked confidential. This produces a question
list, not a design review: a competent person still has to check it against the actual drawings,
the specification and the site.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
