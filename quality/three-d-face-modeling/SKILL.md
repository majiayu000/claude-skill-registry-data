---
name: three-d-face-modeling
description: "Use when modeling a stylized 3D face. Smooth, gate, act."
version: 0.4.0
author: Carbo, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [3d, face, modeling, expressions, stylized]
    related_skills: [three-d-character-modeling, three-d-modeling, three-d-quality-review]
---
# Stylized 3D Face: smooth by construction, expressive, faithful to the sheet

Model a stylized head that holds in close-up: even curves, no visible support part, a face that acts as one piece, a finish that follows the sheet.

**Three ideas drive everything.**
1. **A smooth curve is not cleaned up, it is built.** A form described by thirty settings cannot have a bump; a voxel grid or merged balls always have some.
2. **The face is a single skin.** Eyelids, lips and cheeks are the skin moving, never parts laid on top.
3. **Look before believing.** A good number does not validate a form; a close-up with boosted contrast shows what a reduced sheet hides.

## When to Use
- Head of a stylized character, animal, creature or mascot, with expressions or speech.
- Rework of a face judged lumpy, stiff, varnished or disturbing (uncanny valley).
- Do not use it for a sculpted photorealistic face, nor for the body (`three-d-character-modeling`).
- **Animating the face in a shot** with expressions already modeled, or reworking weak facial animation: `references/acting-with-expressions.md`.
- **Head with relief** (jutting brow ridges, wide muzzle, deep sockets, nostrils): keep the steps, sheets and rules of this skill, but build with `three-d-modeling/references/measured-cage.md`. The `Surface` of the kit, one smoothed radius per direction, rounds off a brow ridge.

## Prerequisites
- Three sheets of the **same** face: grey clay head (front, three-quarter, side), expressions from the front with the open mouths also seen from the side, speech mouths if the character speaks. Prompts and checks: `references/workbench.md` section 1. Without them, produce them first: guessing the hidden views is a common cause of failure.
- Python with numpy, pillow and scipy outside the 3D software; Blender for the renders.
- Copy the scripts of the skill into the project and work on that frozen copy. An improvement of the kit is proposed, not slipped in while others are using it.

## Tools provided
| Script | Role |
|---|---|
| `scripts/face_kit.py` | Surface fitted to outlines, skin with mouth and eyelids, eyes, eyebrows, tongue, smooth primitives, matte material |
| `scripts/sheet_profile.py` | Reads the edges of each view of a grey sheet |
| `scripts/face_pass.py` | **The command of each pass**: forms on the CPU, images under the GPU lock, sheets, comparison with the previous pass, limit |
| `scripts/face_render.py` | Check renders identical for every head; builds each expression only once |
| `scripts/face_sheets.py` | Reference against 3D sheets, and close-up with boosted contrast; refuses images from another version |

`templates/face_module.py` is the starting module: copy it, fill it in, render it. It works as it is, with neutral **demo values**. The defaults of the kit are demo values too: every position, size and color comes from your own sheets.

## Stage plan: mandatory
Before the first form, create the plan with `three-d-modeling/scripts/stage_gate.py init` (template `three-d-modeling/templates/stages-creature.json`). `face_pass.py` reads it and **refuses** the expressions while the expression sheet is not approved. `--no-stages "reason"` allows a technical trial, which announces itself as such and is not a delivery.

## Procedure
### 1. Check the sheets before modeling
Look at them one by one. Reject and redo a sheet whose front view is not symmetrical, where a part hides an eye, or that does not look like the approved character. Write down what must be ignored (hand, prop, clothing).
Check the agreement by calculation: `three-d-modeling/scripts/sheet_measure.py agree` predicts the three-quarter view from the front and the side. Then read, in percent of the head width: spacing and size of the eyes, height and projection of the brow ridges, nostrils, height and **width** of the mouth, place of the ears. A small error on one of them is enough to change the character.
**Gate:** the three sheets show the same face; disagreements are settled in writing. When nothing else decides, the sheet on which the character was approved wins.

### 2. Describe the construction in words
For each part: how it is made, how many elements, what passes in front of what, where it attaches. Expected level: "smooth rod in the centre, large round lobes on both sides, same axis, attached behind the outline", or "thick shell, round rim, hollow open to the front, root sunk in the skull". A badly described part will be badly modeled, whatever the number of retouches.
**Gate:** each part has its sentence, its number of elements and its depth order.

### 3. Skull
Read 8 to 15 points per outline (front, fore and back of the side view) with `sheet_profile.py`, only where the edge is that of the skull; complete the hidden zones with an even curve. Build a `Surface`.
**Gate:** mean gap below about 2 thousandths of the head; continuous reflection bands.

### 4. Eyes, mouth, eyebrows, in grey
Start from the demo settings of the kit, set position and size from the front sheet, render `forms`. Grey clay, bare eyeballs: color would hide the defects.
Muzzle, rigid jaws or snout: `references/workbench.md` section 3, before writing any form.
**Gate:** at equal size, eye, mouth and eyebrows fall in the same place as on the sheet.

### 5. Attached parts
Ears, horns, fins, crests, hair masses: attached **behind** the outline seen from the front, secondary elements on the axis of their rod. Check: `Surface.free_outline` is 0.
**Gate:** seen from the front, the outline of the head stays a complete arc, unless the sheet interrupts it.

