---
name: three-d-body-animation
description: "Use when animating body action and performance."
version: 0.4.0
author: Carbo, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [3d, animation, body, acting, timing, blocking]
    related_skills: []
---
# Body animation: intent, support and trajectories

Turn an intent into body action that reads clearly and can be verified in the current shot.
The work covers poses and how they evolve; it replaces neither rig construction nor independent critique.

## When to Use
- Design or fix a body performance, a locomotion move or an interaction.
- Go from a beat to poses, breakdowns, curves and previews that can be evaluated.
- Diagnose floatiness, missing weight, uniform rhythm or unreadable trajectories.
- Do not use to build the rig or to implicitly take control of the fingers.

## Inputs & ownership
- Read the brief, intent, beats, duration, camera framing, constraints and references of the current project.
- At run time, read `references/agent-contract.md` from the pilot skill `procedural-blender-animation`.
- If it is missing, report BLOCKED for shared work; limit action to non-destructive auditing.
- Read the project's conventional `handoff.md` and the interface/version of the rig actually delivered.
- Discover frame rate, units, frame range, constraints, caches and available controls.
- Own root/torso/limbs: trajectories, curves and performance intent.
- The rigger owns construction and interfaces; request a missing capability rather than modifying their mechanisms.
- The hands specialist owns fingers and contacts only after an explicit wrist/IK contract.
- Write down who animates each wrist channel, in which space and over which range.
- Without a contract, keep the wrist on the body side and do not delegate writing it.
- The independent critic reviews the media; they do not change the scene without a mandate.
- Camera, duration or action changes outside the mandate: propose to the pilot, do not impose.

## Start here
- **Strong action from zero to render** (jump, leap, run, fall): `references/creature-action-pipeline.md`.
- **Body that leaves the ground, falls or lands:** `references/weight-and-gravity.md`, from the blocking on.
- **Unnatural passage between two good poses:** `references/breakdown-logic.md`.
- **Even rhythm, soft impact:** `references/timing-and-spacing.md`.
- **Right poses, stiff motion, or a more cartoon version:** `references/line-of-action.md`.
- **Broken or twisted limb on an existing animation:** `references/pose-restoration.md`.
- **One motion problem to understand** (weight, lifting, impact, stopping): skill `three-d-motion-principles`.

## Procedure
### 1. Break down intent and action
- For each beat, write: goal, readable change, physical action and expected result.
- Choose an observable starting pose, body decision and resolution.
- Define priorities and tolerances: readability, support, contacts, rhythm, rig limits.
- Distinguish observed reference from interpretation; do not import the acting of an older shot.
**Gate:** every beat has an action and a reading criterion, not just an abstract emotion.

### 2. Check capabilities and set up the space
- If the character has no control rig yet, have one built and qualified first (`three-d-rigging` skill, `three-d-rigging/scripts/humanoid_control_rig.py` for a skinned humanoid): a support plan is written on foot and body controls, not bone by bone.
- Try the required ranges of motion with the authorized controls, on a reversible version.
- Record the world/local/parent spaces, pivots and IK/FK modes used.
- Note support targets, planned anchors and their associated spaces.
- Build the wrist/IK contract before any handoff to hands; no channel has two authorities.
- When animating a character from an approved still pose, the rig or controls used must reproduce that pose at the first frame (compare world matrices or the rendered still); a rig that cannot hold the approved pose is reported, not inherited.
- Report rig defects with pose/frame/evidence rather than compensating in every key.
**Gate:** no essential action relies on an unqualified capability or an unowned channel.

### 2 bis. Golden poses, measured
- For a sequence of a living being, generate or choose one reference picture per golden pose and breakdown, plus its opposite view, and get them approved. Producing and reproducing them: `references/pose-matching.md`, sheet `templates/golden-poses.md`; checks: `references/pose-fidelity.md`.
- Reproduce the poses on the rig, then **measure**: skeleton drawn on the reference, same joints projected from the rig (`scripts/joint_limits_audit.py --project`), compared by `scripts/pose_skeleton_check.py`. A comparison by eye does not count. Orientation of hands, feet and head: `scripts/roll_sheet.py`.
- Test each breakdown both ways before animating: B follows from A and causes C.
- Start the plan `three-d-modeling/templates/stages-animation.json`: its pose stage is refused without this measure.
**Gate:** every pose within limits, or its remaining gaps written with figures and cause.

