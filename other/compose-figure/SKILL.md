---
name: compose-figure
description: "Assemble or reflow one multipanel research figure at its actual print or screen size. Use for panel order, annotation placement, scale alignment, visual hierarchy and allocation of space within a page."
---

# Compose a scientific figure

For CNS-style layouts, put parallel measurements on the same physical row and reuse the corresponding record key. When a narrow placement breaks the row, repeat the row labels in each band. Compare one exception across both proofs. The main Iris skill includes a worked design in `references/cns.md` and a reflow renderer in `scripts/cns.py`.

Define the reading order in verbs. A reader might locate a site, compare its distributions, then check the exception. Assign each action to a panel or a local drawing. Lead with the decisive comparison unless a definition is needed to read it.

## Let the margins explain the axes

For two distinct measurements, reserve the top strip for the x distribution and the right strip for y. Share the exact data rectangle, transforms and bin boundaries with each axis. Give the upper count axis the same x coordinate as the plot’s left spine and the right count axis the same y coordinate as the bottom spine. Leave a small gap along each line between scales. Check both alignments in the export. Add an abbreviated part or bracket beside the label only when it clarifies the physical dimension. Count the same complete pairs in both margins. State the denominator and exclusions. For a narrow page, stack entire plot-and-margin units. Verify one bar against all its source IDs after reflow.

## Reserve physical space before scaling

Start in millimetres for print and pixels for a fixed screen. Deduct side margins, gutters, leaders, keys and the widest tick labels before dividing the space left for marks. Allow unequal widths when one comparison has many more observations. Measure live text with the actual font. An illustration that explains a single tick should seldom occupy more space than the entire result.

- Several unrelated cases can share title and baseline positions. Give each its own scale, support and key. At 183 mm, 1.5 mm margins and two 6 mm gaps allow three 56 mm columns. At 89 mm try stacking complete cases. Reduce repetition and split the figure before decreasing type.
- For a shared quantity align the data rectangles after labels are placed. Keep the reference value in the same relative position. When a close-up changes scale, draw guides from its exact boundaries to the enlarged view and state the new limits.
- Align labels to the object they explain. Order end labels by the terminal values, leave the data in place and shift the text with short uncrossed leaders. Label panels in reading order with the target venue's case.
- Keep primary images at their native aspect. Make room for legitimate scale bars and calibration notes. Never resize related specimens independently without saying so.

Export at the intended dimensions without automatic tight cropping. Inspect the placed PDF in color and gray. Trace every leader, check the outermost tick and longest name, and read both adjacent panels with the other hidden. If the mark depends entirely on the other panel's legend, bring the key closer. Supply the editable composition and its native dimensions.

The full collection includes `../iris/templates/plates/series.py` with a weighted box splitter, repeated case headers, interval enlargement guides and ordered end labels. Use the companion `references/illustrated-series.md` for the worked leaf comparison.

[Worked example · Can you still see the missing visit at 89 mm?](https://jlsteenwyk.com/iris/compose-figure.html#example)
