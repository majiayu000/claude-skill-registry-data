---
name: reelsmith-story
description: Make a Reelsmith video with no footage, or from a voice recording only, using the story tool. Use when the user has a topic or a script but no clip, or only a voiceover, or needs to choose between recording and story mode.
---

# reelsmith-story

Part of the `reelsmith` skill (step 5, source). Pick the source first:

- **A clip of the creator talking:** `analyze` it. A real face and voice beat any backdrop, so ask
  for a clip whenever the creator is willing to record one.
- **A voice recording but no video:** `story` with `voiceoverPath`. Words are timed from the voice.
- **Nothing recorded:** offer both. Either they record a take reading your script (tips in
  `reelsmith/references/script.md#recording`), or you make a `story` video from the script now.
- **A long talk or podcast:** `analyze`, then cut one idea out of it. One idea per video.
- **Their past reels as a reference:** `clone_style` on 3-5 local files learns their cut pace and
  caption habits. Put the profile in the plan.

For `story`: write the script first (`reelsmith/references/script.md`), then call `story` with
`script`, and optionally `title`, `pace`, `voiceoverPath` and `styleId`. It returns an
`analysisId`, the timed words, visual moments and a starter plan; continue with `plan_edit` and
`render`.
