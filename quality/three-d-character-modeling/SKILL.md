---
name: three-d-character-modeling
description: "Use when modeling a full 3D character. Sheets to handoff."
version: 0.5.0
author: Carbo, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [3d, character, modeling, stylized, workflow]
    related_skills: [three-d-face-modeling, three-d-modeling, three-d-rigging, three-d-quality-review]
---
# Stylized 3D Character: from casting to a model ready to animate

Lead a complete character, alone or with several agents. The face has its own skill, `three-d-face-modeling`; this one sets the order, the references, the body, the attachments and the parallel work.

**The principle:** one difficult step at a time, judged, before extending. A whole character that is half right costs more than a head that is right.

## When to Use
- Create one or several stylized characters, or rework a character judged amateurish.
- Share several characters between agents with a consistent result.
- Do not use it for a face alone, a prop, an animal with realistic fur (`three-d-modeling/references/furred-animals.md`) or the rig (`three-d-rigging`).

## Prerequisites
- Target style shown by an image, audience, use (wide shot, close-up, speech).
- A way to produce reference sheets, and to look at them.
- `references/workbench.md` for the sheets, the body and troubleshooting; `references/body-to-rig.md` before freezing the form; `templates/character-brief.md` to delegate.

## Tools provided
| File | Role |
|---|---|
| `scripts/body_kit.py` | Torso, limbs merged into the torso, sleeves, flattened limbs, clothing, feet, collars, bands, applied panels |
| `templates/body_module.py` | Complete starting body (neutral figure, T-shirt, bare legs, four poses, demo values): copy it, fill it in, render it. It works as it is |

Copy into one folder `body_kit.py` and the scripts of the face skill (`face_kit.py`, `face_render.py`, `face_sheets.py`, `face_pass.py`, `sheet_profile.py`): same renders and same check sheets as for the head.

## Stage plan: mandatory
One plan per character, created before the first form: `three-d-modeling/scripts/stage_gate.py`, template `three-d-modeling/templates/stages-creature.json`, rules in `three-d-modeling/SKILL.md`, "Blocking stages". Give the plan to the agent with its brief; it never writes an approval itself, it asks the pilot for it.

## Procedure
### 1. Casting
A single image with several candidates side by side, in the target style, without copying the characters of the style reference. For a group, compose by **contrast** of silhouette, color and temperament.
**Gate:** the design is chosen on an image.

### 2. Sheets
Per character: general sheet, straight views, map of the parts in flat colors, construction details, then grey head, expressions and mouths. Nothing is modeled before they have been looked at one by one.
**Gate:** the sheets agree; each disagreement has a written decision.

### 3. Construction sheet
For each part: construction sentence, number of elements, material, dimensions taken from the straight views, depth order. Mark **what does not exist** on the sheet: for example no separate fingers, no teeth, no eyebrows.
**Gate:** another modeler could build the part without seeing the sheet.

### 4. Head first, one character only
Follow `three-d-face-modeling` until approval, in grey then in color. This first face sets the level, the check light and the tools.
**Gate:** this face is approved.

### 5. Freeze the method, then extend
Extract what worked into common tools, check that they give back **exactly** the approved face, and only then start the other characters, one agent per character. Contract: `templates/character-brief.md`.
**Gate:** non-regression test passed; each agent has checked sheets.

### 6. Body, in grey
**Round, smooth body**: the rest of this step. **Muscular or anatomical body, or hands with fingers**: `three-d-modeling/references/measured-cage.md`, in the order relaxed hand, fist, body in test poses, then head; `body_kit.py` cannot make muscles. A successful hand and fist first avoid redoing the arm.

Start from `templates/body_module.py`. Order: torso, limbs, hands and feet, clothing, appendages and attachments. Part-by-part construction and settings: `references/workbench.md` section 2.
1. **Scale first.** Measure the full sheet and the headless sheet separately: generated sheets rarely share the same scale, and sometimes not the same proportions. Compare the height of the bust on both before modeling. If they differ, the full sheet sets the proportions and the headless sheet only the shape of the neck and shoulders. Fix the height `NECK_Z` where the approved head sits.
2. **Time each part** outside the 3D software before the first render: a part of more than a few seconds blocks every trial. Cache each part already computed for a same pose (`once` in `templates/body_module.py`), because the sheets ask for the same one several times.
3. **Numeric checks at each pass:** `F.open` below 0.001 for each limb, axis leaving the torso only once, span of the arms and appendages equal to that of the sheet.
4. **Four poses from the first version:** neutral, arms raised, arms down, arms forward. A body judged in neutral only hides its defects.
**Gate:** sheet and 3D overlaid view by view; continuous bands; close-up without any unintended line in neutral and with raised arms; no part cuts the outline of another.

