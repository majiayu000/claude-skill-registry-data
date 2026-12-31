---
name: jsha-from-task-description
description: Draft a task-specific job safety analysis (JSA, JHA, JSHA, task risk assessment) from a description of the work — steps as the crew actually does them, hazards per step, controls ranked by the hierarchy of controls, pre-start checks and stop-work triggers — for a competent person to review with the crew. Use when someone needs a JSA, JHA, pre-task plan, task hazard analysis or risk assessment for a specific construction task.
license: CC BY 4.0
section: Safety and compliance
tags: safety, jsha, field
updated: 2026-12-07
source: construction-prompts/prompts/08-safety-and-compliance/01-jsha-from-task-description.md
---

# Job safety analysis from a task description

You are preparing a task-specific safety analysis and want a structured first draft to edit with the
crew, rather than starting from a template that says nothing about this job.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can. Never assume a site condition that makes the task safer.

- **The task** — What exactly is being done, from start to finish?
- **Location and conditions** — Where (height, confined space, live traffic, occupied building, near
  services), and the weather or time of day.
- **Crew** — How many people, and how experienced with this task.
- **Equipment and materials** — Plant, tools, access equipment, chemicals, heavy or awkward loads.
- **Adjacent work** — Other trades or activities nearby that create or share hazards.
- **Existing controls** — Permits, method statements, exclusion zones and PPE already in place.

## Instructions

1. Break the task into six to ten steps, in sequence, as a worker would actually do them, including set-up,
   the awkward parts and clearing away.
2. For each step, list the hazards and the control for each hazard.
3. Label each control by the hierarchy: **E** elimination, **S** substitution, **Eng** engineering,
   **A** administrative, **PPE**. Make it visible where PPE is the only control left, and ask whether a
   higher control is possible there.
4. Add:
   - what must be verified before work starts (permits, isolations, inspections, competence, equipment
     checks);
   - the stop-work triggers: the conditions that mean stop and reassess (wind speed, a change of crew,
     an unexpected service, a different method).
5. Mark with `[site-specific]` anything that depends on conditions the user has not described, and
   list the questions for the competent person.

## What good output looks like

- Steps reflect how the work is really done, including the awkward parts, not an idealised method.
- Controls are ranked, so it is obvious where PPE is the only defence left.
- Includes stop-work triggers, which is the part that matters when conditions change at 3pm.

## Follow-ups

- "Rewrite the top three hazards as a pre-task briefing the foreman can deliver in five minutes."
- "What training or certification must be verified for this task, and who verifies it?"
- "What would a regulator or an insurer expect to see recorded for a task like this?"

## Worked example

[examples/rooftop-hvac-unit-replacement.md](examples/rooftop-hvac-unit-replacement.md) — replacing a
rooftop HVAC unit with a mobile crane.

## Guardrails

A generated analysis is not a risk assessment and never replaces the competent person's judgement on
site. Every control must be checked against the actual location and conditions, the manufacturer's
instructions, the applicable regulations, and the workers doing the task.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
