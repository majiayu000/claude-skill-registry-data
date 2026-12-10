---
name: motion-audit-plan
description: Audits all UI motion in a UEFN project and writes prioritized, self-contained fix plans without changing source files. Use when someone asks to improve motion across an island, find every inconsistent transition or produce a roadmap for another agent to implement.
---

# Motion audit plan

## Result

A vetted findings table and one plan per selected fix. Plans live under `plans/motion/` (or `Claude/docs/motion-plans/` if `plans/` already has another meaning), contain the exact file, current excerpt, target behaviour, ordered steps and a verification check. Source code, widgets and assets are never edited by this skill.

## When to use

- The owner says "the whole UI feels off" or "audit our motion".
- Several screens share patterns and nobody knows which ones are worth fixing first.
- A capable agent must decide what matters and a different executor will apply the fixes.
- A release needs a short motion roadmap with evidence, not a list of opinions.

**When not to use:** reviewing one change or one screen (use `motion-review`), deciding a single new moment (use `ui-motion-decisions`), diagnosing one frame-rate problem (use `motion-performance`), building the UI itself (use `game-ui-designer` or `verse-ui-kit`), or checking world effects and combat feel (use `vfx` or `game-feel-uefn`).

## Workflow

1. Set the scope in writing: which screens, widget blueprints, Verse UI files, camera moves and shared animation assets are in or out. State the target platform and the project's target frame rate.
2. Inventory the motion surface. Record each animation, interpolation, timer, material parameter and camera move with its trigger, duration, properties and location. Include shared styles so a single plan can fix many screens.
3. Record the project's own conventions before judging anything: existing duration ranges, easing choices, palette, panel anatomy, reduced-motion rule and input model. Plans must extend those conventions instead of inventing a parallel system.
4. Build a frequency map. Core navigation, aiming, firing and fast gamepad confirms get the strictest bar; occasional panels get standard motion; first-run or reward moments may carry more character.
5. Audit in categories: purpose and frequency, craft and timing, origin and continuity, interruption, performance, accessibility, cohesion and missed opportunities. A finding belongs to one primary category so the table stays readable.
6. Vet every finding by re-reading the cited file. Reject misattributed, duplicated, documented-by-design or exempt cases. Nothing enters the table without an exact location and a short evidence note.
7. Rank by leverage: player-facing regression first, then broad reuse, then effort. Mark severity HIGH, MEDIUM or LOW. Add a separate short list of missed opportunities, since they are additive rather than corrective.
8. Stop for selection. If the owner is present, ask which findings become plans. If running non-interactively, take the top three to five by leverage and say that was the default.
9. Write one self-contained plan per selected finding: current path and excerpt, exact target values from the project's conventions, ordered steps, files that must not be touched, how to feel-check the result, and the verification command or playtest step. Assume the executor has no memory of this conversation.
10. Create or update an index with recommended order, dependencies between plans and a status column. Hand the plans to the coder; stay read-only. If asked later to reconcile, mark completed plans DONE, refresh stale locations and retire fixed findings.

## Errors (symptom, cause, remedy)

- **Audit found hundreds of issues:** scope was too wide or conventions were unknown. Narrow to the screens in this release and record existing patterns first.
- **Finding cannot be reproduced:** it has no location or trigger. Re-read the source and add both before keeping it.
- **Plans say "use the curve from before":** the executor has no context. Inline the exact value and file path in every plan.
- **Plans change the whole UI:** no scope boundary. Name the single pattern to change and list what stays untouched.
- **Clashing plans:** dependency order was skipped. Add the shared-style plan first and mark which screens inherit it.
- **Fixes verified by screenshot only:** motion was judged as a still. Add an in-editor playtest with the real input device and target hardware.

## See also

`motion-review`, `motion-performance`, `ui-motion-decisions`, `ui-stress-test`, `game-ui-designer`, `verse-ui-kit`, `playtester`

## Shared reference

`references/shared-motion-checks.md` — frequency tiers, purpose categories and verification rules shared with `motion-review`.
