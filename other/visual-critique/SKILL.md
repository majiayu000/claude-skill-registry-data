---
name: visual-critique
description: Reviews what an existing visual artifact communicates. Use when someone asks "what feels off", "what do you notice first", or to compare drafts or recheck a visual revision. Not for creating mockups, implementing edits, or verifying nonvisual behavior.
---

# Visual critique

## Settings

Read `.claude/shipyard/visual-critique.md` from the project root on each invocation when accessible. See [the settings example](references/overlay-example.md) for supported fields. Apply relevant settings unless the current request overrides them. Work from the request and defaults when no settings are available.

## Inputs

Identify the artifact and revision, audience, use conditions, intended effect and binding criteria. Review existing evidence directly, including rough work. If intent is unknown, describe the observed effect and make judgments conditional. If asked for an independent reading, record the initial impression before consulting the maker's explanation where possible. Disclose prior exposure if it limits independence.

## Review the result

1. Start in the intended presentation. Record what draws attention first, the perceived sequence and the dominant impression before inspecting details. Watch motion at intended speed before studying frames. For interactions, inspect how the viewer enters and leaves the relevant state. When comparing versions, match crop, zoom, data, timing and lighting or qualify the comparison. If access is partial, report the supported findings and name precisely which judgments are blocked. Keep source inspection, reported behavior and direct observation distinct.
2. Anchor each finding to the revision and a region, page, state or timestamp. State what is visible, how it affects the intended experience, and the shortest check that could confirm the consequence or distinguish plausible causes. Keep explanations provisional until tested. Bound observations to the inspected scale. A still can show clipping within its frame, while timing needs playback.
3. Classify a confirmed violation of a binding criterion as a **defect**, a plausible consequence needing confirmation as a **risk**, and a matter of taste as a **preference**. Rank findings by impact, reach and reversibility. Preserve intentional departures that serve the goal and name what should survive revision. If audiences need different things, give conditional recommendations. A failed binding criterion remains visible even when other goals are met.
4. Recommend the smallest useful change and how to check it under comparable conditions. On recheck, inspect the same anchors in the new revision and report resolved findings, remaining findings and new regressions. A critique authorizes a review. Make edits only when separately requested, including when the same request expressly includes them.

## Output

Lead with the strongest finding or readiness in the inspected scope. Use **ready**, **revise** or **blocked** for each material scope, with a brief reason. Readiness is a recommendation. Record approval only when it has been given.

For example, a poster proof may need revision if the sponsor mark draws attention ahead of the route number in the supplied reduction and route priority is required. Keep the destination prominent and try reducing the sponsor mark's contrast. Recheck attention in the same reduction, and leave reading distance open until there is a print proof.

End the review or decision note with one `next:` line naming a concrete action or reason to stop. Put it in the requested report or plan file when there is one. Taking that action remains optional.

`next:` Try the smallest recommended change and recheck the same evidence, or supply the specific missing view if the decision is blocked.