### 6. Expressions
Fit mouth, eyelids, eyebrows, cheeks and gaze **together**, expression by expression, next to the sheet. Starting table and frequent errors: `references/workbench.md` section 4.
The expression sheet gives the emotion and its construction; the approved head keeps its proportions. Transpose, and invent what is missing: `three-d-modeling/SKILL.md`, "When the reference does not fit the model".
**One agent per expression** is possible when each needs several passes: first the common base, proven on a neutral, an open mouth and closed eyes, then frozen. Rules: `three-d-character-modeling/SKILL.md`, "Working in parallel"; settings of a head with relief: `three-d-modeling/references/measured-cage.md` section 7. Give each agent the neighbouring emotion it must not be confused with (sad / worried, determined / angry, joy / laugh), then judge all of them side by side.
Also measure the **share of mouth visible from the front** (visible height / head width) on the sheet and on the 3D, for every open mouth: a protruding muzzle or upper jaw hides it without the silhouette showing it.
**Gate:** someone who does not know the character names each expression without a caption; none moves the mouth only; visible mouth close to the sheet.

### 7. Close-up
Render the `closeup` mode on four expressions, including a wide-open mouth and a closed eye. On the right, any hidden edge, notch or part that sticks out appears as a line.
**Gate:** only the intended lines appear (outline of the eye, lips, lashes, drawn folds).

### 8. Color
Colors read on the sheet, compared under the render light, since shadow dulls them. The kit provides a matte material: no highlight hides the form while it is being judged. Then apply the finish of the sheet; a gloss that is not on the sheet makes skin look varnished. A standard view transform keeps flat colors; a filmic one washes them out.
**Gate:** colors and finish recognized next to the sheet.

### 9. Critique and delivery
Critique part by part by an agent who modeled nothing, with the measured gaps. Correct the most visible defects, then check the close-up again: one correction often breaks something else.
Deliver the module, the sheets and `templates/handoff.md` filled in.
**Gate:** no blocking defect; every remaining gap is written and accepted by the approver.

## Stopping rule
- **Defect still disturbing after two passes without visible progress** on the same part: it is no longer a matter of settings. Go back to step 2, look at a close-up of the reference and change the construction.
- **No visible difference** between two passes at the size of the film, or limit of the brief reached: deliver with the remaining gaps written down. `face_pass.py` keeps the numbered sheets in `passes/`, measures what changed, reports a barely visible difference and refuses a pass beyond the limit (`--max`). `--extend "reason"` opens a new series: reviewer feedback or blocking defect only.

## Keeping trials fast
- Render only the modes touched by the change; the complete series (forms, bands, expressions, color, closeup) is for the first version and the delivery.
- Run `face_pass.py` in the background: the GPU is reserved for the images only, not while the forms are computed. A module already articulated (same objects reposed from one image to the next) is rendered directly, without this gain.
- A single expression (`face_pass.py MODULE sad ...`) is judged on its image; the complete sheet requires rendering everything in the same version.
- Lower `res` for trials, restore it before the close-up and the delivery.
- **Stubborn expression: compare four variants in a single render** instead of changing one value at a time. A throwaway module imports the head, adds the variants to **its** dictionary of expressions (`T.EXPR.update(...)`, because `head()` reads that of the original module) and writes to another folder. Put them on one sheet, carry over the best one, delete the module.
- Time each part once: the slowest is replaced or cached before multiplying the passes.

## Pitfalls
- **Merged balls, smoothed voxels**: hollows and bumps never round, quality capped at once.
- **Eyelid as a separate part**, even with a faded edge: its edge cuts across the cheek in close-up.
- **Whole eyeball behind the skin**: it comes out in the open mouth. Keep only the useful cap, and no eyeball when the eye is closed.
- **Appendage hung on the edge of the face**: its base bites into the outline and the roundness is lost.
- **Rod laid in front of its lobes**: the two look shifted. Same axis, same depth, rod barely thicker.
- **String of small beads** instead of large lobes: fewer elements, bigger, overlapping by about a third.
- **Folds, nostrils, teeth added by reflex**: model only what the sheet shows.
- **Automatic fitting to the silhouette**: the score rises and the part twists. Read the axis by hand on two views, keep the number as an alert.
- **Eyebrows curved upwards on sad and worried**: they read as "surprised". Inner end high, inverted curvature.
- **Pupils exactly centred**: the gaze looks empty. Turn both eyes slightly towards the nose so that they converge.
- **Pointed mouth corners**: round the outline itself, not the mesh.
- **Judging on a reduced sheet**: open at least the front and three-quarter views at full size.
- **Announcing a proportion defect by eye** ("eyes too small"): if the sheet and the 3D are not framed alike, the impression is false. Measure in percent of the head width before reporting or correcting.
- **"Determined" that reads as "angry"**: thick or hooked eyelids and no smile. Thin eyelids, almost straight, small visible smile.
- **Believing a change was made**: check the time of the images before judging them; a script that stopped leaves the old ones in place.

## Verification
- [ ] Three consistent sheets, checked, disagreements settled.
- [ ] Construction of each part described before modeling.
- [ ] Reference and 3D looked at at equal size: front, three-quarter, side; top, underside and back looked at on their own.
- [ ] Eyes, brow ridges, nostrils, mouth (height and width), ears measured; worst gap and unmeasured values written down.
- [ ] Continuous reflection bands; close-up without any unintended line.
- [ ] Complete front outline, `free_outline` at 0 for each attached part.
- [ ] Every expression can be named, whole face at work.
- [ ] Colors and finish compared with the sheet.
- [ ] Critique by a non-author, remaining gaps written. Transition from one expression to another: read in motion, otherwise `NOT_OBSERVED`.
