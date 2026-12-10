---
name: motion-performance
description: Diagnoses janky or frame-dropping UI motion in UEFN and returns the named cause, a bounded fix and the measurement that proves it. Use when a widget animation, Verse-driven transition or camera move stutters on target hardware, or before choosing an expensive effect for a HUD.
---

# Motion performance

## Result

A diagnosis, not a bag of optimisations. Each finding states what animates, where it runs, which resource it costs, what to change and how to verify the change on the slowest supported device. A fix without a named cause is not a result.

## When to use

- A transition looks smooth in the editor but stutters in a playtest or on a console.
- A widget animation, HUD counter, progress bar or reward reveal drops frames.
- Frame time spikes when a panel opens, a list grows or a camera move starts.
- Someone proposes a layer, blur or per-tick Verse update for a simple visual change.

**When not to use:** deciding whether the motion should exist (use `ui-motion-decisions`), reviewing craft and timing (use `motion-review`), profiling the whole map (use `uefn-profiling`), reducing a long list of UI issues (use `motion-audit-plan`), or debugging a Verse compile error (use `uefn-logs`).

## Workflow

1. Reproduce on the target class of device and record the symptom: which screen, which input, which state change and whether the hitch repeats. A fast development machine cannot approve performance.
2. List every moving element in that moment with its driver and properties: Widget Animation, Verse interpolation, material parameter, camera modifier or world effect. Expand any vague "animate all" rule into the real properties.
3. Split the cost into game-thread work, render-thread or UI work, and GPU work. Use the editor's profiling tools through `uefn-profiling` when available; otherwise state which part was measured and which part is inferred.
4. Classify the properties. Render transform, alpha and colour are the cheap path. Widget size, padding, desired size, layout rebuilds and reflowing lists are the first suspects. Flag any property that changes layout every frame.
5. Check where the driver runs. A Verse loop or timer doing work every frame competes with gameplay; a fixed Widget Animation or material parameter is usually cheaper for predetermined motion. Never add tight polling where an event or animator exists.
6. Check what scales with content. A list, grid or canvas that grows with items, an inherited parameter that touches every child, or a full-screen blur will get worse as the island fills up. Find the threshold where the jank starts.
7. Check overdraw and effects. Large translucent panels, stacked blurs, Niagara systems used as UI decoration and repeated full-screen fades cost fill rate. Replace a screen-wide effect with a smaller layer or a static asset when the visual result is the same.
8. Apply the smallest fix that removes the named cause: swap layout properties for render transform, cache widget references instead of searching each frame, reduce the animated area, move fixed motion off Verse tick, or cap list rendering. Do not add a speculative layer hint before this step.
9. Re-measure the same moment with the same script and device. Compare frame time, not impressions. Record before and after values and note any visual regression caused by the cheaper version.
10. If the cause cannot be settled from available measurements, say so and hand the exact screen and capture to `uefn-profiling` rather than guessing. Mark the finding as needing verification.

## Errors (symptom, cause, remedy)

- **"It is smooth here":** tested on a faster machine. Repeat on the slowest supported target before closing the finding.
- **Fix is a list of tips:** no cause was named. Re-run the classification and connect each change to one cost.
- **Widget list stutters as it grows:** per-item work or layout churn. Cap the visible items or reuse cells instead of rebuilding the tree.
- **Progress bar hitches every frame:** Verse work per tick or a layout property. Drive a material or render-transform value from an event-backed animation.
- **Layer hint made it worse:** optimisation was applied before diagnosis. Remove it and solve the actual property or thread cost.
- **Blur looks cheap in a still:** fill-rate cost was judged from a screenshot. Measure during motion on the target device.

## See also

`uefn-profiling`, `ui-motion-decisions`, `motion-review`, `motion-audit-plan`, `game-ui-designer`, `verse-ui-kit`, `vfx`
