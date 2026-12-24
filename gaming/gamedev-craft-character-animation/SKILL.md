---
name: gamedev-craft-character-animation
description: "Plan character art and rigging, build gaits with planted feet and contact timing, prevent foot sliding, synchronize contact sounds or make an idle or action readable at gameplay scale."
---

# Make the pose carry the action

**New character.** Establish the silhouette, scale and defining gesture at the real camera distance. Use a consistent neutral reference with visible joints for a rigged model, or a registration point and key poses for sprites. Check pivots, deformation and equipment attachment in the hardest expected pose before producing variants. Follow the existing art pipeline.

**Existing character.** Capture a short loop at normal speed and inspect frame by frame. Mark contacts, lift-off, transitions and sound triggers. Compare feet or other planted points against a fixed point on the supporting surface. Separate animation drift from simulation or camera jitter.

## Build it

The starting points below come from released games. Treat each number as a default to tune against your own measurements, not a target.

- **One timeline per action.** Give each action a length and a contact time shared by rules, animation, sound and telegraph. Warp clip time piecewise-linearly so the clip's own contact mark lands on the rules' contact time at any attack speed. Store contact marks per clip.
- **Gait.** Advance the step phase by distance covered divided by stride, the distance per full cycle, not by time. Measure stride from each clip's planted feet, blend it between walk and run, and cap cadence for short bursts. Plant feet with two-bone IK and soften it near full reach. Trigger a footstep on each foot contact, with a distance fallback. Ease speed into the blend so a sudden stop does not snap the hips.
- **Stable secondary motion.** Solve springs in closed form so they hold at any frame rate. End visual-only gestures as soon as the rules do anything.
- **Fail soft.** Map each action to a fallback list of clip names so a missing clip degrades instead of showing a bind pose. Cap bone influences at four per vertex. Treat the source scene or script as the truth and never hand-edit an exported file. Queue GPU steps such as model generation, rigging and preview renders, and run them one at a time.
- **Compression is a feature.** Compare packed clips against the source at every frame, for example within 2.5° and about 0.5% of the character's height. Resampling plus a limit on rotation between keys fixed curves that overshot by up to 180°.

When asked to implement, make the smallest change that works and add these deterministic cases as automated tests if the project has a test runner: foot slide over a recorded loop, the worst one-frame bone turn and packed clips against the source. Then run the checks in the last section and return the change with its evidence.

## Match the motion

1. Identify whether the controller or animation owns displacement. Avoid applying both root motion and controller translation to the same step. For a cyclic in-place gait, a starting cadence in cycles per second is surface-relative speed divided by authored distance per full cycle.
2. On conveyors, moving platforms and rotating decks, subtract the support motion at the contact point. At low speed blend to a planted pose. At high speed switch gait before the motion looks unnaturally fast.
3. Align transition phases by the supporting limb. Trigger footsteps on accepted contacts, deduplicating blended clips and suppressing steps in the air or while sliding. For sprites use contact frames and a shared origin.
4. For a secondary state, try the smallest readable change first. A lowered head and closed eyes can communicate sleep. Add detail only if viewers still misread it. Cancel cleanly when input resumes.

## Verify

Inspect idle, acceleration, turns, stop, reversal, slope and interruption where applicable. Compare normal playback with a slow contact overlay. Return the motion owner, the worst observed drift or timing offset, and the states still needing art review.
