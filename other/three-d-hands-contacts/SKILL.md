---
name: three-d-hands-contacts
description: "Use when animating hands, grips and surface contacts."
version: 0.5.0
author: Carbo, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [3d, animation, hands, contacts, rigging]
    related_skills: []
---
# Hands, grips and contacts

Build readable gestures and stable interactions from the intent and morphology of the current subject. The method covers hands when they exist, and the equivalent contacts of other forms. It prescribes no proportions, no finger count and no rig architecture.

## When to Use
- Designing a hand pose, a grip, a support or a visible finger transition.
- Fixing an inverted palm, an unreadable thumb, a floating hand, sliding or penetration.
- Specifying the extremity capabilities the rig needs and verifying an animated interaction.
- Do not use to quietly redo the rig, move the body or change another agent's camera.

## Inputs and ownership
Load the current brief and the pilot skill's inter-agent contract: call skill_view with name=procedural-blender-animation and file_path=references/agent-contract.md.
Require: action, design images if relevant, evaluated rig, local conventions, frame rate, target surfaces, cameras, body state and authorized files.
- **Rig owner**: builds controls, constraints, spaces and deformations.
- **Body animation owner**: root, pelvis, torso, shoulders and limbs.
- **This specialist**: shape proposals, finger animation and contact events; wrist or IK targets only if ownership is explicitly assigned for the range concerned.
- The integrator arbitrates conflicts. An out-of-reach target becomes an adaptation request, never permission to silently cheat on the body.

## Procedure
### 1. Describe the gesture before the angles
Write down function and quality: point, grab, support, release, push, brush or another intent. Define the target, finger direction, palm orientation and the role of the thumb. For a subject without hands, define the functional equivalent.
**Output:** gesture sheet and readability criteria, with no imposed legacy pose.

### 2. Check capabilities and conventions
Identify controls, reference frames, handedness, limits and rigid/soft areas. Test closing, opening, thumb opposition and the variations needed. Inspect deformation at the extremes, not just controls at rest.
**Output:** capability / available / test / gap matrix. Pass gaps to the rig owner before animating.

### 3. Build useful shapes
Define rest shape, anticipation shape, contact and release according to the beat. Aim for a readable silhouette and a hierarchy among the fingers; avoid parallel or evenly spread fingers with no intent. Do not impose realistic anatomy on a stylized design.
**Output:** held poses in the planned framing and a diagnostic view, with verifiable directions.

**Fist and tight grip:** solve the angles by optimization instead of setting them one by one. Useful terms: no crossing between fingers, palm and thumb; tips resting on the palm; four fingers coupled and tight; thumb across index and middle finger; joint limits. Then flatten the flesh at the contact, measure the remaining depth (`penetration` in `three-d-modeling/scripts/cage_kit.py`), and look from the front, the side and the thumb side. A computed fist with no crossing can still be ugly.

### 4. Establish the contact contract
Define surface, useful area, object reference frame, anchor, range and phases: approach → establishment → hold → release. Choose tolerances according to scale and delivery before judging the measurements; never widen them to let an observed interpenetration pass. Separate intended contact, proximity and forbidden collision. Compression can be accepted for a deformable material, but a prop passing through a rigid extremity needs a geometric fix or an explicit artistic waiver, not a contact PASS.
**Output:** contact sheet and the responsibility of each control. Example values from the software tests are not production settings.

### 5. Coordinate with the body
Compare the anchor with the rig's reachable positions in the actual poses. Propose a pose, target, path or framing adaptation if needed; the relevant owner applies it. During a hold, carry the anchor in the moving surface's reference frame; do not arbitrarily lock the hand in world space.
When the extremities have fixed lengths (a stylised design, short limbs), solve the prop's placement from what they can reach — move the handle, wheel or support to the reach envelope, with the pilot's agreement — rather than stretching limbs. If the design's extremity cannot grip (a mitten, a stump), a grip variant is a design change, to be validated on a still before animation.
**Output:** confirmed feasibility and frozen interfaces for detailed animation.

### 6. Animate the transitions
Pre-shape the hand before the grip if the intent calls for it. Choose the order and timing of finger arrival, closing and release; do not impose the same delay everywhere. Keep a continuous visible transition. A shape swap remains a stylized option to be proven in motion, not a default solution.
**Output:** animated preview of approach/hold/exit, without motion blur and then with the planned treatment.

