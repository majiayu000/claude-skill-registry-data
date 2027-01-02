---
name: three-d-staging
description: "Use when designing 3D story, staging and cameras."
version: 0.5.0
author: Carbo, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [3d, staging, story, storyboard, camera]
    related_skills: []
---
# 3D Staging: story, intent and the viewer's eye

Turn a brief into testable narrative and visual proposals.
The pilot remains `procedural-blender-animation`; this specialty does not direct the whole production.
Own the storyboard and the working cameras, not the body animation; the final camera belongs to `three-d-mise-en-scene` when that role is active.
Related: `three-d-mise-en-scene` turns this intent, beats and storyboard into measured framing, cuts, speed and retiming for the whole film (cameras, EDL, animatic, re-applicable staging script); staging keeps the intent.

## When to Use
- Design a short story, a sequence, an intent or an art target.
- Go from a brief to a beat sheet, a storyboard and then an animatic.
- Diagnose a hard-to-read action, a confusing cut or a misleading perspective.
- Do not use it to directly fix the rig, the mesh or the body curves.

## Prerequisites
- Read the current brief, deliverables, audience, duration and distribution constraints.
- Identify the authorized references and what is an observation versus a proposal.
- Discover the tools actually available; no specialized tool is mandatory.
- Read the pilot's common contract: [agent-contract](../procedural-blender-animation/references/agent-contract.md).
- If this contract is missing, report it to the pilot before any shared write.
- Assign file owners; only one writer per file at a time.
- Clarify rig/animation boundaries in the project; do not infer them from an agent's name.
- Load `references/workbench.md` and prepare `templates/handoff.md`.

## Inputs and outputs
- Inputs: message, stakes, action, audience, constraints, assets and project state.
- Outputs: versioned intent, art targets, beats, storyboard, camera and animatic.
- Accompany each decision with its rationale and its readability test.
- Define local criteria before the variants, not after picking the favorite.

## Procedure

### 1. State the intent
Write what the viewer must understand, anticipate and feel.
Distinguish subject, observable event and the change between start and end.
Express art targets as visible cues, with no promise of studio quality.
When effects or techniques are part of the brief (a trailer, a showcase), define first the protagonist's intention, the obstacle and the response; tie every effect to a discovery, threat, action or consequence the viewer reads. Let the film demonstrate mastery through the story rather than through a sequence of named capabilities; style comparisons and making-of captions only on explicit request.
For a brand or presentation film, start from the real offer and the current identity of the client, then look for the image where the most spectacular moment is also the message. Test: if the story works as well with another name at the end, it does not serve the brand. The protagonist lives the audience's problem instead of commenting on it, fails before succeeding, and the whole reads without sound.
When supplied voices or texts are reused, check what they suggest about the offer; correct a gap in the image or on the end card, in the client's own words, never with an invented promise or figure.
**Output:** intent sheet with approved priorities and exclusions, or flagged hypotheses.
**Gate:** each objective maps to an observable event or visual choice.

### 2. Build the beat sheet
Break the sequence into units of change, not a list of movements.
For each beat: incoming state, new information, action, consequence and transition.
Estimate durations as hypotheses; identify comprehension dependencies.
Delete or merge beats that change nothing for the viewer.
In an object or product film, name what the viewer should want and what shows it: a change, a use, a craft, a detail, a calm presence. Then plan the images that prove it. When the end state equals the start (a loop, taken apart then reassembled, opened then closed), state what the viewer has learned in between; if the answer is nothing, give the action a stake or a visible consequence.
Draw the tempo map: lulls, escalation and payoff. A sequence of equal-intensity beats, or of effects with no cause, reads as a catalogue.
**Output:** ordered beat sheet with target duration and function of each beat.
**Gate:** the causal link can be explained without describing any production technique.

### 3. Explore the storyboard
Draw several solutions for risky beats before detailing.
Compose masses, lines of action, overlaps and negative space.
Describe the intended pose by silhouette or sketch; delegate its body execution.
Plan where the eye enters and exits, not just the beauty of a panel.
**Output:** numbered storyboard with action, duration, direction and intent for each frame.
**Gate:** the essential moments remain identifiable as small thumbnails.

