---
name: integrate-evidence
description: "Make a scientific figure that pairs an illustration, anatomical landmark, mechanism, assay or model prediction with its actual measurements, control or rival explanation. Use for a coupled drawing and result."
---

# Illustration with evidence

Write down the correspondence before drawing. For each case identify the entity key, feature in the drawing, measured feature or test, observation unit, comparator, value, uncertainty and denominator. Verify unique joins. A phenotype can motivate a measurement without being the sampled individual. Label representative artwork accordingly.

## Make the comparison local

| Relationship | Composition | Guardrail |
|---|---|---|
| Anatomy to measurement | Bracket the actual landmarks, repeat the measurement name and unit on the plot, label the example mark | Derive the bracket and numeric label from the same record. Specify which parts are schematic. |
| Two measured parts | Give each axis its own small part and bracket. Put its distribution on the matching margin. | Preserve orientation, units, bins and membership. Trace a tied point to both margins and every row. |
| Rival explanations | One row per state with a shared quantitative axis, observations and both predictions | Show the condition in which the predictions diverge. Make coincident predictions visible as a joint mark. |
| Sequence or region to signal | Align tracks on one reference and preserve the feature boundaries | State coordinates, strand, endpoint convention, changes of unit, and unmeasured positions. |
| Image to selected subset | Connect the exact selection box to its crop, then map region IDs to data | Preserve the source pixels. Derive scale bars and centroids from the acquisition calibration. |

Use proximity first. A compact drawing beside each result often eliminates a legend. Keep the same name, symbol and `ggpubfigs` or `pypubfigs` color at both ends. Avoid connecting unlike specimens, using arrows for mere correspondence, or presenting a predicted product as observed. Show controls with equal care. Give a shared key only to symbols whose meaning stays the same.

## Prove that the drawing earns its space

Try reading the evidence with the illustration hidden. Name the additional decision the illustration enables. If it contributes nothing, simplify or relocate it. Identify an ordinary observation and an exception. Trace both to the original record, drawing, plotted position and reported count. Read back in the opposite direction, starting from the control. State the strongest surviving alternative alongside the conclusion.

For example, a receptor sketch cannot establish occupancy. Show which state separates two predictions, how many outcomes were measured and where each outcome fell. A missing eighth observation changes the denominator even when the seven dots favor one model.

If installed, `../iris/scripts/figures.py mechanism --design integrated --out demo` (run with Python) demonstrates this comparison using simulated data. Consult the sibling skill's `references/cartoons.md` for other arrangements. Adapt the scientific drawing and the encoding together. Deliver editable sources, a proof, a legend and a short accessible description.

[Worked example · Which control separates the models?](https://jlsteenwyk.com/iris/integrate-evidence.html#example)