### 3. Build the blocking
- Set the start, any useful anticipation, the action, any impacts and the resolution according to the beat.
- Place supports, pelvis, chest and limbs in an order driven by mechanics and style.
- Add the breakdowns that define the path, weight transfer and support changes: at least one per support change. Measure their order with `scripts/motion_path.py contacts`.
- **Unfold the motion from the blocking on:** for each large gesture or move, note what starts first, what follows, what is held back and what stops last (gaze, head, chest, pelvis, limbs, accessories). A body whose parts all start and stop on the same frame reads as a rigid block. Offset instants, do not deform a limb; only parts tied by a grip, a support or an impact land together.
- Check silhouette and lines of action in the delivery camera, then off-camera for diagnosis.
- Judge the blocking without interpolation (each pose held until the next): if action and rhythm do not read, correct the poses; curves would hide the lack behind a floating motion.
- Watch a full preview at target speed; isolated poses do not prove rhythm.
**Gate:** intent and support changes read clearly before polishing curves.

### 3b. Animate the limbs (arms, free legs, jointed appendages)
A limb whose shape changes before the gesture reads ruins the acting, even on a good body.
- **Constant length:** measure each segment at rest and keep it for the whole film. If a pose is out of reach, change the pose, never the limb: on a short-limbed character, amplitude comes from pelvis, chest, head and prop. A stylised stretch is a choice written in the brief, limited to an accent of one or two frames. Only a leg built without a knee may shorten by squash during a step (`references/mocap-locomotion.md`).
- **Pose to pose with joint rotations (FK) by default:** shoulder, elbow, wrist, 3 to 5 key poses per gesture (start, preparation, passing, accent, hold), the hold keyed twice. IK only when an outside point really resists, with the target in reach. Holding a free object does not require it: the fist drives the object.
- **Lag by offsetting keys**, one or two frames from root to tip, none at a grip or an impact. No automatic spring on curvature or elbow: it also reacts to the character's travel and makes a held limb ripple. Drop the lag when the hand must turn over before it arrives: the offset leaves too few frames and the hand flips.
- **A fast gesture that must snap (hit, throw, whip):** the tip covers its largest distance in the LAST interval before the accent, then almost stops while the body absorbs. If shoulder and chest have already finished, it reads as a push, and delaying the hand changes little: keep the elbow bent and the chest turning until the frame before, with the same arrival frame and limb length.
- **Avoid collisions by choosing the pose:** a frame-by-frame correction of hand or pole creates one key per frame, destroys the holds and makes the elbow jump. Search a grid of angles, keep the poses closest to the target, sort them by distance to the mesh, then check the projection in the film camera.
- **Tip readable in the shot camera:** during accent and hold, the whole hand or paw is in frame, on a different colour or value. If the background merges with it, its owner clears the background; do not bend a good gesture.
- **Prove the technique on one gesture of 2 to 3 s before extending it:** consecutive frames cropped on the limb, then `scripts/limb_probe.py`. Reading the measurements, tuning a snap, exaggerating a hit and matching poses at a cut: `references/workbench.md` § Limbs and § Exaggerated hit. A held rope or cable: `three-d-hands-contacts/references/workbench.md`.
**Gate:** each pose can be named without a caption, and the limb changes shape only at its joints.

### 4. Build timing, spacing and trajectories
- Choose when the action starts, accelerates, changes and ends; justify deliberate holds.
- Space poses according to force and intent, not with the same easing everywhere.
- Inspect root/torso/limb arcs in world space AND in camera projection, one dot per frame, pelvis first (`scripts/motion_path.py`).
- Compare trajectories with a fixed diagnostic camera if the moving camera hides a defect.
- Keep useful breakdowns; do not add keys to hide a path problem.
**Gate:** accelerations, stops and trajectories serve the beat without unintended drift.

