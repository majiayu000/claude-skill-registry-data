---
name: three-d-rigging
description: "Use when building or validating animation rigs."
version: 0.5.0
author: Carbo, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [3d, rigging, deformation, interfaces, validation]
    related_skills: []
---
# 3D Rigging: capabilities, interfaces and deformations

Build an editable rig from the needs of the current shot.
The deliverable is a tested interface, not a collection of controllers nor an animated performance.

## When to Use
- Build, adapt, diagnose or validate a rig intended for animation.
- Qualify a capability before promising an action or an interaction.
- Diagnose an IK/FK pop, a pole flip or an unstable deformation.
- Do not use it to decide the acting, change the edit or freely fix the animation.

## Inputs & ownership
- Read the current brief, the editable source, the versions and the requested actions.
- At run time, read `references/agent-contract.md` from the `procedural-blender-animation` pilot skill.
- If it is missing, report BLOCKED for shared modifications; prepare only the non-destructive audit.
- Read the project's conventional `handoff.md`; do not impose a local folder.
- Discover the actual software/version, units, frame rate, time range, topology and dependencies.
- Own the rig's construction, constraints, controls, skinning and interface.
- The body animator owns root/torso/limbs and their performance curves.
- The hands specialist owns fingers and contacts only after an explicit wrist/IK contract.
- The rig may expose anchors; it does not silently take control of the animated wrist.
- An independent critique proposes defects and evidence; it modifies nothing without a mandate.
- Any interface migration requires agreement, a version and a strategy for preserving existing actions.

## Procedure

### 1. Establish the need/capability/test matrix
- For each action, record the required range of motion, space, deformation, contact and control.
- Map each need to an existing capability or one to be built, then to an observable test.
- Set tolerances with the pilot according to units, projected size, frame rate and style.
- Distinguish measurable test, visual observation and need not testable with the current inputs.
**Gate:** no required need without an explicit test, owner and status.

### 2. Audit the source and transforms
- Keep an openable version before modification; inventory dependencies and actions.
- Examine rest/bind pose, hierarchy, pivots, local axes and rotation modes.
- Describe world/object/parent/local spaces and the conversions at each boundary.
- Test non-uniform, negative and inherited scales and shear in the evaluated chain.
- Do not apply the transforms of an animated rig as an automatic remedy.
- When rigging an asset already approved in a pose, or re-parenting parts of it, prove that the rig reproduces the approved pose: world matrices of every part before and after within a stated tolerance, or a still diff against the approved render. Re-parent with preserved world matrices (`procedural-blender-animation/references/visual-quality-contract.md` §7).
**Gate:** reproducible diagnosis and an approved migration plan if the data changes.

### 3. Build the minimal sufficient interface
- Load `references/control-rig-recipes.md` (skinned / rigid-parts / stretchy-segment architectures, rules for reliable IK, Blender pitfalls).
- Skinned humanoid: `scripts/humanoid_control_rig.py -- in.blend out.blend [--map auto|ue|mixamo|map.json]` builds torso, IK legs with heel/ball roll, FK/IK arms with snapping; then `scripts/qualify_control_rig.py -- out.blend` (rest, IK, roll, plants, snapping, subframes, pole).
- Separate animation controls, mechanisms and deformation; document the allowed channels.
- Name each control by function; make pivots, limits and neutral values explicit.
- Define switchable spaces and pose preservation during a space switch.
- Expose IK/FK, pole and stretch options only if useful to the need.
- Describe the contact anchor: object, space, orientation, duration and owner of the motion.
**Gate:** an animator can pose the requested actions without touching internal mechanisms.

### 4. Qualify solvers and space switches
- Perform IK-to-FK and FK-to-IK matching on representative and extreme poses.
- Compare evaluated position AND orientation before/after, on the frame and around the transition.
- Test a nearly straight limb, a pole close to the degenerate plane and a target crossing the axes.
- Test space and parent switches under supported translation, rotation and scale.
- Avoid dependency cycles between target, anchor and solved limb.
**Gate:** no discontinuity out of tolerance; impossible limits recorded, not hidden.

