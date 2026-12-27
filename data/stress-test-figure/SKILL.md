---
name: stress-test-figure
description: "Exercise reusable scientific plotting code, captions and interactive figures with adversarial but scientifically plausible data variations. Use to find edge cases and regressions in a generator, never to manufacture a result."
---

# Stress-test a figure

Run the original analysis once and capture its outputs. Use a separate test directory for every synthetic input. Keep the raw inputs unchanged. Test only the selected figure pipeline. Record a seed, the changed source field and the expected behavior before rendering each case.

| Risk | Test input | Expected evidence |
|---|---|---|
| Wrong marginal counts | Remove one coordinate, repeat a complete pair across groups, then reorder | Both margins reconcile to the complete denominator. The missing ID has a reason. All tied members remain recoverable. |
| Color or key disappears | Render points, lines, fills and text at final size against the actual background, then in gray and three color-vision simulations | Keep identity in shape or labels. Check context as well as the highlight. Compare a darker alternative with fixed coordinates. A locked palette should be flagged rather than silently replaced. |
| Drawing changes at small sizes | Rotate the axis and reflow to one column | A recognizable part stays with its distribution. The two bracket endpoints still project onto the same landmarks. |
| Hidden row-order dependency | Permute rows while preserving keys and meaningful sequence fields | Same estimates, identities and correct chronological order |
| Silent multiplication by a join | Duplicate one supposedly unique ID, then remove one parent key | Explicit rejection or documented aggregation, with the offending key |
| Overplotting | Make two groups coincide and add one close neighbor | Correct multiplicities, no displaced quantitative coordinates, visible neighbor |
| Lost observations | Set an interior visit missing, then remove an entire condition's measurements | Gap and corrected count, including an explicit no-data state |
| False certainty | Place an interval endpoint just across the decision boundary and another exactly on it | Correct comparison before rounding, label or inset if the stroke obscures it |
| Frozen interpretation | Reverse the leading comparison on an isolated input | Headline, ranking, selected example, alt text and exported annotations follow or request review |
| Layout failure | Use the longest plausible taxon, negative extreme and actual narrowest placement | Legible names and ticks, no clipping, explicit redesign if infeasible |

Pick cases relevant to the data. Do not synthesize invalid biological values just to fill the matrix. With images preserve physical context and change a calibration field or mismatched specimen checksum on the copy. With an interactive figure test keyboard focus, a shared point, clearing a selection and the static export.

Check the saved PDF or SVG and its rasterized appearance. A clean exit code or unchanged screenshot alone cannot verify the result. Classify silent misrepresentation above a controlled diagnostic. Give a minimal reproduction for each failure. If repair was requested, retest both the failure and unmodified input, then regenerate the deliverable from the originals. Keep synthetic outputs out of the paper.

In the complete collection see `../iris/references/proof-review.md` for changed-result checks and threshold geometry.

[Worked example · What happens if all 60 values tie?](https://jlsteenwyk.com/iris/stress-test-figure.html#example)
