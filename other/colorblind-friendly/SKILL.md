---
name: colorblind-friendly
description: "Make a scientific figure, illustration, map or infographic colorblind-friendly. Use when asked to improve color accessibility, fix color-only distinctions, check grayscale or simulate protan, deutan and tritan views. Preserve existing colors and data by default. Make the requested revision and verify the saved result."
---

# Make a figure colorblind-friendly

Keep the user's existing palette, including Iris defaults. A palette designed for color vision differences can still fail when two thin lines cross or a mark blends into its background. Start with the reading task. If the user asks for a revision, deliver the revised figure and source. For an audit alone, report the specific failures and proposed fixes without editing the original.

## Find the vulnerable distinctions

1. Identify the key comparison, the final placement width and the actual background. Recover the mapping from source code, data and legend, including hidden levels, missing values, units, controls and annotations. Never infer a group assignment from hue alone.
2. Inspect the saved export in its original colors, grayscale and the three simulated views below. Trace one ordinary mark, an exception and the control across panels and into the key. Check the smallest mark, intersections, overlapping uncertainty bands, thin outlines and text on fills. Inspect transparency after compositing.
3. Record each failure as a reader task and location. For example, “At day 7 the reader cannot see both plants at 14 mm.” Separate low contrast against the background from two adjacent groups becoming indistinguishable.

## Revise the source

Work from a copy. Use the original plotting language or editable artwork. Keep the data, coordinates, units, scale limits, aggregation, uncertainty, exclusions and biological meaning fixed. Preserve stable IDs and apply changes to the key, insets, supplementary panels and accessible description. Do not add a second encoding that already carries a different variable.

| Failure | Repair |
|---|---|
| Trajectories merge at a crossing | Use distinct dash patterns and marker shapes. Label endpoints with short names. Break paths at missing visits. |
| Points overlap or categories merge | Pair each group with a shape or fill state. Show exact ties with nested or split symbols and a key. Verify multiplicity against IDs. |
| Bars, regions or biological parts merge | Add clear boundaries, direct labels or sparse patterns repeated in the legend. Keep small textures legible at print size. |
| Heatmap, continuous scale or sign is ambiguous | Retain normalization and units. Add labeled contours, a zero line or selected values. Distinguish missing data from zero. Check direction and ordering across the full scale. |
| Fluorescence channels or image overlays disappear | Preserve the source intensities, display ranges and registration. Provide labeled single-channel panels and an aligned composite where supported. Never reconstruct measured pixels from a flattened image. |
| Color is the only reference in text | Name the group and its symbol or location in labels, caption, alt text and interactive controls. Include an alternative to hover. |

Use the least change that restores the comparison. Change a color only when explicitly requested or necessary to resolve a demonstrated conflict and allowed by the project's conventions. For a locked mapping, preserve it and report any remaining limitation. Consult [palette checks](references/palettes.md) only when evaluating a color change. For R and Python examples of assigning stable secondary cues, see [repair patterns](references/repairs.md).

If only a flattened image is available, review it and make only supported annotations or layout changes. Ask for the underlying data or editable source if a faithful revision requires missing group identities or obscured observations.

## Verify the actual figure

Run the [proof tool](scripts/figure_proof.py) from this skill directory with the [Python dependencies](requirements.txt). Supply the intended width. For an initial review omit `--after`. Include `--task "Which two groups meet at day seven?"` or a reading task specific to the figure. For a multipage document select the same one-based page in both versions with `--page`. Use a new output folder.

```sh
python scripts/figure_proof.py original.pdf --after revised.pdf --width-mm 89 --out review
```

Open `review/index.html` offline. Switch both figures together between original, grayscale, protan, deutan and tritan views. Repeat the same reading tasks at print size. Inspect the actual export for legend mismatches, clipped labels and mark occlusion. Compare source IDs, counts, positions, scale transforms and numerical summaries before and after. Keep the original file intact.

The tool renders PDF, self-contained SVG, PNG, JPEG and TIFF on white. Export the intended background explicitly. For complex SVGs compare the original preview with the authoring tool or use a PDF. The simulations use linearized sRGB, relative luminance for gray and [Machado et al.](https://doi.org/10.1109/TVCG.2009.113) matrices at severity 100. They are inspection aids. They cannot certify accessibility, print quality or any individual reader's experience.

Return the revised editable source and requested exports, the comparison proofs and a short account of the distinctions restored. Identify residual problems and state which checks actually ran. Simulation images are review copies only.

[Worked example · Which two plants meet at day seven?](https://jlsteenwyk.com/iris/colorblind-friendly.html#example)
