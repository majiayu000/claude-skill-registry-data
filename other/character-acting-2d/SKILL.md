---
name: character-acting-2d
description: >-
  Animate non-robotic, humanlike 2D characters using 2-bone IK grounded limbs,
  3/4 yaw turns, squash-and-stretch anticipation, blink-masked expression swaps,
  secondary follow-through sway, and hand-attached props. Use whenever an
  explainer beat includes an actor, mascot, presenter, or physical gag.
---

# Character Acting 2D

Use `../kinetic-story-director/engine/core/rig2d.js` to block expressive, grounded performances instead of stiff stickman bobbing. Read [references/acting-dictionary.md](references/acting-dictionary.md) for pose recipes and physics timing.

## Acting Rules (Non-Negotiable)

1. **Feet Grounded via 2-Bone IK:** Always anchor `pose.y` at the floor plane (`stage.horizonY + offset`). When `squash` increases during an anticipation crouch (`0.14..0.20`), `rig2d.js` bends the knees automatically while keeping shoes planted.
2. **Three-Part Physical Phrasing:** Never snap directly from Pose A to Pose B linearly. Wind up first (`anticipateAndGo()`), peak with `squash < 0` or forward lean, then settle with subtle `sway` lag on hair/scarf tails.
3. **Asymmetric Silhouette & `yaw`:** Keep `yaw` in `0.2..0.7` (or `-0.2..-0.7`) so characters show depth rather than flat front-facing symmetry. Keep near and far arms at distinct angles.
4. **Blink-Masked Expression Swaps (`faceAt`):** Never pop mouths/eyes abruptly without a blink. `faceAt(localT, [[0, 'curious'], [cueTime, 'shocked']])` automatically masks transitions with a natural eyelid blink.
5. **Attach Props to Solved Joints:** Read `rig = drawCharacter(...)` and place handheld objects at `rig.armR.end` or `rig.armL.end` (or drive the arm via `pose.handRTarget`) so props never float beside hands.
6. **Pluggable Skins (Avoid One-Look Syndrome):** Switch or customize `CHARACTER_LOOKS` (`editorial`, `ink-toon`, `sketch-rough`, and non-robotic `stick-expressive` via `CHARACTER_LOOKS.pip` with curved spine, ink-outlined light limbs, and flowing scarf) and attach animated props from `engine/core/props.js` (`drawLightbulbProp`, `drawLaptopProp`, `drawCoffeeMugProp`, `drawStopwatchProp`, `drawHourglassProp`, `drawSpeechBubble`).