### 5. Qualify deformations
- Character sculpted with a closed mouth that must speak or shout: load `references/mouth-on-closed-sculpt.md` (separate the lips, jaw weights, cavity).
- Hanging element (strap, ear, braid, cable) welded to a one-piece sculpt: load `references/secondary-motion-one-piece-sculpt.md`.
- Stylized living being built from scratch with strongly bent limbs: load `references/drawn-volume-correctives.md` (volumes drawn per pose, one skin, computed correctives).
- Stylized body built by formulas (`three-d-character-modeling`): load `three-d-character-modeling/references/body-to-rig.md` (frozen neutral skin, weights by formula, computed shoulder correctives, arm root that does not stretch).
- Inspect topology, useful density, influences, weights and volume loss at the joints.
- Measure stretch, thickness and twist per zone over the whole action, not only total volume at the extreme poses (`references/workbench.md`, "Measure the skin over the whole action").
- Test bending, twisting, compression and the combinations required by the brief.
- Fix weights before adding a corrective; justify each shape key or mechanism.
- Check triggering, combination and return to neutral of correctives.
- Preserve editable data; baked geometry is not the source rig.
**Gate:** readable silhouettes and surfaces within the promised ranges, limits documented.

### 6. Run temporal stress tests
- Load `references/workbench.md` and pick the cases matching the matrix.
- Evaluate whole frames AND subframes around switches and extremes.
- Compare real-time playback, consecutive frames, curves and evaluated values; inspect the cache.
- Check anchors in their agreed spaces; delegate to the available specialized contact QA.
- Do not invent a command or guarantee for `three-d-hands-contacts`: read its actual contract.
**Gate:** each test has its source/version, range, sampling and reviewable evidence.

### 7. Deliver and hand off
- To reuse the rig: a dedicated `.blend` asset (character + rig, neutral pose, packed images, `asset_mark`), build script, tests and a notice in the project (`references/control-rig-recipes.md` §5).
- Save the editable source and required dependencies; reopen in the target environment.
- Check the same cases after reopening, with no hidden session state.
- Fill `templates/handoff.md` into the project's `handoff.md`, without overwriting other roles.
- Pass interface/version, owned/forbidden controls, evidence and risks to the next role.
**Gate:** the animator receives a reproducible interface and knows which capabilities are not validated.

