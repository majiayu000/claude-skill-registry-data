---
name: gamedev-craft-movement
description: "Build or fix character controllers, jumps, slopes, moving platforms and follow cameras. Use for false footholds, jitter or disagreement between physics and rendering."
---

# Keep motion and contact consistent

Separate the authoritative position used for rules, the collision shape, the displayed pose and the camera. Identify who updates each and on which clock.

**New controller.** Establish the intended footprint, support surface, maximum walkable grade, behavior on losing support and any intentional forgiveness at edges. Prototype a seam, a ledge, a ramp and a moving support before tuning a whole level. For grid movement, compare highlighted cells with the actual reachable set.

**Existing controller.** Replay the same input sequence with collision outlines and transform samples. Capture the last supported step and first unsupported step. If only pixels jump, isolate camera tracking, animation and presentation before touching simulation.

## Build it

The starting points below come from released games. Treat each number as a default to tune against your own measurements, not a target.

- **Step order.** Run rules on a fixed step fed by an accumulator. Clamp a long frame to about 0.05 to 0.1 seconds and drop the backlog after a hidden tab or a stall. Inside one step, update timers, then buffered actions, the support probe, speed along the ground tangent, jump, gravity, collision and move, and finally landing events. Keep one-step events until the frame has drawn, so a landing in a second step of the same frame still plays its sound.
- **Jump from feel targets.** Choose a height and a time to the apex, then derive gravity as 2 × height ÷ apex² and launch speed as gravity × apex. For a responsive platformer, start near 0.36 seconds to the apex, under 0.1 seconds to full ground speed, about 0.1 seconds of coyote time and about 0.13 seconds of jump buffer. An early release can keep about 45% of upward speed, with lighter gravity near the apex and heavier gravity when falling. Measure height and apex time again after adding those multipliers, since the formula holds only for constant gravity.
- **Ground.** Sub-step so no step moves more than about 40% of the body radius. Push a body out of a face steeper than the limit sideways only, so step-up and snapping cannot climb it. Snap down a short distance only while grounded and not rising. One-way platforms collide only from above, while falling, when the previous position was above them.
- **Moving supports.** Step supports before riders and add a support's displacement to the rider standing on it. Draw both at the same interpolation fraction. Skip interpolation for a jump larger than any normal motion, such as a respawn or teleport.
- **Camera.** Follow each axis exponentially, scaling the gap by 1 − e^(−rate × dt) so it behaves the same at any frame rate. Snap it on respawn. In a side view, lead a little in the direction of travel. With a mouse-aimed camera, keep it on the character by default, since a camera drifting toward the cursor can feel unsteady.

When asked to implement, make the smallest change that works and add these deterministic cases as automated tests if the project has a test runner: a slope just past the limit, a tap shorter than one frame, and a moving support at a refresh rate that differs from the step rate. Then run the checks in the last section and return the change with its evidence.

## Choose a fix

- **Edges.** Compare the visible load-bearing surface with the actual shape at normal zoom. Match the art or collider, or signal a non-solid fringe. Test from both directions with different player sizes.
- **Slopes.** Classify the contact using the surface normal and local up vector. A walkable threshold can use their normalized dot product against the cosine of the maximum slope angle. Keep step-up and ground snapping from turning a rejected slope into a staircase. Check crests and concave joins.
- **Moving supports.** Apply platform motion once, including rotation about the pivot. Use the engine's existing interpolation if present. With a fixed-step accumulator, interpolate previous and current simulation samples by the remaining fraction of a step for display only. Sample the rider and camera at the same presentation time. Reset history at teleports and respawns. Check camera rounding separately. For pixel art, compare snapping the final camera-relative position against rounding the camera and actor independently.

## Verify

Test rest, reversal, stepping off, jumping, dropped frames and mismatched refresh rates. Compare authoritative positions at matching simulation ticks, then inspect camera-relative drift. Report any added presentation latency and the exact boundary where support changes.
