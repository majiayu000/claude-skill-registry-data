---
name: threejs-game-loop
description: Structure a Three.js game loop when simulation speed varies with refresh rate, frames stall, or the follow camera jitters between fixed ticks.
---

# Fixed ticks and smooth frames

Keep gameplay rules in a simulation module independent of Three.js and the DOM. Give one frame callback ownership of the clock, input sampling and presentation.

## Step the simulation

Convert frame time to seconds once. Reset the clock on resume. Coastline's camera test ([`src/camera/crash-shot.test.ts`](https://github.com/marginsystems/coastline/blob/661e7f633ba840782b616527d1388d2b79db6a91/src/camera/crash-shot.test.ts#L25-L31)) runs at 30, 60, 120 and 144 Hz. It saves the pose before each fixed tick and samples once per display frame.

```ts
accumulator += dt;
while (accumulator >= DT) {
  frame.capture(p);
  stepPlayerRagdoll(p, world, DT);
  accumulator -= DT;
}
const shown = frame.sample(p, accumulator / DT);
```

In live play, bound catch-up after a stall. Rainline simulates at 120 Hz and clears the accumulator at 12 steps. This trades elapsed time for responsiveness in local play. Preserve the authoritative tick sequence in networked games.

## Draw once

Give the mesh and camera the same interpolated target, even on frames with zero ticks. Rainline's `step` in [`src/main.ts`](https://github.com/marginsystems/rainline/blob/cd2152cc37e4f3c9c0d039bfb8f33a7425201534/src/main.ts#L645-L649) wraps the angle difference to turn the short way.

```ts
const alpha = mode === 'racing' ? accumulator / STEP : 1;
const x = lerp(previous.x, car.x, alpha), z = lerp(previous.z, car.z, alpha);
const yaw = previous.yaw + wrapAngle(car.yaw - previous.yaw) * alpha;

active.carVisual.place(x, z, yaw);
```

## Common mistakes

- Storing a reference to the moving body. Copy the pose values before each tick.
- Writing the interpolated pose back into physics. Keep it in the view.
- Blending across a respawn. Reset both poses and snap the camera.

## Check

From an empty accumulator, advance a fake clock 2.5 ticks, then 0.25 ticks. Expect two updates total and draws at fractions 0.5 and 0.75. Halfway from +179° to −179°, face 180°.