## Pitfalls
- An IK that reaches its target proves neither pole stability nor rotation continuity.
- In Blender, a world-space COPY_ROTATION onto a bone copies its absolute frame: a neutral XYZ control can lay down a bone whose local Y follows world Z. Use an explicit rest-rotation adapter and test the evaluated head/tail, not just the target.
- After directly modifying via Python a custom property driving a driver, call `update_tag()` on the controller then update the depsgraph before probing; otherwise a test may observe a stale state. Also test the real animated path by changing frames.
- A consistent end-effector frame is not necessarily anatomical: a hand can perfectly respect the interface and still have the palm facing forward and the thumb pointing outward. Define the rest pose anatomically (arm hanging: palm toward the thigh, thumb forward, mirrored hands), expose it as a per-side rest orientation, and prove it by computation (thumb vs index, palm normal) plus a front/profile check render with the thumb colored.
- A clean neutral pose does not validate weights under twist or combined correctives.
- A fixed elbow pole placed above or outside the shoulder throws the elbow sideways as soon as the hand swings forward and back ("T-pose" arm): no hand position fixes it. Place the pole behind the elbow in chest space, or expose it as an animatable channel, and test it on a full swing seen from the front.
- Matching on a single frame can hide a pop between frames or at the subframe level.
- IK/FK matching exact in position but off by several degrees: the limb does not bend on a true hinge. Align the roll of the FK and IK chains so that X is the measured bend axis, lock IK and FK on X, pass the result to the deformation through `*_out` children (see `references/control-rig-recipes.md`). Compare angles with min(a, 2π−a).
- IK chain straight at rest (T-pose, hanging arm): the solver stays stretched and ignores the pole. Give the middle bone a small permanent pose rotation toward the pole (start state), never reset `MCH_` bones or bones carrying an IK, and choose `pole_angle` on a bent pose.
- A stretchy limb stretches without warning as soon as its target is out of reach, and the animator only sees it in the render. Expose stretch as an option set to zero by default, publish the maximum reach and report any target beyond it. Turning off IK stretch is not enough when it comes from a `STRETCH_TO` or a scale inherited from the torso: check the evaluated length (`three-d-body-animation/scripts/limb_probe.py`).
- Automatic secondary motion (spring on curvature, elbow or tip): deliver it off, separately per part. Applied by a global function, it ripples limbs the animator believes are held.
- **Switching mode changes the active controls:** in FK, a hand or wrist control made for IK may drive nothing, without an error. Before animating in a mode, move each control, measure the displacement of the evaluated geometry and publish the list of active controls per mode.
- A 2-bone IK pops near full extension (~97 % and above): measure that pop separately, document it as a limit and keep the animation below it, rather than mistaking it for a pole defect.
- Very stretched cartoon limb that trembles during a hold: the iterative solver places the middle joint again on every frame. Test up to the real stretch of the poses, then compute that joint directly instead of smoothing the curves (`three-d-character-modeling/references/body-to-rig.md`).
- Control rig on an imported skinned skeleton: non-deforming `CTRL_`/`MCH_` bones, deformation driven by constraints, weights and rest untouched; check the evaluated rest, then replay an approved animation through the controls and compare bones frame by frame.
- Rigid-parts model parented to empties: unparent each empty (world matrix kept) and give it a `CHILD_OF` to its bone with `inverse_matrix = (arm.matrix_world @ bone.matrix_local)⁻¹`; the rest is unchanged and everything attached to the empties keeps working. Segment without a joint: `STRETCH_TO`, volume `VOLUME_XZX`.
- Disable an animation with `animation_data.action = None`, never `animation_data_clear()`, which also removes the drivers (foot roll, IK/FK switch).
- Rig tools in a text block (`use_module`) only activate with "Auto Run Python Scripts": say so, or provide the manual run.
- A joint limit is not a substitute for an interface compatible with the action.
- Design the interface for the whole character (body, squash and volume, hands, face, secondary accessories), not for the first shot: a rig cut for one walk forces a new rig at each new action.
- Run `scripts/rig_lint.py` before any delivery (construction rules, `references/control-rig-recipes.md` §0); it replaces neither the capability matrix nor the behavior tests.
- A stable anchor proves neither a believable contact surface nor the absence of visible sliding.
- No distance, angle or frame-count threshold is universal.
- A critique may identify an acting defect without authorizing the rigger to rewrite it.
- An inherited rig that cannot hold the approved pose (wrong rest orientation, a constraint fighting the pose, a limb chain of different length) invalidates the approval; fix or replace it before animation instead of compensating per key.

## Verification
- [ ] Need/capability/test matrix complete and known limits.
- [ ] Spaces, axes, pivots, transforms and interface versioned.
- [ ] IK/FK matching and space switches checked with no observed pop.
- [ ] Pole degeneracy, scales/shear, weights and correctives tested in the required cases.
- [ ] Temporal stress tests including subframes, with evidence actually examined.
- [ ] Editable source reopened and dependencies resolved, or explicit BLOCKED status.
- [ ] Wrist and anchor control agreed with body/hands before delegation.
- [ ] PASS means criterion observed; REVISE means defect observed.
- [ ] BLOCKED means prerequisite missing; NOT_OBSERVED means observation not performed.
- [ ] An unplayed exercise is marked "protocol not executed", never presented as tested animation.
