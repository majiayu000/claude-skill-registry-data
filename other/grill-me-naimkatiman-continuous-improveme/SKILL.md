---
name: grill-me
tier: "2"
description: "Interviews the user about a plan or design one question at a time. Read the codebase first. Ask about unresolved decisions that affect the outcome; present the viable options and recommend one. Use to poke holes in a plan, close gaps in a vague goal such as speed up the API, or when the user says ask me what you need, grill me or stress-test this plan. Stop when the plan is clear. Ported from mattpocock/skills under MIT. Guidance for Law 1 (Research Before Executing)."
origin: https://github.com/mattpocock/skills
---

# /grill-me — Interrogate the plan before executing it

Ported from [mattpocock/skills `productivity/grill-me`](https://github.com/mattpocock/skills/blob/9fecab929abb904c68ce3366a1781df31ab22832/skills/productivity/grill-me/SKILL.md) (MIT, © 2026 Matt Pocock) as it stood at commit `9fecab9`. That file is kept unchanged at [`third-party/mattpocock-skills/skills/productivity/grill-me/SKILL.md`](../third-party/mattpocock-skills/skills/productivity/grill-me/SKILL.md), snapshot date 2026-05-11, with the full SHA in [`third-party/MANIFEST.md`](../third-party/MANIFEST.md). "What this skill does" below restates its three paragraphs, and the other sections were written for this repository. The snapshot is frozen at that commit and cannot show later upstream changes, so [upstream `main`](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md) may differ from this port, including in how many questions it asks per turn.

## What this skill does

Inspect the code and existing decisions first. Handle routine work independently and honor decisions the user already made or delegated. When an open choice would change the outcome, offer three concise, viable options when available. If fewer are viable, use only those. Recommend one and explain why. Pause only the work that depends on that choice. Ask directly for an essential missing fact or required permission.

## When to fire it

- After inspecting the project, a high-level goal ("add auth", "speed up the API") still leaves a user-owned trade-off unresolved, or the user explicitly requests an interview.
- A `/proceed-with-the-recommendation` walk is about to start but the recommendation list itself is ambiguous about scope or success criteria.
- An RFC, PRD, or plan doc is being drafted and the user wants pressure on the assumptions before writing it.
- The user types "grill me", "stress-test this plan", or "interview me about X".
- `gateguard` is firing because the agent does not have enough grounding to proceed safely on a Write/Edit/Bash — alignment is missing, not just facts.

## How it differs from `gateguard`

`gateguard` is a tool-boundary gate that denies an edit of an existing file the session has not read, and every destructive shell command. Under `CI_GATEGUARD_FILE_GATE=strict` it blocks the first edit of each file until the agent provides concrete investigation (importers, schemas, user instruction). It catches the case where the agent thinks it knows enough to mutate state. `grill-me` is the conversational layer one floor above: it surfaces the missing decisions before any tool call would even be attempted. They compose:

| Gap | Caught by |
|---|---|
| Agent has no spec, no plan — about to invent one | `grill-me` |
| Agent has a plan but specific branches are under-specified | `grill-me` |
| Agent is about to Edit / Write / Bash without grounding | `gateguard` |
| Plan exists, grounded, but the implementation drifts | `verification-loop`, `tdd-workflow` |

## Interview discipline

Read the existing plan and prior decisions before raising a new question. Focus on a missing fact or an unresolved trade-off with meaningful consequences. Use the selected direction to continue. End the interview when useful work can proceed.

## How it fits the 7 Laws

| Law | Role of this skill |
|---|---|
| Law 1 (Research Before Executing) | Pre-execution interrogation closes the alignment gap that misaligns the agent with the user before any tool call. |
| Law 2 (Plan Is Sacred) | The interview produces a plan grounded in real decisions, not invented defaults. |
| Law 4 (Verify Before Reporting) | An outcome-changing recommendation explains the trade-off the user can verify. |

## Companion / alternative skills

- [`gateguard`](./gateguard.md) — tool-boundary gate; denies an edit of an existing file the session has not read, and every destructive shell command (`CI_GATEGUARD_FILE_GATE=strict` asks for grounding facts first). Fires after `grill-me` has aligned the spec.
- [`superpowers:brainstorming`](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md) — Socratic design refinement. Use for open-ended ideation; use `grill-me` once the idea is committed and needs hardening.
- [`handoff`](./handoff.md) — session-end compaction. Pair with `grill-me`: grill at start, handoff at end.

## Attribution

This skill is a port of [mattpocock/skills `productivity/grill-me`](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md). MIT-licensed upstream, MIT-licensed here. See [`third-party/mattpocock-skills/LICENSE`](../third-party/mattpocock-skills/LICENSE) for the verbatim license and [`third-party/mattpocock-skills/OUR_NOTES.md`](../third-party/mattpocock-skills/OUR_NOTES.md) for the vendoring rationale and drift radar.
