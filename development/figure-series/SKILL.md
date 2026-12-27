---
name: figure-series
description: "Coordinate a scientific manuscript, series of figures or paired main and supplementary results. Use for recurring identifiers, consistent palettes, shared scales and cross-figure verification."
---

# Main figures and supplements

Write one sentence per figure. State the minimum evidence a reader needs to evaluate each sentence without opening the supplement. Keep decisive controls, qualifications and contradictory findings in the main reading path. Reserve supporting detail, sensitivity analyses and full per-observation tables for the linked view.

## Make a small agreement across figures

- Assign stable keys to entities, measures and recurring callouts. Keep the sample key independent of row number after sorting. Use a public display key where identity is sensitive. A relative change, absolute value and ratio each need distinct measurement keys.
- Set the label, unit, positive direction, symbol, named `ggpubfigs` or `pypubfigs` color and preferred order once. Lock domain and transform when values need direct comparison. If a local range matters, retain a common-scale reference or an explicitly bounded inset and disclose the enlargement.
- Draw the same anatomical feature with the same function across views. Pass the landmarks and the view transform. A miniature can omit details if recognition survives. Repeat enough context that the supplement still works alone. Show calibration changes.
- For recurring drawings keep a whole view, an isolated feature and an axis-sized key. Test that the same two landmarks and their orientation survive in gray. When moving from a regional map to a new projection, link by specimen ID. Only connect physical bounds for a real enlargement. Keep the subject, its key and its distribution together on reflow.
- Keep the selection rule and exclusions with any worked observation. Report how many records remain. For an indexed matrix preserve the row key and column key, including the meaning of empty cells.

Build figures from the same source tables. Read both directions. Trace a typical item from a main panel to the supporting evidence and recover an exception from the supplement. Compare groups, units, scales and numerators after filtering. Inspect the compiled manuscript for relabeling, changed page widths and unexplained reuse. Rebuild after a controlled change on copies to catch stale captions and sample IDs.

In the full collection set `S` to the `iris` directory. For a three-example simulated project use

```sh
python "$S/scripts/paper.py" init study
python "$S/scripts/paper.py" build study/paper.json --out proofs
python "$S/scripts/paper.py" audit proofs --project study/paper.json
```

See its `references/manuscripts.md` for shared style fields and `templates/leaf-series/plate.py` for 70 observed specimens followed across two pages. The audit detects file drift. Check scientific agreement separately.

[Worked example · Can you find the same leaf on both pages?](https://jlsteenwyk.com/iris/figure-series.html#example)
