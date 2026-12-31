---
name: lookahead-constraint-sweep
description: Sweep a three-week (or six-week) lookahead for constraints — design, materials, labour, equipment, access, permits, inspections, predecessor work — testing whether each is truly cleared, who must act by when, the early warning sign and the fallback work. Use when a superintendent, foreman or planner is building or reviewing a lookahead schedule, short-interval plan, last planner make-ready, or asks "what will stop work in the next few weeks?".
license: CC BY 4.0
section: Scheduling and planning
tags: lookahead, field, planning
updated: 2026-12-07
source: construction-prompts/prompts/06-scheduling-and-planning/02-lookahead-constraint-sweep.md
---

# Three-week lookahead constraint sweep

You are building the next three-week lookahead and want to remove constraints before they stop work,
rather than reporting them after the fact.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can.

- **The job** — What type of project, and what stage?
- **Planned work** — The activities planned for weeks 1 to 3, with crews and areas.
- **Known constraints** — What each activity is waiting on, and its status.
- **Resources** — Crew and equipment availability.
- **Weather** — The outlook and any seasonal effects.
- **Pending approvals** — Inspections, submittals, permits and RFIs that are still open.

## Instructions

1. For each activity, check every constraint type: design information, approved submittals, materials on
   site, labour, equipment, access and the area being free, predecessor work, permits and inspections,
   and weather.
2. For each constraint, give:
   - whether it is truly cleared, and what evidence would prove it (a delivery note, an approved
     submittal, a signed inspection), not "the supplier said";
   - who must act, and by what date, for the work to start on time;
   - the earliest warning sign that it will not be cleared;
   - what alternative work can absorb the crew if it slips.
3. Then list only the items that need action this week, sorted by how soon they will block work.

## What good output looks like

- Turns constraints into dated actions with named owners, which is what makes a lookahead useful.
- Includes the "proof of clearance" test, which catches the common case of a constraint marked cleared
  because someone said it would be.
- Provides a fallback for each crew, so a slip does not become idle time.

## Follow-ups

- "Rewrite this as the one-page lookahead we hand out on Monday morning."
- "What are the three questions to ask each foreman at the Monday meeting?"
- "Which of these constraints should have been raised a month ago, and what does that tell us about our planning lead time?"

## Worked example

[examples/fit-out-weeks-14-16.md](examples/fit-out-weeks-14-16.md) — an office fit-out lookahead.

## Guardrails

The lookahead belongs to the field team. This output is a starting draft that the superintendent
owns and corrects, and inspection or approval dates must come from the parties who control them.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
