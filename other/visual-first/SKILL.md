---
name: visual-first
description: Makes visual choices inspectable before committing. Use when someone asks "show me options", "mock this up first", or to compare composition, scale, sequence, or pacing before building. Not for critique of an existing result, settled edits, or technical flow diagrams.
---

# Visual first

## Settings

Read `.claude/shipyard/visual-first.md` from the project root on each invocation when accessible. See [the settings example](references/overlay-example.md) for supported fields. Apply relevant settings unless the current request overrides them. Work from the request and defaults when no settings are available.

## Inputs

Name the choice, intended audience and effect, use conditions, and what the user has fixed or already accepted. Reuse available materials and earlier decisions. State reversible assumptions. Ask only for a missing choice that would materially affect the study. A sketch or named revision is enough to identify earlier work.

## Make the choice visible

1. Choose the lowest fidelity that exposes the difference. For reading order, arrange realistic content at the intended aspect ratio. For proportion, use a scaled mockup or matched silhouettes. For sequence, show transitions and recovery states. For timing or interaction, use a timed excerpt or operable prototype. For legibility at distance, use an actual-size proof at a stated distance.
2. Default to one annotated proposal for a clear direction and contrasting alternatives for an open tradeoff. Change the dimension under review and match relevant content, angle, scale, lighting, playback conditions and finish. If comparing whole directions, name the differences as a bundle and limit claims about individual causes. Include a plausible condition that could reverse the choice, such as longer copy, a smaller format or an interruption. Label stand-ins that could influence judgment.
3. For a visible study, produce and present the artifact using the available medium and authorized sources. Give options stable labels and revision identifiers. Inspect the result at the intended scale, speed or presentation when possible. Correct mismatched conditions before presenting it. If access or rendering blocks a comparison, identify what remains unseen and narrow the claim to the evidence available. For a plan-only request, describe the proposed artifact and inspection method and stop at the plan.
4. Give the tradeoff, a recommendation and the limits of the study. If the user owns a pending choice, ask for the specific decision and allow a different direction, a combination or more evidence. Record accepted, rejected and deferred elements by revision and scope when known. Show a combined direction as a fresh proposal until the user judges it or delegates that choice. Carry accepted features forward as observable criteria and continue only within the requested scope.

## Output

Present the visible study or requested plan alongside the shortest useful decision note. For example, a program proof might show A grouped by venue and B grouped by time, with the same schedule and a room change in both. The note can recommend B for finding the next event and specify that a later hybrid must keep the room-change marker visible in the same view. A recommendation records the agent's judgment. Acceptance records the owner's explicit or delegated decision.

End the review or decision note with one `next:` line naming a concrete action or reason to stop. Put it in the requested report or plan file when there is one. Taking that action remains optional.

`next:` Compare the options under the stated conditions and record the choice, or request a visual-critique if an existing study needs a closer review.
