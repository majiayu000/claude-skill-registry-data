---
name: open-mograph-dataviz
description: >-
  Use when animating charts, CSV or JSON comparisons, geographic routes, editorial maps or tabular counters with open-mograph and Remotion.
license: MIT
compatibility: Remotion 4+, Node.js 22+, open-mograph
---

# `open-mograph-dataviz` — Editorial Data-Viz & Vox Maps

Start with the [designer workflow](../open-mograph/references/designer-workflow.md) and [capability matrix](../open-mograph/references/capability-matrix.md); route existing AEP edits and inspection to the core skill rather than rebuilding the project. Before scaffolding new creative work, [refine the brief and choose a direction](../open-mograph/references/creative-direction.md). Keep exact copy, brand and exclusions. Resolve blockers, then give the working prompt and assumptions. Compare different concepts where open. Justify type, color, movement and sound from the subject.

Use the [motion direction guide](../open-mograph/references/motion-direction.md) to choose a comparison. Preserve units, denominators and scale. Start with a fixed view when position carries meaning.

## Core Data Storytelling Rules
Follow [Blueprint 05 — Data-Viz & Vox Maps](../open-mograph/references/styles/05-data-viz-vox-maps.md):
1. **Exact Source Numbers:** Trace every bar value, percentage, unit, and date directly to the user's supplied CSV/JSON data. Never fabricate or extrapolate unverified statistics.
2. **Visual hierarchy.** Keep the figure, unit and comparison together. Select type for distinguishable numbers, color for the data relationship and a second cue such as a label or shape. Test the comparison in grayscale.
3. **Precision.** Use tabular digits for counters and a monotone track for data. Stage grouping before emphasis. Keep marks countable. Avoid spring overshoot on reported quantities.

## Production Workflow
1. **Scaffold & Author Storyboard:**
   ```bash
   npx open-mograph init ./dataviz-video --template dataviz
   # Replace demo content and record direction before validating the new board.
   npx open-mograph validate-storyboard ./dataviz-video/storyboard.json --require-direction
   ```
2. **Animate & Verify Visibility:**
   - Pick a headline, unit grid, chart or route that directly answers the question.
   - Consider `<KineticChart>`, `<AnimatedCounter>` or `<MorphPath>` when appropriate. Track only a journey that needs it.
   - Check bounds with `verifySceneTimeline` so rotated axis labels never clip left/right margins.
3. **Render, Mix SFX & Benchmark:**
   ```bash
   npx open-mograph preflight src/index.ts MainComp storyboard.json
   # Include audio and SFX paths only for requested tracks.
   npx open-mograph render src/index.ts MainComp out/dataviz.mp4 --gl=auto --chunks=auto --sfx src/sfx-cues.json
   npx open-mograph benchmark out/dataviz.mp4 --strict
   ```
