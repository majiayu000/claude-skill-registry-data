---
name: three-d-motion-principles
description: "Use when a motion feels wrong. Doubt, sheet, before/after."
version: 0.1.0
author: Carbo, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [3d, animation, timing, weight, acting, principles]
    related_skills: []
---
# Motion principles: one doubt, one sheet, one test

A set of short sheets, one per motion problem, for the moment when an animation choice is in doubt.
They gather common animation craft and rules tested in 3D on few cases; figures are starting points to test.

The pilot remains `procedural-blender-animation`. The body belongs to `three-d-body-animation`, which also holds the general theory (spacing, breakdowns, line of action, gravity). This skill answers a question; it owns no channel and no file of the shot.

## When to Use
- Doubt about a timing, a spacing, a pose, a passage, a weight, a walk, a reaction.
- A movement passes the checks but feels wrong, stiff, floating or dull.
- Two solutions seem defensible, or a reviewer refuses the same defect twice.
- Do not use it to repair a penetration, a rig or a render, or to reopen a choice that the production has already approved.

## Procedure
### 1. State the doubt
Write one precise question: action, body type or temperament, what hesitates, frames. "How many frames between contact and lowest point when a heavy character carries a crate?", not "Is the walk good?".
If you cannot name the problem, read the motion in the order given by `references/workbench.md`.
**Gate:** the question can receive a wrong answer.

### 2. Open the sheet
Find the problem in the index and open that sheet, not all of them. Compare its "Signs" with the frames. If they do not match, go back to the index.
No sheet: look in `three-d-body-animation` and the other specialties, then at a filmed reference. Write "assumed" for any rule recalled without a source.
**Gate:** the signs of the sheet are visible on named frames.

### 3. Apply it
- `classical practice` = long-known craft, made for drawing: translate it with `references/workbench.md` section 3.
- `3D adaptation` = deduced or tested in 3D, on few cases: open to discussion.
- Replace each starting figure by a measure when the shot allows it: reference, voice, gravity.
- Adapt to the character along three axes: mass (light to heavy), energy (calm to agitated), restraint (contained to demonstrative). The rule stays, the dose changes.

**Gate:** the values chosen are written, with their origin.

### 4. Test it
Make a 3-second before/after where only that rule differs: same poses, durations, camera and sound. Protocol: `references/workbench.md` section 4.
**Gate:** the difference is visible at real speed and neither version has a penetration.

### 5. Decide and hand off
Fill in `templates/handoff.md`: doubt, sheet, difference, evidence, decision. The owner of the animation carries the change into the shot. An agent that cannot ask takes the choice that is easiest to undo and reports it.
**Gate:** decision written, with what was not verified.

## Precedence
1. No interpenetration.
2. Story: what must be understood.
3. Rules approved for the production.
4. The sheet.
5. General habits.

A sheet that contradicts an approved rule does not replace it: show both versions and let the person in charge decide.

## Index
| Problem | Sheet |
|---|---|
| Something or someone has no weight; where to start | `references/missing-weight.md` |
| Lifting, holding, dropping a heavy object | `references/lifting-a-heavy-object.md` |
| Small object in one hand, light or heavy | `references/one-hand-pickup.md` |
| Walking under a load | `references/carrying-a-load.md` |
| Touching, leaning, pushing | `references/touch-lean-push.md` |
| Pulling something that resists | `references/pulling-resistance.md` |
| Grabbing a load and throwing it | `references/throwing-a-load.md` |
| Striking; frame of an impact sound | `references/striking-and-impact.md` |
| Effort that does not match the voice | `references/effort-on-sound.md` |
| Stopping, braking, foot that lands | `references/stopping-and-braking.md` |
| Skid, change of direction at speed | `references/skids-and-turns.md` |
| Dance without weight | `references/dance-without-weight.md` |
| Falling object, splash | `references/falling-by-material.md` |
| Right rhythm, dull scene | `references/rhythm-contrast.md` |
| Shaking, shivering, vibrating | `references/shaking-and-vibration.md` |
| Strap, scarf or tail that cracks | `references/whip-crack.md` |
| Tail, ear, rope, hanging body | `references/waves-and-swinging.md` |
| Cloth, hair, soft parts after a stop | `references/soft-parts-after-a-stop.md` |
| Laughing | `references/laughing.md` |
| Turning the head, when to blink | `references/head-turns.md` |
| **Correct but stiff; where to start** | `references/correct-but-stiff.md` |
| Dull passage between two good poses | `references/breakdown-with-intent.md` |
| Absurd middle frame, shape that changes too early | `references/wrong-in-between.md` |
| Head or mass that glides | `references/gliding-mass.md` |
| Everything starts and stops together, turning around | `references/one-block-motion.md` |
| Arm, hand or paw stiff as a plank | `references/plank-limb.md` |
| Pose or cycle too symmetrical | `references/mirrored-sides.md` |
| Nothing compensates; swaying pelvis | `references/counterbalance-and-hips.md` |
| Back with a constant curve, leaning over | `references/back-that-never-reverses.md` |
| Clapping, tapping, small hand gesture | `references/small-hand-gestures.md` |
| Rigid face, chewing, stretching | `references/rigid-face.md` |
| Expression that changes all at once | `references/staged-expression.md` |
| Action not understood at first sight | `references/unreadable-action.md` |
| Arc, wave, eight or straight line | `references/arcs-and-straight-lines.md` |
| Toward the camera, orbit, dust | `references/toward-camera-and-orbits.md` |

Tool: `scripts/shake_order.py` prints the frame order of an intended shake.

## Pitfalls
- Applying five sheets at once: nobody knows what helped. One rule per test.
- Taking a starting figure for a law. Mass, size, style and frame rate change it.
- Weakening the "before" version so that the sheet wins.
- Exaggerating a pose when the defect is a passage or an offset.
- Adding overlap everywhere: a stable body makes the offsets readable. None at a grip, a support or an impact.
- Copying from drawing what a rig must not do: limbs that lengthen, joints that bend the wrong way.
- Forcing expressive suppleness on a realistic animal or a machine: measured contacts and mechanics come first.
- Leaving an intended slide or shake undeclared: the next check removes it as a defect.

## Verification
- [ ] The doubt is one precise question, with frames.
- [ ] The signs of the chosen sheet were seen on those frames.
- [ ] Only the tested rule differs between the two versions.
- [ ] No penetration, constant limb length, joint limits respected in both.
- [ ] The check at the end of the sheet was done, and the comparison watched at real speed; otherwise `NOT_OBSERVED`.
- [ ] Production rules respected, or the conflict shown to the person in charge.
- [ ] Handoff filled in; no test described as run without its files.