### 5. Resolve force, support and impacts
- Locate the estimated mass/center of mass (COM), support and direction of force according to the chosen style.
- Distinguish static balance from dynamic phases; do not force the COM inside the support while airborne.
- In flight the whole body follows a single throw: its centre of gravity, not the pelvis, under one constant gravity (`scripts/ballistic_body.py`). At contact, what nothing holds keeps falling.
- Test every bone against ground and set edges at every frame.
- Sequence loading, transfer, push-off, impact and recovery in causal order.
- Check for sliding, penetration, artificial locking and support changes.
- For a hand contact, coordinate the agreed wrist; do not promise finger QA.
**Gate:** support and body response make the force understandable in the timed preview.

### 6. Move to curves and choose the overlap
- Check interpolation, tangents, overshoot, continuity and rotations of the modified channels.
- Compare evaluated positions with curves: a smooth curve can still produce a wrong trajectory.
- Choose lags and damping per segment, material, intent and phase of the gesture.
- Check that starts AND stops overlap as planned in the blocking, without everything moving all the time (`references/workbench.md` § Chosen overlap and holds).
- Do not add uniform springs; preserve intentional silences, stops and holds.
- Inspect neighboring frames and sub-frames at impacts, IK/FK switches and contacts.
**Gate:** the spline keeps the approved blocking and introduces no new mechanical defect.

### 7. Diagnose, then hand off
- Load `references/workbench.md`; isolate pose, timing, spacing, camera, rig or contact defects.
- For a loopable locomotion cycle, load `references/locomotion-cycles.md` (frozen phases, continuous loop seam, scrolling ground, loop and sliding checks).
- For a character riding or driving something (vehicle, machine, mount), load `procedural-blender-animation/references/mechanical-motion.md`: the carrier's motion is mechanical, the rider's acting is a decision tied to its events.
- For a walk, a run, a jump or a start (with or without a reference capture, humanoid or not), load `references/mocap-locomotion.md`: measure a capture (`scripts/mocap_features.py`, `scripts/cycle_fit.py`), transfer it (`scripts/retarget_world_delta.py`) or, for a rig that does not resemble the captured skeleton, transfer it through its measurements (`scripts/retarget_features_controls.py` + JSON map), or as a last resort plan the motion (`scripts/gait_planner.py`, then `scripts/apply_gait_rig.py` for a humanoid control rig or `scripts/apply_gait_controls.py` + JSON map for any other rig), then probe (`scripts/locomotion_probes.py`) before any preview.
- Before using a capture, look at it: `scripts/view_mocap_clip.py` (stick figures, side + front); describe lean, arms, heels, flight, then decide what transfers to the target anatomy.
- If a generated gesture or locomotion stays unconvincing, do not stack amplifications and corrections (procedural plan, springs or transferred capture): change the technique and redesign the gesture too, since removing the technical defect does not make a badly chosen action right. Switch to pose to pose (`references/locomotion-cycles.md` § 0); start from a reference sheet of the target style, validate the rendered key-pose sheet first, then animate with few keys. The capture then serves only as a rhythm reference.
- Judge motion in grey, every frame. Judge and compare appearance with the final render engine and lighting (e.g. Cycles, studio lighting, motion blur), not on a flat grey preview: presentation strongly changes the quality judgement.
- Fix the top-priority cause, then re-watch the whole affected range at target speed.
- After a revision, compare old | new version in one side-by-side preview (e.g. ffmpeg `hstack`, same duration): the difference reads better than in two separate videos.
- Give the independent critic the media actually produced; distinguish stills from animated playback.
- Read the actual tools of `three-d-hands-contacts` if available; do not invent their guarantees.
- Record the editable source/version and fill in `templates/handoff.md` in the project.
**Gate:** documented criteria, inspected evidence and a next role with no ambiguity of authority.