### 7. Whole character
Head and body together, at the right proportion, in color, under the light of the film. Look at the nape, the collar, the attachment of arms and legs. The neck must enter the skull while keeping its slope: a step at the nape shows neither from the front nor in front three-quarter view. Measure the distance between raised hands and head: a large head blocks short arms, so plan for it (stretchable arms in the rig, or another pose) instead of finding out at the animation stage.
**Approve the form before freezing it for the rig** (`references/body-to-rig.md`).
**Gate:** these poses hold, or the defect is passed on to the rig with an image.

### 8. The group
All the characters on the same ground, same light, relative scale of the script. Compare gloss, saturation, fineness of the eyes, thickness of the lines: a character below the others shows at once.
Deliver the modules, the sheets and `templates/handoff.md` filled in, one per character.
**Gate:** the group is approved before any animation.

## Working in parallel
- One agent owns one character, one module, one output folder. It reads the common kit and does not modify it; it reports what is missing.
- Common render lock, separate working copies, no shared file written by two agents.
- **Also split a single character** (one expression or pose per agent) as soon as the common base is proven on the hardest cases. Correct the shared defects before dispatch: otherwise each agent works around them in its own way and the result is no longer consistent.
- Freeze the base with checksums (verified at the start of the pass script, which refuses to render if the base changed): a written instruction is not enough. One contract file read by all, then a short brief per agent: its file, the known defects, the trap of its subject, a report format with remaining defects and gaps of the base.
- Give the agent the images to look at, not only their paths, and the list of defects already met.
- Require internal passes: render, open, compare, correct. A delivery without an opened image is not a delivery. Set a **limit** of passes and time, never a number of loops to complete: without a stop, an agent polishes for hours details that are invisible at the size of the film.
- Correction from the approver received while an agent is working: pass it on at once, saying whether it overrides the sheets.
- Do not touch a module that another agent is importing at that moment (approved head, kit): wait for its delivery, otherwise its renders mix two versions.
- The pilot opens the front, three-quarter and close-up images before presenting anything. The critique goes to an agent who modeled nothing.
- Compare the 3D with the reference at equal size, and label what is generated and what is rendered.

## Pitfalls
- **Starting the 3D without an approved sheet**: everything has to be redone when the design changes.
- **Several characters at once from the start**: the same error is made several times.
- **Details requested by mistake in your own prompts** (fingers, teeth, folds): reread the request before blaming the image model.
- **Style drifting from one sheet to the next**: always attach the approved sheet, never only its description.
- **Reusing an old weak part** because it exists: it pulls the whole character down.
- **Clothing laid on as a stiff shell**: it gapes as soon as the arm rises. The sleeve is a thicker limb merged into the garment, not a cone placed on it.
- **Announcing a corrected defect without a numeric check**: a reduced image hides a hole at the shoulder. Write the check, then correct, then announce.
- **Struggling with an extreme pose** (arm pressed to the body, stretched straight forward) with the computed form: keep the common range clean and leave the extreme to the rig.
- **Small detail added to "make it a hand"** (thumb, phalanx): at the scale of a simplified character it reads as a wart. If the sheet does not show it clearly, remove it.
- **Ambiguous shape from behind or from far away**: grouped appendages can form an unintended figure or allusion that no close view reveals. Look at each appendage as a silhouette, from behind and in rear three-quarter view; if it misreads, change the construction even if the sheet has this defect, and write the gap down so that nobody reverts it.
- **An agent that "improves" the common kit**: it changes the already approved faces of the others.

## Verification
- [ ] Casting, sheets and construction sheet approved before the 3D.
- [ ] A first face approved before extending.
- [ ] Common tools frozen, non-regression proven.
- [ ] Body compared with the straight views, bands and outlines checked; limbs closed (`F.open`) in the four poses.
- [ ] Test poses looked at on the whole character.
- [ ] Group compared under the same light.
- [ ] Critique by a non-author, remaining gaps written; `NOT_OBSERVED` for everything that was not opened.
