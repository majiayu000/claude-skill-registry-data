---
name: teach
description: Teach a topic in multi-session tracks with roadmaps, sourced lessons, and drills.
disable-model-invocation: true
argument-hint: "Which topic would you like to learn about?"
---

## Workflow

1. **Resolve track, mission, and prior knowledge.**
   - Check track status via `track.py` before researching sources.
   - **Explicit topic:** Switch to an exact inactive track via `track.py`. If only fuzzy matches exist, ask whether to resume or start a new track, then end your turn.
   - **Omitted topic:** Open the sole existing track automatically. If multiple tracks exist on a fresh session, list them with progress, ask which to open or start, and end your turn. If none exist, ask for the topic, concrete outcome, and prior familiarity, then end your turn.
   - **New track or missing mission:** Interview until the goal, observable outcome, and prior familiarity are settled (ending your turn while open). Initialize or activate the track via `track.py`, write `MISSION.md`, and log disclosed prior knowledge in `learning-records/`.
2. **Confirm or update the learning roadmap.**
   - **New track or missing `ROADMAP.md`:** Run a kickoff investigation via [investigate](../investigate/SKILL.md) to map the topic and seed `RESOURCES.md`. Draft `ROADMAP.md` (goal, Mermaid concept map, and initial statuses reflecting prior knowledge), validate it via `track.py`, post its `file://` URI, and end your turn for user confirmation or edits before writing Lesson 1.
   - **Returning turn:** When the user submits drill answers, demonstrates mastery, corrects a misconception, or shifts goals, give direct feedback, update `learning-records/`, track-local `GLOSSARY.md`, and `ROADMAP.md`, and mark completion via `track.py`.
   - **Next-lesson selection (after confirmation or on returning turns):** Read `NOTES.md`, `ROADMAP.md`, and `learning-records/` to skip mastered material and pick the single next concept advancing `MISSION.md`. Flag earlier concepts `Review due` after several later lessons or a missed check, and weave one spaced-recall question into the next drill.
3. **Ground missing coverage.**
   - When `RESOURCES.md` lacks verified coverage for the next concept or sources are stale, dispatch [investigate](../investigate/SKILL.md) to record verified primary docs, repository facts, official-figure URLs with attribution, and video caption or transcript links in `.scratch/investigate/<topic>.md`. Otherwise reuse verified track sources directly.
   - Log newly verified sources in `RESOURCES.md` following `references/track-files.md` (including expert disagreements, caption vs. metadata status, and practitioner communities unless opted out).
4. **Author, validate, and deliver.**
   - Write the lesson following `references/lesson-template.md` (or durable lookup material under `reference/`). Download verified official doc figures or generate conceptual visuals in `<track>/assets/` directly (do not delegate downloads to `investigate`).
   - Validate and sync the lesson (and validate `ROADMAP.md` whenever updated) via `track.py` until each exits `0`.
   - Post the workspace `file://` URIs printed by `track.py` for the active lesson (and `ROADMAP.md` when updated, plus any newly written `reference/` path), a brief takeaway, and a prompt asking the user to answer the retrieval drill from memory before expanding answers.

## Notes

- Keep all track files (listed in [`references/track-files.md`](references/track-files.md)) strictly under `<track>/` (default `.scratch/teach/<topic-slug>/`, or pass `--root <dir>`).
- Read these references whenever needed:
  - **Invoking `.agents/skills/teach/scripts/track.py`:** [`references/track-cli.md`](references/track-cli.md)
  - **Creating or updating track workspace files:** [`references/track-files.md`](references/track-files.md)
  - **Authoring a new lesson:** [`references/lesson-template.md`](references/lesson-template.md)