## Pitfalls
- Free foot that is long compared with the leg (large shoe, flipper, paw): tilt it about the ANKLE then set its ground clearance, never with the roll property (pivot on the ball): the roll lifts the ankle by shoe length × sin(angle), squashes the leg and drives the shoe into the body. Keep the free foot close to the ground as it passes under the hip.
- Human capture on a simplified leg without a knee: the transferred ankle rises straight toward the hip (heel kick, knee drive) and the shoe enters the leg or body. Bound the leg length on both sides (`min_extension` and `max_extension`), reduce the foot lift, let the body rise as the foot passes under the hip, then smooth the paths and probe the compression.
- Transferring a capture onto other proportions: compare leg/height, head/height and foot/leg ratios with the source, then measure what stops reading (bob, flight, body lean). Amplify it only when the brief is stylised; a realistic child or a short adult needs a reference of the same build, not an exaggerated adult. Judge in side view.
- Angles exported by `mocap_features.py`: the (lateral, forward, up) frame is left-handed; the angles are corrected to follow the documented convention (+x = leaning forward). To reuse an exact rotation, take the `*_q` quaternions.
- Plan the body before the feet in a script: place the feet relative to the body path (strike ahead of the body at each strike time, planted until lift-off), then lower the body wherever a stance leg would exceed ~95 % of its length. A body that "follows the feet" as it goes makes the plants slide and over-extends the legs.
- Stance → swing of a foot: the swing start matrix must use the same pivot as the stance roll (ball at lift-off, heel at strike), otherwise the foot pops on the first swing frame. Counter-flex the toes at the start of the swing, otherwise the tip goes through the ground.
- Retarget: lock the contact point (ball) during source stance, not the ankle; give a moving foot a margin above the ground, otherwise it scrapes the floor.
- Evaluate a run or a jump on a sheet of CONSECUTIVE frames cropped on the character (e.g. ffmpeg `select`/`crop`/`tile`): thumbnails that are too small or too far apart show neither flight nor sliding. Probes summarise; to locate a defect, list extension and contact-point slide frame by frame.
- A successful silhouette validates neither weight transfer nor gesture duration.
- Smoothing every tangent often destroys an intended impact, accent or hold.
- A moving root does not prove locomotion; a still foot does not prove believable support.
- Continuous overlap can erase a decision or add aimless jitter.
- A played stillness (gag, shock, waiting) includes the face: keep the same expression to the end of the hold, or the reaction comes before the viewer has understood. A deliberate blink can stay.
- A very fast gesture can erase its own tip in the blur just as the accent starts, and the cause of the action is lost. Check those frames in the final render, then reduce the shutter on them alone (`shutter_frames` in `film.json`, pilot skill).
- A moving camera can hide a broken arc or create apparent drift.
- "T-pose" arms despite sagittal hand targets: measure the elbow position relative to the shoulder; with a pole-based IK, only the pole sets the elbow plane, and no hand position will fix it.
- With a leaning torso, an arm swing defined in world space turns pumping into an "arm reaching out to grab": define limb arcs in the frame of the evaluated parent segment (see `references/locomotion-cycles.md`, running arms).
- A large 3D hand/face distance does not prove the face stays visible: check overlap in projection in the delivery camera, not just from front and side.
- Do not fix a structural rig defect with opaque curve compensations.
- Do not turn a critic's preference into a change without a mandate.
- Continuous head or body noise is not acting: each look, turn or reaction answers an event the viewer can see (something happens, the character notices, decides, responds), with holds in between.
- Forces need motivation: a pitch, sway or bounce comes from an acceleration, a bump or a decision, with a size that matches it; arbitrary bobbing reads as a toy.

## Verification
- [ ] Every beat has an action, poses and a verified timed reading.
- [ ] Golden poses: checks of `references/pose-fidelity.md` written; joint limits measured on every frame.
- [ ] In flight: constant gravity, apex inside the flight, visible fall and absorption.
- [ ] Blocking and spline compared; timing, spacing, tangents and breakdowns justified.
- [ ] Force, support, estimated COM and impacts consistent with the dynamics and style.
- [ ] Trajectories checked in the delivery camera and in diagnostic space.
- [ ] Overlap chosen and deliberate holds preserved.
- [ ] Limbs: constant segment length, no ripple, continuous elbow, seen on consecutive cropped frames.
- [ ] Pose continuity checked at every cut in continuous action, or an ellipsis declared.
- [ ] Root/torso/limbs boundary and wrist/IK contract respected.
- [ ] Editable source, range, version and media actually reviewed are recorded.
- [ ] PASS = observed and compliant; REVISE = defect observed; BLOCKED = prerequisite missing.
- [ ] NOT_OBSERVED = observation not performed; no missing preview described as watched.
- [ ] An exercise not run is marked "protocol not executed", never presented as tested animation.
