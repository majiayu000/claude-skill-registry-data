---
name: improve-figure
description: "Edit, simplify, repair or redesign an existing scientific illustration or quantitative figure. Use when the user wants a revised artifact with the original observations, analysis and scientific meaning preserved."
---

# Improve a scientific figure

Save the original proof. Write a short change list and identify what must stay invariant. Keep original input, analysis code, population, units, sign convention, weighting, treatment order, uncertainty method and exclusions fixed unless the user specifically asks for a scientific change. Resolve a suspected wrong result before restyling it.

Use source code and original measurements if available. For an editable vector, keep labels as text and preserve coordinate transforms. With only a raster, improve legibility where feasible, supply an annotated plan or a clearly marked reconstruction, and state what cannot be recovered exactly. Never present digitized estimates as original values.

## Repair in order

- Fix false readings first. Separate proposals from outcomes, restore a missing condition, expose a truncated domain, align units or identify an ambiguous denominator.
- Recover the decisive comparison. Move a legend into a quiet area near the marks, bring the control next to its treatment, replace a long connector with shared row alignment, or show the relevant individual cases. Explain any change in aggregation.
- Resolve crowding at placement. Recompose columns, shorten repetitive labels, split details into a keyed inset, then consider typographic adjustments. Preserve calibrated image scales and necessary context. Preserve the existing mapping and check it with a second encoding. Use `colorblind-friendly` for a color vision accessibility pass.
- Update the caption, accessible description and panel references. Re-render the smallest intended placement in grayscale and color. Check that exposed exceptions are still visible and that no labels cover points.

Compare the old and new exports, using both a visual difference and a record-level reconciliation. A changed page size can move every pixel without changing a value. A one-character minus sign can reverse a result. For each difference decide whether it was requested, a necessary consequence, or unintended. Fix unintended differences.

If installed, use `python ../iris/scripts/compare_proofs.py old.pdf revised.pdf --out changes.html` from this skill's directory, passing absolute input and output paths. Follow up on missing or unaligned text manually. Deliver the revised proof, editable source, the change list and any unresolved limits.

[Worked example · Is that dot really zero?](https://jlsteenwyk.com/iris/improve-figure.html#example)
