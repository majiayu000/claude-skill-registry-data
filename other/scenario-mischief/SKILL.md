---
name: scenario-mischief
description: "Use when generating video with TBC's Mischief models on Scenario via MCP, or deciding whether a low-cost video model is good enough for a shot: animating a face or eye close-up, a flat 2D illustration, a calm slow-moving scene, or a slow transition between a start and an end image. Also use when a Mischief clip morphs, warps, comes back cropped, or sounds bad. Keywords: Mischief 1, Mischief 2, TBC, The Biological Computing Co, I2V, T2V, cheap, affordable, budget video."
license: MIT
---

# Scenario Mischief Video

## Overview

Mischief, TBC's video family on Scenario, trades range for price: low-cost clips that hold up only
when almost nothing moves fast. Decide whether the shot fits before choosing a member. A cheap clip
that morphs is wasted spend.

"In testing" below marks behavior seen in Scenario hands-on testing at authoring time, not a
published spec.

Connection and the core loop: see the `scenario` skill; model-agnostic video work and the other
video families: the `scenario-video` skill. If a sibling skill named here is missing from your
available skills, load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Does the shot fit?

Pick Mischief when cost matters and the shot is one of these:

- a face or eye close-up with small movement (Mischief 1);
- a flat 2D illustration brought gently to life (Mischief 1);
- a calm scene with slow movement (Mischief 2);
- a slow change from a start image to an end image: in testing, Mischief 2 followed both closely.

Pick something else when the shot needs any of these:

- **Fast motion**: action, sport, dance, combat, whip pans. In testing, people and objects morphed
  and changed shape on both members.
- **An object that turns or rotates**: a product turntable, a spinning prop. In testing, objects
  changed shape on Mischief 1. Mischief 2 was not tested on this: expect the same.
- **Readable words or numbers, from text alone**: they came out wrong in Mischief 2 text-to-video. A
  calm shot with the sign left blank still fits: composite the words afterwards
  (`scenario-text-overlay`, `scenario-video-assembly`).
- **Natural textures, from text alone**: a wheat field looked bad in Mischief 2 text-to-video.
- **Sound that ships**: Mischief 1 is silent, and Mischief 2's sound quality was very poor in
  testing.
- **A ratio other than 16:9 or 9:16, or more than 768p from the generator.**
- **Reference images**: neither member lists them.
- **An edit of existing footage**: neither member lists it. Trims, grades and effects are
  `scenario-video-editing`. A restyle is `scenario-video`, which finds a model with `recommend` and
  `capability` `video2video`.

For the others, call `recommend` with the user's own words and `capability` `img2video` or
`txt2video`, and handle `next_step` as the `scenario` skill directs. Set `priority="cost"` when the
budget is the constraint. If the user named Mischief for a shot on this list, say what is likely to
fail and offer the alternative. Unattended, spend nothing on that shot: report why and the
alternative with its estimate. Run it on Mischief only when the task accepts the risk, on the
alternative only when the task allows another model.

Before sending confidential or customer inputs, check the model's current compliance status on
Scenario: `complianceMetadata.enterpriseStatus` in `model_get` (via `scenario_tool_execute_read`).
Do not trust the status in a `search` hit, which can lag: at authoring time it said `Ready` for both
members while `model_get` said `Pending`. Read it for both members, even to run one. Unless both say
`Ready`, use neither: pick a model from another family whose status is `Ready`. Unattended, stop and
report when none exists or the task allows no other model.

## Which member

At authoring time; `model_schema_get` is the contract:

| Need       | Mischief 1                             | Mischief 2                          |
| ---------- | -------------------------------------- | ----------------------------------- |
| Input      | `image`, required                      | text alone, `image`, or both frames |
| `duration` | 3 or 5 s                               | 5, 10 or 15 s                       |
| Shape      | landscape only                         | `aspectRatio` `16:9` or `9:16`      |
| Size       | `resolution` `480p` or `720p` (16 fps) | 1344x768 or 768x1344                |
| Sound      | none                                   | `generateAudio`, on by default      |

- The end frame is `lastFrameImage`. It works only with `image` set too.
- Both are named "Image to Video", but Mischief 2 also runs from text alone. Mischief 1 does not.
- For a vertical clip, use Mischief 2. Mischief 1 always returns landscape.
- With a usable still, prefer image-to-video on Mischief 2: the word and texture failures above were
  seen in text-to-video. Image-to-video is not proven free of them, so check the output.

## Getting a usable clip

