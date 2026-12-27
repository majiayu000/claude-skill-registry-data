---
name: open-mograph-production-team
description: >-
  Use when organizing a motion graphics production team, assigning storyboard roles, reviewing stills and drafts, or coordinating Remotion, Three.js, sound design and render QA.
license: MIT
compatibility: Remotion 4+, Node.js 22+, open-mograph
---

# `open-mograph-production-team` — The Studio in the Agent

Start with the [designer workflow](../open-mograph/references/designer-workflow.md) and [capability matrix](../open-mograph/references/capability-matrix.md); route existing AEP edits and inspection to the core skill rather than rebuilding the project. Before scaffolding new creative work, [refine the brief and choose a direction](../open-mograph/references/creative-direction.md). Keep exact copy, brand and exclusions. Resolve blockers, then give the working prompt and assumptions. Compare different concepts where open. Justify type, color, movement and sound from the subject.

One shape, every studio. This skill is self-contained: it carries the team
contract, and the core [`open-mograph`](../open-mograph/SKILL.md) skill
carries the motion laws. Full role detail lives in
[production-team.md](../open-mograph/references/production-team.md).

## The team

Eight roles, exactly once each in the storyboard `production.team` block:

| Role | Verdict it owns |
| --- | --- |
| `producer` | Objective, audience, message, deliverables, ship / no-ship |
| `director` | Story, staging, hero continuity, Gate 1 stills |
| `storyboard-artist` | A board that validates: scenes, timing, bridges |
| `motion-designer` | 2D animation, typography, morphs, curves |
| `3d-artist` | Three.js acts, lighting, materials, camera |
| `sound-designer` | Music, anchored SFX, mix at −14±1 LUFS, TP ≤ −1 dBTP |
| `editor` | Assembly, pacing, draft, final render once, mux |
| `qa` | Metrics plus full watch; pass/fail with timestamps |

Every scene gets one assignment: a `lead` role and optional `support` roles
that never repeat the lead. The maker never approves their own work:
director approves stills, QA approves the file, producer approves shipping.

## Workflow

1. **Producer locks the brief.** Objective, audience, message, canvas, fps,
   duration, deliverables (relative paths, at least one `.mp4`), and
   `production.audio.mode` (`silent`, `music`, `music+sfx`, `sfx-only`,
   `voice+music`). Silent means no cues anywhere; the validator enforces it.
2. **Director and sound designer record `direction`.** One shape or surface survives every
   transformation. References first; no reference, no scene.
3. **Storyboard artist boards it.** Scenes, hero/mechanic per act, bridges,
   exceptions inside budget, anchored `audioCues`, team assignments, and
   the three gates as `pending`. Then prove the contract:
   ```bash
   npx open-mograph validate-storyboard storyboard.json --require-direction
   ```
4. **Gate 1 — stills.** Render 4–8 key stills at final framing. Director
   approves against the reference board before motion code or render.
   Record `status`, `evidence`, and `approvedBy` in `production.gates`.
5. **Build by owner.** Motion designer and 3D artist build their acts
   against the same hero geometry. Editor assembles. Sound designer anchors
   approved cues to visible actions; music stays master, SFX duck under it.
6. **Gate 2 — draft.** Half-scale, full-fps draft watched in full.
   Timestamped notes, batched by owning role, maximum three rounds.
7. **Final + QA.** Render final once at locked canvas/fps, master and mux
   audio, audit the actual file, watch it with and without sound:
   ```bash
   npx open-mograph benchmark out/final.mp4 --strict
   ```
   QA verdict first, producer ship verdict second. Metrics can fail a
   video; they never pass one alone.

Gates approve in order only: `gate-1-stills`, then `gate-2-draft`, then
`final-qa`. Approved gates require evidence. The validator rejects
out-of-order approval, missing roles, uncovered scenes, and absolute or
escaping deliverable paths.

## Single-agent hat protocol

One agent can run the whole studio. Announce each hat and its one question,
write the artifact (board, stills, draft, QA report) before judging it, and
read the previous hat's file cold. Judge against the contract, not the
effort. Record every verdict in `production.gates` and re-validate after
each gate change. Batch fixes by owner; re-judge only touched beats.

With subagents, brief each role with the board and its inputs only. The
producer integrates. Roles do not edit each other's artifacts without a
handoff note.

## Reference production

`ONE SHAPE. EVERY STUDIO.` (`showcase/src/flagship/`) is the worked example:
14s at 1920×1080/60fps, one vermilion play-aperture directed, split, edited
on an AE-style timeline, set as kinetic type, rebuilt in real Three.js,
scored, and merged into the wordmark, with its production block, cue sheet,
and reproducible music generator in the repo.
