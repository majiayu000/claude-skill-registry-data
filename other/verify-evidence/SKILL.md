---
name: verify-evidence
description: "Reconcile scientific claims, plotted values, counts, intervals, image crops and illustrations against source data in a saved figure or infographic. Use for a quantitative audit or an independent check of what was actually rendered."
---

# Verify visual evidence

Treat the final export and source records as separate witnesses. Read originals without modifying them. If changes are needed for a test, use isolated copies. Inspect the file delivered to readers, including final placement and any composition changes. State the exact claim and its domain. Choose one routine case, the most consequential exception, and every comparison that changes the conclusion. For a request covering every value or count, check the entire requested set or itemize the unverified remainder. Verify all records programmatically when practical.

For a joint view recover the axes from ticks. Reconstruct the ID set behind each point and marginal bar independently. Sum each margin against complete pairs, then follow a tied point into the other projection. Confirm that changing the selection never changes the denominator. Check a singleton and an unresolved tie after shuffling the rows. In the full collection see `iris/templates/joint/verify.py`.

## Reconstruct independently

1. Read raw headers and types, keeping identifiers as strings. Establish keys, joins, physical units, technical nesting, missing codes, transformations, analysis population and precision. Check duplicated and absent keys before aggregation.
2. Recompute counts, denominators and estimates without importing the plotting transformation. Check the definition of each error bar, weighting, reference and inequality. Round only for comparison with displayed text. Include unexpected equalities and opposite signs.
3. Recover printed coordinates from the export. For a linear axis with tick labels `a,b` and measured positions `u,v`, decode a center `p` as `a + (p-u)(b-a)/(v-u)`. For log axes interpolate in the transformed space and invert. Use signed positions for vertical or reversed axes. Verify a third tick and work in the displayed units. Derive tolerance from pixel or vector resolution and tick spacing.
4. Compare shapes, channels, crop boundaries, scale bars, category order, connectors and labels against the keys. Check the rendered pixels as well as vector objects. A hidden mark, clipped whisker or white overlay can survive a count of path IDs. Check any indexing between a main figure and supplement.
5. Reconcile the title, legend, alt text, tooltip, download and source data. Verify that the demonstrated mechanism is supported at the stated level. An accurate numerical plot can accompany a causal overclaim.

Return a short audit table with the location, expected and observed values, tolerance, disposition and consequence. Distinguish verified, contradicted and unresolved claims. Report coverage as checked versus eligible. With only an aggregate or image, state the limits. Avoid assuming missing units.

The optional `../iris/templates/leaf-series/verify.py` demonstrates independent area recovery by triangulation and checks PDF positions and SVG contours. It is specific to the supplied leaf schema. For a different figure derive a matching reader or do a documented manual check.

[Worked example · Did every class reach 80% recall?](https://jlsteenwyk.com/iris/verify-evidence.html#example)
