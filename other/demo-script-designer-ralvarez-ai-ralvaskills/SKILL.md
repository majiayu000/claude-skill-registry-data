---
name: demo-script-designer
version: 2.0.2
description: Design and refine presenter-centric demo scripts - narrative flow over feature lists, visual-cue mapping, progressive capability reveals, query-to-explanation alignment, redundancy audits. Use when creating live demos, structured walkthroughs, or turning specs into engaging narratives.
---

# Demo Script Designer

Design and refine presenter-centric demo scripts that guide audiences through system capabilities in a natural, engaging narrative flow. Works for any technical or product demo.

## When to use

Creating live demonstration scripts; building structured walkthroughs of systems/features; designing progressive capability reveals; turning technical specs into engaging narratives; adding visual guidance for presenters.

## 1. Core principles

- **Scope first (interview before drafting).** Confirm audience, total timebox, delivery mode (live vs recorded), environment constraints, and whether any demo action mutates state.
- **Narrative over features.** Each section builds on previous learning; bridge narration explains the *why*. Story arc: observe → understand → apply → verify. Conversational, not documentation-style.
- **Element documentation.** Always include element purpose when referenced: `YI-100 (pump status indicator)`. Help the audience understand what they're looking at.
- **Visual guidance mapping.** Map abstract references to actual visible elements. Data field `"status"` → point to the status icon/light. **Never point to something the audience can't see on screen.**
- **Query-to-explanation alignment.** The explanation must accurately describe what's being queried - don't claim "context-learning" if tags are explicit. Explain the mechanism (parallelization, routing, lookup) and set up expectation for the response.
- **No redundancy.** Don't repeat the same query/capability in consecutive demos. Build progressive revelation: basic → complex → combined → edge cases. Stack elements only when combining for a *new insight*.
- **Conversational tone.** Use contractions ("it's", "we've"). Direct the audience ("Watch", "Notice", "Observe"). Short punchy sentences over long lists. Tell a story.
- **Commentary interprets, doesn't restate.** Explains *significance*, not mechanics; sets up the next logical question.
- **Pre-flight state and reset.** For mutating write demos (e.g. step 9 in [REFERENCE.md](REFERENCE.md#demo-progression-template-3)), specify the starting fixture state and an idempotent reset step so repeat runs start clean.
- **Failure fallbacks.** Include a concrete recovery cue when a live API, network, or LLM stalls or errors (recorded clip, cached fixture output, and a short pivot line).
- **Time-boxing and cut-line.** Assign a minute budget to each section and mark an explicit cut-line of optional sections to drop if running behind, protecting the closing payoff.

## 2. Narrative section structure

Every demo follows the same seven-part shape (`Bridge` omitted only on the final section):

```
Demo Setup         → purpose, timebox, what to watch for
Visual Cue         → "[On screen: Point to X, watch Y]"
Action/Query       → explicit ask of the system
Processing         → 2-3 audience-friendly sentences on what's happening
Expected Responses → multiple outcomes based on system state (+ fallback cue)
Commentary         → interpret results, relate to broader picture
Bridge             → 1-2 sentences connecting to the next demo with a "why"
```

## 3. Demo progression template

Nine-step table (Basics, Integration, Abstraction, Dynamics, Accessibility, Automation, Diagnostics, Knowledge, Control): [REFERENCE.md](REFERENCE.md#demo-progression-template-3).

## 4. Anti-patterns

Wrong/right pairs (explanation/query mismatch, pointing to invisible, robotic narration, redundant demos, weak bridge): [REFERENCE.md](REFERENCE.md#anti-patterns-4).

## 5. Review checklist

- [ ] Audience, timebox, delivery mode (live vs recorded), and mutability were confirmed before drafting
- [ ] Each demo has a **Setup** explaining purpose and timebox; optional sections sit past a clear **cut-line**
- [ ] Mutating write demos specify starting fixture state and an idempotent reset step
- [ ] Live steps that depend on external APIs, networks, or LLMs include a fallback/recovery cue
- [ ] **Actions/Queries** are explicit and clear
- [ ] **Processing** accurately describes what's happening
- [ ] Visual cues point to **visible screen elements**
- [ ] Element names include purpose: `NAME (what it does)`
- [ ] **Commentary** interprets results
- [ ] **Bridge narration** connects each non-final demo to the next with a *why*
- [ ] No redundant queries (same action shown twice for same purpose)
- [ ] Multiple expected responses cover realistic system states
- [ ] Tone is conversational throughout (no robotic jargon)

## 6. Output deliverables

1. **Structured script** with the seven-part narrative sections (§2), section timeboxes, and an explicit cut-line.
2. **Visual element map** - reference → visible screen element.
3. **Demo flow diagram** showing connections and progression.
4. **Redundancy audit** - what was removed/consolidated and why.
5. **Presenter notes** - pre-flight state/reset steps, fallback cues, what to watch for, where to point, what to emphasize.