### 4. Design camera and perspective
Set framing, height, distance and perspective according to the intended reading.
Distinguish camera move from perspective change; compare with a constant subject.
Check depth, occlusion, apparent scale and room for the upcoming action.
Measure the subject's share of the frame over the whole duration and set a minimum for shots meant to create desire: a tall thin subject in a wide frame shrinks the subject when it should seduce. Reduce gaps, tighten, or let a secondary part leave the frame rather than pulling back to show everything.
Motivate each move: reveal, follow, compare or redirect attention.
Treat effects, light and impact sounds as staging tools, because they draw the eye: place them where the viewer must look at that instant, brief, without hiding the action or its supports.
Vary shot size, angle and movement only when the beat changes; repeating the same framing flattens the tempo, and change without motivation reads as restless.
Avoid moving a body to compensate for a camera decision without its owner's agreement.
**Output:** versioned camera proposal and spatial diagram of the relevant axes.
**Gate:** subject, spatial relationship and the eye's destination remain readable.

### 5. Organize continuity and editing
Note axes, screen directions, eyelines, match cuts on action and spatial landmarks.
Check that each effect follows from a visible cause in a previous or the same shot, and that gazes point at what the next shot reveals.
Test cuts on both sides, with the necessary context.
A deliberate break is acceptable if its effect is understood and documented.
Examine the focal hierarchy in motion, including secondary elements.
**Output:** table of cuts/continuity and risks, with a keep/fix decision.
**Gate:** no unintended ambiguity changes the meaning of the action.

### 6. Cut the animatic
Assemble the images or mockups at the delivery frame rate and aspect ratio.
Include real durations and temp sound only if useful and authorized.
Use static poses or proxies; do not take ownership of the acting.
Watch at real speed, then isolate ambiguous intervals for diagnosis.
**Output:** complete readable animatic, with timecodes and export settings.
**Gate:** information arrives in the agreed order and rhythm.

### 7. Critique and hand off
Do a pass without explanatory notes, then compare the interpretation with the objectives.
If no observer is available, state self-review and its limit.
Keep this artistic pass separate from the technical audit; record it with `three-d-quality-review/templates/artistic-review.md`. A passing technical audit is not a staging approval.
Fix one family of problems at a time: causality, framing, continuity, duration.
Pass intents and constraints to the relevant owners, not imposed curves.
**Output:** handoff, media, list of decisions and change requests.
**Gate:** each remaining defect has an explicit impact, owner and status.

## Tools and evidence
- Use `read_file` and `search_files` to discover existing documents.
- Use the available tools to create and play the real exports; do not invent a preview.
- Examine images with `vision_analyze` when they are available.
- A contact sheet does not prove temporal playback; declare what was actually seen.
- Keep shot IDs, versions, timecodes and review conditions in the project.
- Project-specific art parameters do not become universal rules.

## Pitfalls
- A clear silhouette can still communicate the wrong intent.
- A moving camera replaces neither a useful beat nor an understandable cut.
- An attractive still image proves neither rhythm nor continuity.
- Do not impose an old palette, an old angle or an inherited narrative structure.
- Do not mask an acting defect by rewriting the body without a mandate.
- An effects catalogue with no protagonist intention is a demo reel, not a story; green tests do not make it cinematic.
- When the client stops after the storyboard, produce no animatic or video before approval.
- To reveal the whole subject after a tight insert, compare on the animatic a continuous pull-back of the same camera with a cut, and keep the one that serves the intended effect.

## Verification
- [ ] Intent, art targets and readability criteria are made explicit.
- [ ] Beat sheet, storyboard, camera and animatic correspond to the same version.
- [ ] Silhouette, negative space, attention and perspective have recorded observations.
- [ ] Continuity, axes and cuts were examined along with their neighboring intervals.
- [ ] Animatic watched at real speed, otherwise temporal check `NOT_OBSERVED`.
- [ ] Camera/storyboard ownership respected; body requests passed to the owner.
- [ ] Handoff distinguishes `PASS`, `REVISE`, `BLOCKED` and `NOT_OBSERVED` with evidence.
- [ ] No exercise or media is declared validated without actual execution or observation.
