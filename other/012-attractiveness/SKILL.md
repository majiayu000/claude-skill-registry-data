---
name: attractiveness
description: >-
  Evaluates visual appeal, composition, and style when asked "compare these visual styles", "this layout looks dull", or "review the screen design". Ask the user: visual appeal, feelings after use, or recognizing characters? Not for feelings after use (see likeability), recognizing characters (see legibility), or completing tasks (see usability).
---
# Attractiveness

## Definition and scope

Attractiveness means the visual presentation appeals to its intended audience.
Evaluate appearance in a specified setting; distinguish positive feelings after
interaction (`likeability`), symbol recognition (`legibility`), and successful tasks (`usability`).

## Use when / Don't use when

- Apply to an audience's response to composition, visual rhythm, styling, or imagery.
- Route recognition barriers to `legibility` or `accessibility-access-control`;
  an appealing screen can still exclude its intended users.
- Route complaints about the experience after a task to `likeability` unless
  the user identifies appearance as the acceptance question.
- Route task completion, errors, and recovery effort to `usability`; a preferred
  style does not show that users finish the task.

## Workflow

1. Clarify: Confirm this is the right skill first: if the request does not settle
   "Is acceptance visual appeal, subjective response after interaction, or ability
   to recognize characters?", then Ask the user that question and, if the answer
   names a sibling in Use when / Don't use when, hand off to that skill.
   Inspect existing presentation code, theme assets, design docs, and
   supported viewing contexts before choosing aesthetic changes.
   If the complaint concerns mistakes or unreadable symbols, then separate visual
   appeal from `usability` task checks or `legibility` recognition checks.

2. Specify: Name audience, screen/state, visual question, comparison conditions,
   response method, preservation constraints, and how mixed preferences are reported.
   If the user wants an improvement, then propose this complete trial record:

   ```text
   Illustrative defaults; confirm with the user/stakeholder:
   Audience/artifact: requested audience and screen, using synthetic representative content.
   Context: same viewport, state, content, and delivery quality for compared variants.
   Task: view each variant without task interaction; describe visual appeal and reasons.
   Response: anchored 5-point visual-appeal scale, low = unappealing, high = appealing.
   Decision: prefer a variant only if, within each named audience, more respondents
   rate it above than below the original; report distributions, comments, and ties;
   otherwise report no preference.
   Preservation: same information, controls, brand constraints, and recognition checks.
   Evidence: variant revision, viewing context, presentation order, and response records.
   Status: proposed evaluation, not evidence of audience preference.
   ```

   Ask at most three questions: whose appearance judgments matter;
   which visual/brand and viewing constraints apply; and which comparison or
   acceptance rule should replace the proposal. Proceed to a reversible style draft.
   If the stakeholder supplies no numeric goal, then use the illustrative scale
   and confirm with the user/stakeholder before selecting an acceptance rule.
   State every assumption and proposed default to the user before building; stop for
   the user's reply only when a decision goes beyond the smallest version.

3. Design/Implement: Read [visual comparison practices](./references/design-patterns.md)
   when choosing variants or reducing presentation confounds.
   If a style change hides distinctions or controls, then restore their function
   before asking viewers to prefer it; do not exchange recognition for decoration.
   If multiple visual dimensions change, then retain a variant ledger rather
   than attributing the response to an individual color or spacing decision.
   Build the smallest version that meets the request; list larger extensions as offers
   and add them only with the user's yes.

4. Verify: Inspect rendered variants under the recorded conditions, then collect
   visual judgments separately from task outcomes and post-task sentiment.
   If content or rendering differs between conditions, then disclose that confound
   and withhold a causal claim about styling alone.

5. Report: Show the variants, audience responses, reasons, and functional constraints.
   If only the author judged appearance, then call it a design proposal and leave
   the intended audience's aesthetic response unverified.

## Specification patterns

- **Visual appeal:** For `{audience}` viewing `{screen_state}` under `{conditions}`,
  `{variant}` shall meet `{confirmed_visual_response_rule}` using `{anchored_question}`,
  with `{response_distribution_and_reasons}` retained.
- **Constrained restyling:** Changes to `{visual_dimensions}` shall preserve
  `{information_controls_and_recognition_constraints}`, verified by `{render_review}`
  alongside `{separate_aesthetic_comparison}`.

Use the illustrative response scale and per-audience decision rule above when no
measure exists; confirm with the user/stakeholder. Ask the user to replace the rule
if it does not fit, rather than inventing taste consensus.

## Rules of thumb

- Do ask about appearance before task interaction when isolating visual appeal;
  a frustrating task otherwise contaminates the aesthetic judgment being accepted.
- Don't infer visual appeal from a contrast or transcription pass; those establish
  recognition evidence, not whether the audience likes the composition.
- Do compare the same populated state for aesthetic choices; empty placeholders
  can make a layout seem attractive while its actual content changes the composition.
- Don't choose a visual winner from completion speed; faster interaction can coexist
  with a less appealing style and answers a different acceptance question.
- Do retain which visual dimension each audience rejected, such as spacing or
  surface tone; a pooled preference for a bundled variant cannot show that each
  changed dimension suits every audience.

## Verification

Use rendered-state inspection, visual comparison, and audience-response review
categories. Inspect populated and empty states for clipping or hidden controls.
Record the exact question, anchors, order, device context, and missing responses.
Review recognition and interaction regressions independently; aesthetic ratings
cannot waive either constraint or establish improved task performance.

## Done checklist

- [ ] Retain comparable rendered content, state, and viewport for each variant.
- [ ] Record which visual dimensions changed in each candidate.
- [ ] Inspect that required controls and information remain present and recognizable.
- [ ] Collect the agreed visual question and its scale anchors without task framing.
- [ ] Report response distribution, missing responses, and conflicting visual preferences.
- [ ] Separate aesthetic evidence from task and general sentiment evidence.

## Failure modes

- Selecting a style from the author's taste and claiming audience validation.
- Comparing an empty mockup with a populated production screen.
- Using a recognition check or faster task time as an aesthetic verdict.
- Hiding disliked audience responses inside a single favorable aggregate.

## References

- Read [visual comparison practices](./references/design-patterns.md) when building
  comparable variants, response prompts, or a preservation review.
- Read [queue-screen example](./references/worked-example.md) when separating
  a visual-style choice from recognition and task-performance evidence.
