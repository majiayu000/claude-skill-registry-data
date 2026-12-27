---
name: show-individuals
description: "Reveal the individual observations behind scientific summaries. Use for overlapping points, paired or repeated data, technical replicates, zero inflation, or a request to preserve variation and missing outcomes."
---

# Show individual observations

Identify the independent unit before choosing marks. Record the keys for each level, such as animal, section and cell. Compare the number of units, rows, complete measurements and observations actually used. A large technical sample does not supply additional subjects.

## Trace both coordinates

For a joint plot preserve every ID at each occupied position and at each marginal bin. Count complete rows in both margins. Distinguish zero, missing and excluded records. Carry a selected **set** of IDs through a second pair of measurements. Recompute where they coincide, including unrelated rows sharing a second position. Never transfer pixel coordinates between variables.

Offer a readable row index alongside any interactive view. A point should reveal its members, a bar should reveal all rows at that value and a row should recover its marks. Provide an alternative to hover. In the full collection run `python templates/joint/plate.py --out trial` inside `iris`. In `trial/index.html` select 102. Changing from lengths to widths separates 115 while 143 remains tied to 102.

## Resolve the specific source of crowding

- **One quantitative coordinate.** Keep the coordinate exact. Sort by physical position with a deterministic tie breaker. Assign each point to the first free perpendicular lane whose previous mark clears its full diameter plus a gap. Center lanes in the group. Widen, split or label a counted stack when the lanes overflow.
- **Two quantitative coordinates.** Check coincident values at recorded precision and physical collisions at placed size separately. For two or three exact matches split the symbol at the measured center or use a count with a local key. Preserve the identities of mixed groups. For close but distinct values use an indexed enlargement. A blank halo can hide a neighbor.
- **Pairs and visits.** Match on a compound key when specimen numbers repeat by site or pot. Draw connectors only over observed consecutive visits. Give planned, observed and paired counts as appropriate. Put a difference plot beside the original units when a small change matters.
- **Nested samples.** Show within-unit marks and unit summaries separately. State what receives equal weight and which level contributes uncertainty. Compute both answers if alternative weighting could change the conclusion.
- **Very dense fields.** Use an explicit count grid or density with axes, bin boundaries and a count scale. Preserve relevant outliers and supply a keyed lookup or companion view. Avoid treating transparency as a quantitative scale.

Reconcile the displayed multiplicities with source counts, including missing, filtered and censored data. Inspect visible interiors on a raster of the final export. Check that the marks survive a grayscale proof and that no tooltip is necessary to understand a printed result. Provide the key-to-mark table when possible.

A useful test is a pair of different species sharing coordinates. One opaque symbol hides the second species. Split shapes, repeat the identities in a detail view, and retain the common center. The full collection's `../iris/references/observations.md` and `templates/plates/distribution.py` in that skill cover these choices and a lane planner.

[Worked example · How many flowers are hidden by a single point?](https://jlsteenwyk.com/iris/show-individuals.html#example)