### 7. Verify in motion
Measure point/anchor, normal, relative sliding and relevant clearances; also inspect the contact extent. Look at crops, wide views and in-between frames. Replay after any change to the parent, body, rig or target.
**Output:** numeric report limited to what is measured + visual evidence + remaining defects.

### 8. Deliver without overstepping
Fill in `templates/handoff.md`. Hand over the authorized controls/curves, contact events, tests and integration needs. The integrator validates the result after merging.

## Provided checking tools
Read `references/contact-audit.md` before using `scripts/audit_contacts.py`: JSON input of evaluated data, expressed in meters in a single world space, with the anchor carried by the target.
Via `terminal`: `python3 "<skill_dir>/scripts/audit_contacts.py" "<track.json>" --report "<new_report.json>"`.
Tests: `terminal(command='python3 "<skill_dir>/scripts/test_audit_contacts.py"')`.
Resolve paths from the installed skill; no Blender dependency is needed for the computation, but exporting from a real scene must be implemented and verified in the project.
**Limit:** this tool checks supplied points and normals; it computes no geometry, contact area, full collision or performance quality.

`scripts/clearance_check.py` (in Blender) finds objects that pass through each other, frame by frame, on the evaluated meshes: groups, tolerance and intended contacts in a small JSON file, usage in its docstring. Run it over the whole action, approach and exit included. It does not compare the parts of one group, and a clean result proves neither the grip nor its look.

## Pitfalls
- **Walking on the hands or front limbs:** the hand keeps one shape during the whole support; in the air, the wrist leads and the fingers hang. Drive the swing by the wrist, not by the contact point. Finish the hand rotation just before landing, otherwise the elbow stops dead; measure the elbow acceleration at that instant.
- **Supporting hand placed as one block:** give each finger its own fixed point on the ground and lower the hand over them; measure the skin height of EACH finger, since one can touch while the others float. Long fingers flatten so that the short ones reach the ground. Then check the extension of the arm again: a hand that sinks can bring it to its limit.
- **Corrective shape outside its pose:** a correction computed for a closed hand (tips flattened against the palm) cuts the tips as soon as the finger opens. Weight it with the pose, or switch it off.
- **Finger that snaps on landing:** at the end of the swing it must aim at the NEXT support, not the old one, and only once within reach.
- **Generated hand reference:** compare the direction of palm and wrist with a real video before copying it.
- Upside-down hand: before any animation, check the thumb side and palm direction of each hand on a rest-pose render; respecting an axis convention does not guarantee correct anatomy. Compose rotations relative to the anatomical rest orientation provided by the rig (q = q_rest ⊗ q_delta in local space), never relative to an arbitrary identity.
- A hand sheet that mixes right and left hands: check the side of the thumb on every view before measuring or posing.
- Minimum distance near zero: one finger can touch while the palm floats.
- Right position, wrong orientation: palm and thumb must be checked separately from the target.
- Correct final pose: the approach path can still pass through the body.
- Correct world anchor: it becomes wrong if the object rotates and its transport is not computed.
- Wrist smoothed after locking: can destroy the contact; do not apply a free spring to a support.
- All fingers visible: this is not a requirement; natural occlusion is a defect only if it hurts readability or hides an unchecked risk.
- Hands on a moving or rotating prop (steering wheel, lever, handrail on a vehicle): the anchor is expressed in that prop's frame and follows its rotation and its carrier's motion; probe clearance with the evaluated meshes (not only points) at every frame of the shot, since the carrier moves the whole interaction.

## Verification
- [ ] Intent, morphology and reference frames of the current project respected.
- [ ] Feasibility tested in the body's actual states.
- [ ] Orientation, silhouette and shape transitions checked.
- [ ] Approach, hold and exit reviewed in motion.
- [ ] Anchor, tolerances and owners made explicit.
- [ ] Measurements, coverage, visual evidence and limits kept distinct in the report.
- [ ] Integration retested; no unobserved rig capability or performance/readability is declared validated.

## Going further
`references/workbench.md`: practical design, rigid grips, held flexible links (rope, cable, ribbon), diagnostics and neutral exercises.
`references/contact-audit.md`: exact data contract and tool limits.
`templates/handoff.md`: handoff to the pilot and the other specialists.
