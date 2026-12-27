---
name: review-figure
description: "Critique a scientific figure, illustration, abstract or infographic without modifying it. Identify misleading encodings, scientific ambiguities, illegible details or accessibility problems and give precise, ranked feedback."
---

# Review a scientific figure

Preserve a first reading. Open the actual export at the intended placement before examining its caption, source code or claimed conclusion. State which sample is being compared with which, the direction, approximate magnitude and uncertainty. Name any inference you cannot recover. If the user already disclosed the result, do not describe your reading as blind.

## Challenge that reading

1. Follow an ordinary mark, an extreme and a control. What do size, area, distance, shape and color encode? Do the denominator and number of visible units agree? Does the summary obscure a reversal, dependence or missing visit?
2. Check the illustration. Identify what is measured, illustrative, proposed or selected after viewing the data. Inspect the endpoint of each leader and the operation implied by each arrow. For a recognizable subject compare the actual outline, attachment, overlap and an intervening gap with a credited, pose-matched reference. A different pose can explain anatomy while giving misleading proportions. If the reference is unavailable, mark that check unresolved. On revisions, check the exported drawing again alongside the original and confirm that unrelated evidence did not move.
3. Read the caption, accessible description and source when available. Compare terms, units, axis crossings, rounding, evidence strength and exclusions. Without source data, label any scientific discrepancy you cannot resolve as a question. Avoid converting visual impressions into verification.
4. Reduce to the actual printed width and inspect grayscale and a relevant color-vision simulation when possible. Check whether adjacent series still differ, smallest labels remain readable and shared axes still align after placement. Record what you inspected and what was unavailable.

Report issues in consequence order. For each give **location → plausible false reading → observed evidence → smallest repair → retest**. Separate a wrong value or reversed direction from a hard-to-find label and a stylistic preference. Include a feature worth preserving. If the figure passes, say which checks support that judgment and what remains open. No quota of criticism is needed.

Example. A mean interval can appear to cross zero even if its numerical endpoint is slightly above it. Check the source and printed stroke footprint. Recommend a local exact bound or an enlargement. Never propose moving the mark away from zero.

When two alternatives need an actual reader test, the optional `../iris/scripts/reader_test.py` prepares matched, locally stored review materials. Describe a model or automated check as such. Never report it as a human study.

[Worked example · What would a reader get wrong?](https://jlsteenwyk.com/iris/review-figure.html#example)
