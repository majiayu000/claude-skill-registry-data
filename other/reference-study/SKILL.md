---
name: reference-study
description: Studies examples to decide what transfers to a new setting. Use when asked "what can we learn from these examples?", "compare these references", or "does this precedent apply?" Not for a term definition, a factual recap, or judging the appearance of the current artifact.
---

# Reference study

Start with the decision the examples could inform, the intended outcome and audience, and the conditions in the target setting. Recover what you can from the request and available project context. State reversible assumptions and ask only about gaps that could change the recommendation.

On every invocation, look for and read `.claude/shipyard/reference-study.md` in the project root if it exists. Use its [optional settings](references/overlay-example.md) as defaults for the current request, within the user's scope and source permissions. Without a project root or settings file, use the supplied material and any additional sources the task authorizes and calls for.

## Study the examples

- [ ] **Choose the comparison.** For one example, describe its structure and plausible explanations. For several, look for patterns and meaningful exceptions. For a proposed rule, look for where it would break in the target. In open exploration, start with provisional dimensions and report any changes that affected the findings. Choose dimensions relevant to the decision before ranking examples.
- [ ] **Trace each source.** Group views, versions, summaries and citations by underlying example or dataset. Count independent origins separately from the number of files or reviewers. Preserve useful details and version disagreements. Follow an authorized correction to the claim it changes, including claims repeated by downstream sources. Leave unclear provenance open. For large collections, sample for meaningful variation when coverage permits, and disclose what was inspected and omitted.
- [ ] **Check comparability.** Consider purpose, audience, scale, units, date, viewpoint, operating conditions and selection. Group incompatible cases before comparing them. Identify hidden or missing evidence, including whether failures could have been omitted.
- [ ] **Locate evidence and test interpretations.** Cite the most precise useful locator, such as a revision, section, region or timestamp. Distinguish direct observations, reported results and inferences. Visible features can support a description of form. Claims about construction, causes or effects need their own evidence. Check whether differing definitions or conditions explain a disagreement. Look for the strongest available counterexample that could change the choice and say what surviving disagreements affect.
- [ ] **Decide what transfers.** Compare the source and target conditions. Mark significant recommendations **adopt**, **adapt**, **test** or **set aside** and give the reason for each. For a consequential recommendation, name the smallest observation that could change it. Check what still holds if the strongest source is withdrawn.

## Hand back the finding

Lead with what the decision-maker can use. Give each important claim a source and locator, an interpretation where needed, and its limits or contrary evidence. Use short prose for a small request and a compact comparison for a larger one. Carry forward only authorized evidence. Use a local locator or approved alias for sensitive material.

Report inaccessible sources, unresolved questions and how they affect the recommendation. Finish at the promised coverage or stated limit, or when additional evidence could no longer reasonably change an exploratory decision. Mark an exhaustive request as incomplete if required material is missing. If the evidence changes later, revisit the dependent claims and preserve the findings the change leaves supported.

Close with one concrete `next:` line giving the smallest useful action or the reason to stop. Keep any adoption or execution within the scope explicitly authorized by the user.

`next:` Consider experiment-design if a transfer assumption could change the decision.
