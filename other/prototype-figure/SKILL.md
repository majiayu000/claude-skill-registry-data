---
name: prototype-figure
description: "Make and compare genuinely different scientific figure layouts from the same records when the user wants design options, a comparison, or help choosing a reading order."
---

# Prototype a figure

Agree on the reading test before seeing the alternatives. Examples include “Which control separates the models?”, “Where does subject 14 have no observation?” and “Can I recover the denominator without the caption?” Choose one primary and one secondary question.

Freeze an evidence inventory keyed by source, specimen, condition, value, unit, interval, missing status, control and exclusion. Save an unchanged input copy or digest. Fit each version to the same placement and font budget. Compare identical observations and estimands. If a version depends on aggregation, expose its contributing records and label the change.

## Change the reading task, keep the evidence

For a model and a measurement, try these three directions.

| Candidate | First thing seen | Likely cost |
|---|---|---|
| Measurement first | Distributions and the distinguishing control, with an anatomy key | Explaining the perturbation takes an extra lookup |
| State first | One sketch for each state before a common comparison | A conjecture may look observed |
| Integrated | A drawing, observation row and predictions together | Repeated keys can crowd the data |

For other questions vary the organization by time, unit or anatomy. Swapping hues or rearranging otherwise identical boxes gives little information about which comparison works.

Produce actual small proofs or an accessible switcher. Label them neutrally. Compare exported mark inventories after excluding position and generated object IDs. Account for ties, clipped extremes, alignment, local legends and comparison distance. Read each proof before its caption. Report concrete errors or lookups required. Keep human responses distinct from computational checks and model judgments.

Choose a preferred layout with one reason tied to the primary test and one tradeoff. If the user requested all candidates, preserve them with editable sources. Otherwise advance the chosen one and keep the comparison as supporting material.

With the full collection run `python ../iris/scripts/compose.py --journal nature --width-mm 89 --out choices` from this skill's directory, using a writable absolute destination. The example uses simulated receptor data. The optional `--readers` creates local materials. Do not distribute them without permission.

[Worked example · Where should the reader look first?](https://jlsteenwyk.com/iris/prototype-figure.html#example)
