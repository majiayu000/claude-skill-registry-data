---
name: design-review-agenda
description: Build a 60-minute design or coordination review agenda that finds problems instead of reading the drawings back — interfaces first, each item with a question, an owner, the decision expected and the cost of leaving it open. Use when someone is chairing or preparing a design review, coordination meeting, design team meeting, stage review or gateway review and asks for an agenda or how to run it.
license: CC BY 4.0
section: Architecture and design
tags: coordination, meetings, design
updated: 2026-12-07
source: construction-prompts/prompts/03-architecture-and-design/04-design-review-agenda.md
---

# Design review agenda that finds problems

You are running a design or coordination review and want an agenda that surfaces conflicts rather than
walking through the drawings in order.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can.

- **The project** — What type of project?
- **Who is coming** — Attendees and the disciplines they represent.
- **Design stage** — Where the design is now, and the next milestone.
- **Risk areas** — The parts of the design that carry the most risk.
- **Open items** — Items carried over from the last review.
- **Decisions needed** — What must be decided this week, and why.

## Instructions

1. Build a 60-minute agenda in this order:
   - five minutes on anything that has gone wrong since the last review;
   - the coordination interfaces between disciplines;
   - the decisions with programme impact;
   - the rest.
2. For each item give: the question to put to the room, the discipline that must answer, the decision or
   action expected, the consequence of leaving it open, and a time allowance.
3. Make sure the allowances add up to 60 minutes. If the list does not fit, say which items to move to a
   smaller side meeting.
4. End with the five minutes for confirming decisions, owners and dates.

## What good output looks like

- Front-loads interfaces between disciplines, which is where design problems actually live.
- Each item has a question and an owner, so the meeting produces decisions rather than notes.
- Includes the "what broke since last time" slot, which is what keeps a review honest.

## Follow-ups

- "Rewrite this as the pre-read to send out 24 hours before the meeting."
- "Draft the minutes template that captures decisions, owners and dates from this agenda."
- "Which three items should we resolve in a smaller side meeting instead of the main review?"

## Worked example

[examples/lab-building-stage-review.md](examples/lab-building-stage-review.md) — a stage review for a
teaching laboratory.

## Guardrails

Minutes and decisions become the record of the project. Someone at the meeting owns the output, and
any design decision that leaves the room must be confirmed by the responsible professional.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