- **Check the canvas first.** By default (`imageTransform` `center_crop`) an image of another shape
  is cropped around its center. A square keeps only the middle 56% of its height on a landscape
  clip, which can cut the hair or the forehead.
  - The face survives that crop: send the image as is. Paying for a centered crop first changes
    nothing.
  - It does not: expand the still to 16:9, or to 9:16 for a vertical Mischief 2 clip
    (`scenario-image-editing`, Photoroom Expand at authoring time). That edit was quoted above a
    Mischief 1 clip, so price both.
  - No Scenario tool crops around a chosen point at authoring time. An off-center crop has to be
    made before the upload.
  - `imageTransform` `resize` keeps the whole image but stretches it.
- **Ask for one slow, steady movement.** A blink, a breath, hair drifting, a slow push-in. Name what
  stays still. The still already fixes the look, so do not describe it again.
- **Set `promptExpansionMode` to `original` when every beat matters.** The default, `enhanced`,
  rewrites the prompt. In two same-seed Mischief 1 pairs, it dropped a requested blink once, and
  `original` kept it both times.
- **Keep objects facing the camera.** Use a slow push-in instead of turning them.
- **For a start and end image, keep the two close**: same subject, framing and light. A large change
  in a short clip is fast motion. One view going from day to dusk ran clean at 5 s with `original`.
- **Plan the sound separately.** On Mischief 2, set `generateAudio=false` (it saves nothing), then
  add effects, voice or music with `scenario-audio`.
- **Price with `dry_run`.** Cost rises with length on both members, and with `resolution` on
  Mischief 1: draft at the shortest length, and at `480p` there. Before a batch, compare the quote
  with a `recommend` pick. Mischief can be missing from that ranking, which is not a low rank.
- **Stop after two failures of the same kind.** Morphing is a limit of the family, not of the
  prompt: slow the shot down once, then switch models.

## Worked example: a square character portrait, brought to life

The brief: "make her portrait feel alive, cheaply". A face close-up, small movement, no sound: it
fits Mischief 1.

1. `search` with `target="models"`, `query="mischief"`, `public=true`. Take Mischief 1, e.g.
   `model_tbc-mischief-1-i2v` (its sibling is `model_tbc-mischief-2-i2v`; live hits at authoring
   time, so re-discover each session). No hit: stop and report.
2. `model_schema_get` with that id: confirm the fields and values below.
3. `upload_asset` the portrait unless it is already on Scenario, then look at it. If the middle 56%
   of its height holds the whole head, skip the edit in steps 4 and 5.
4. Price everything before anything runs. `model_run` with `dry_run=true` for the clip, on the
   original asset id since the image does not change the price:
   `parameters={"image": "<asset id>", "prompt": "She blinks once, then a faint smile forms. A few strands of hair drift slowly. Her head and shoulders stay still. Locked-off camera.", "duration": 3, "resolution": "720p", "promptExpansionMode": "original"}`.
   Then `dry_run` the sideways expansion to 16:9 (`scenario-image-editing`). Unattended, go on only
   when the task's budget or count covers both; otherwise report the two prices and stop.
5. Run the expansion and check the face against the original. Run the clip without `dry_run`, with
   `wait=false` and `image` set to the asset id the edit returned, passed as is with no second
   upload. Then `jobs_wait` with the job id, re-called with `pending_job_ids` until none remain,
   never a second `model_run`.
6. Check the clip on its frames. `asset_display` can return only a link for a video, so
   `asset_download` it and pull frames locally (`ffmpeg`, 8 a second). Without local tools, use
   `model_scenario-video-to-image-seq` (a fixed id: Scenario's one frame extractor). It is billed,
   so price it and count it in the budget.
   - Compare the eyes, teeth, hands and object outlines from first frame to last. If the face
     changes shape, ask for less movement once, then switch models.
   - Time each beat: in three `original` takes of this prompt, the blink ran from under half a
     second to over a second.

## Common mistakes

- Choosing Mischief on price alone for action, dance or a product spin.
- Sending a portrait or square image to Mischief 1 and losing the top of the head to the crop.
- Paying for a centered crop that Mischief makes for free.
- Fixing a crop with `imageTransform` `resize`: it stretches the subject.
- Prompting signage, a price or a date into Mischief 2 text-to-video.
- Shipping Mischief 2's own sound without listening to it.
- Rerolling a morphing clip instead of slowing the motion or changing model.
- Assuming one member's lengths, shape or resolution on the other.
