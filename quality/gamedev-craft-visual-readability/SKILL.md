---
name: gamedev-craft-visual-readability
description: "Build or review game lighting, bloom, color meanings, environment effects, visual hierarchy and HUD scale, or compare alternative HUD or art treatments at actual play scale."
---

# Protect what the player needs to see

**New scene.** Name the first two things players must recognize and one thing they may discover slowly. Establish the camera, viewing distance and target display. Start with simple values and silhouettes. Add material and lighting complexity only while those priorities survive.

**Existing scene.** Capture a failure at normal scale with the interface present. Hold pose, camera, time, seed and exposure stable for diagnosis. Inspect the background, geometry, effects and final composite separately. Compare the actual display path again with normal exposure enabled.

## Build it

The starting points below come from released games. Treat each number as a default to tune against your own measurements, not a target.

- **One meaning per color.** Reserve a danger color and an objective color and use them for nothing else. Tell reward tiers apart within one hue family by size, light height and sound. Draw danger marks above effects and below characters.
- **Exposure and bloom.** In an HDR pipeline, start from neutral tone mapping at exposure 1.0 and a high bloom threshold, about 0.88. Make glow on purpose with emissive values above one, since a low threshold washed out pale art.
- **Edges and hazards.** Rim-light upward edges, brighten what must be tracked, such as enemy eyes, and give hazards their own surface treatment.
- **Interface scale.** Offer one HUD scale, about 70% to 130%, and stop text shrinking below its size in a small window.

When asked to implement, make the smallest change that works and add these deterministic cases as automated tests if the project has a test runner: reserved colors appear only in their role, and a captured busy frame still shows each danger mark above effects. Then run the checks in the last section and return the change with its evidence.

## Choose a treatment

- If a dark scene loses boundaries, separate foreground and background locally through value, edge light, shape or negative space. Preserve intended ambiguity elsewhere. Check what happens when the player moves behind the brightest region.
- When bloom spreads over a target, compare the emissive source, extraction threshold, blur radius and tone mapping. Adjust the responsible stage. In a palette-based renderer, manage halo area and color steps directly.
- For legibility choices, place two or three alternatives on the same captured event. Vary one property at a time. Test crowded numbers, overlap, localization and motion at the smallest supported size.
- For a costly effect, identify the perceptual feature worth keeping. Study relevant techniques and their assumptions. Compare the cheapest approximation against the intended look, including motion artifacts and fallback quality. A static painted sky and a traversable cloud have different requirements.

## Decide with evidence

Ask which object is actionable, where a safe edge ends or what value changed. Compare reading errors or recognition time alongside frame cost. Check grayscale, bright and dark backdrops and quality extremes. Return matched examples, the trade-off and any judgment still awaiting a viewer.
