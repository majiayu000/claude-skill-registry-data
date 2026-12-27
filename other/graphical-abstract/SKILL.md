---
name: graphical-abstract
description: "Create a graphical abstract or table-of-contents image that captures the central finding of one paper. Use for a manuscript's visual summary, including journal-specific crops and a data-only alternative."
---

# Graphical abstract

Read the question, decisive comparison, results and limitations. Form one sentence that survives the strongest plausible objection. Keep a single visual argument. If results are absent, make a study-design schematic and explicitly describe it as such.

## Decide what must survive a thumbnail

- **Observation with context.** Show where one measure comes from, the result on its true scale, then the exception or comparison that changes its interpretation.
- **Comparison.** Use two matched views with the same baseline or direct paired differences. Preserve identity and include the comparator in the headline.
- **Proposed mechanism.** Draw the minimum number of steps needed to distinguish it from a rival. Locate the test beside the uncertain step. Define the difference between measured, simulated and proposed.

Choose a structure that follows the claim. A decorative left-to-right arrow can turn an association into a causal statement. Use adjacency or a bracket for descriptions. Do not silently pool strata, remove a counterexample, imply significance or replace missing evidence with an attractive illustration. Include a meaningful numerical anchor, denominator and uncertainty when they affect the conclusion. Move secondary details into the main paper.

Check the target's current dimensions, allowable text, background, artwork policy and any restrictions on AI-assisted images. Make a composition for the actual aspect ratio. At a small preview, test whether the topic, direction and qualification still read. At full size trace the dominant mark to the source. Keep the `ggpubfigs` or `pypubfigs` palette, with a noncolor cue. Retain editable vectors and source code, a static proof, accessible text, sources and any limitations. Recompose a separate data-only view if needed.

## An example with a sign reversal

[Run the example](scripts/abstract.py) with Python, Matplotlib, NumPy and pypubfigs. With the complete collection the Palmer data are available automatically. For a single-skill installation pass `--data /path/to/measurements.csv` from the [Palmer example](https://github.com/JLSteenwyk/iris/blob/main/skills/iris/templates/bills/measurements.csv). Choose a new output folder.

```sh
python scripts/abstract.py --out /path/to/bills
```

The example contrasts a pooled association with three within-species associations. A pooled trend alone would give the wrong impression about every species. Three portraits identify the groups. The [full plotting example](https://github.com/JLSteenwyk/iris/blob/main/skills/iris/references/palmer-study.md) adds a measurement schematic, resolves coincident points, and checks the signs by season. The example is specific to this study. Check the grouping and redraft the biological view before transferring it.

[Worked example · When does a downward trend turn upward?](https://jlsteenwyk.com/iris/graphical-abstract.html#example)
