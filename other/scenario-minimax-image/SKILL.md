---
name: scenario-minimax-image
description: "Use when generating or editing images with MiniMax image models on Scenario via MCP: text-to-image, instruction editing of an existing image, combining or compositing up to 16 reference images cited as image 1, image 2, subject or style guided generation, 1K, 2K or 4K output, ratios from 1:3 to 3:1, auto ratio, prompt enhancement on or off, a fast tier. Keywords: MiniMax H3 Image, H3 Image Highspeed, Minimax Image 01, txt2img, img2img, image edit, multi-reference."
license: MIT
---

# Scenario MiniMax Image

## Overview

MiniMax's image family on Scenario generates and edits through one schema. A `prompt` alone makes an
image. The same `prompt` with `referenceImages` edits a picture, combines several, or generates a
new image guided by their subjects and style. Two members are in use, a standard one and a fast tier
(Highspeed), and their schemas are identical field for field.

The family has no mask, no seed, no negative prompt and no transparent, layered or vector output. An
edit is therefore steered by words and references only, and a result cannot be reproduced exactly.

Discover members with `search` (`target="models"`, `query="minimax image"`, `public=true`) and treat
`model_schema_get` as the contract. Connection and the core loop: see the `scenario` skill in this
repo; model-agnostic image work: the `scenario-image` skill. If a sibling skill named here is
missing from your available skills, load it with `skill_get` (Scenario MCP) or ask the user to
install it (https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas
and flag the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs and the input that triggers each (names and caps from the live schema, at authoring time):

| Job                                      | Trigger                                                      |
| ---------------------------------------- | ------------------------------------------------------------ |
| Image from text                          | `prompt`, `referenceImages` left empty                       |
| Edit a picture by instruction            | `prompt` with the change, the picture in `referenceImages`   |
| Combine several pictures into one        | `prompt` citing image 1, image 2, up to 16 `referenceImages` |
| New image guided by a subject or a style | `prompt` plus the reference, its role stated in words        |
| Several options of one prompt            | `numOutputs` 1 to 4                                          |
| Explore, then final                      | `numOutputs` up to 4, then the final `resolution`            |

Inputs shared by both members:

| Input             | Contract                                                                      |
| ----------------- | ----------------------------------------------------------------------------- |
| `prompt`          | required, up to 32,000 characters                                             |
| `referenceImages` | array, up to 16, 30 MB each, 128 to 8,192 px per side, aspect ratio up to 4:1 |
| `aspectRatio`     | 12 fixed ratios from 1:3 to 3:1, or an empty string for auto (the default)    |
| `resolution`      | `1K`, `2K`, `4K`: about 1,024, 2,048 or 4,096 px per side for a square        |
| `enhancePrompt`   | default true; rewrites the prompt with more detail                            |
| `numOutputs`      | 1 to 4                                                                        |

`referenceImages`, `resolution` and `numOutputs` carry `cost_impact`. The two members differ by tier
only. Neither schema says what the fast tier trades. At authoring time Highspeed was priced above
the standard member at every resolution, so `dry_run` both on the same payload and compare one
result from each before choosing for a batch.

## The three settings that depend on each other

`enhancePrompt`, `aspectRatio` and `referenceImages` are linked, and this is the part of the schema
an agent gets wrong.

- Auto ratio is the empty string, and it is the default. Auto lets the prompt rewrite choose the
  shape, so it needs `enhancePrompt` on.
- `enhancePrompt: false` runs the exact wording. It is available only with a fixed `aspectRatio` and
  no reference image.
- An edit always rewrites the prompt. With any reference image, `enhancePrompt` cannot be turned
  off.

The schema does not say that auto follows the shape of the first reference. When an edited picture
must keep the shape of its source, set the nearest fixed `aspectRatio` yourself and check `width`
and `height` with `asset_get` after the run.

## Prompting with references

One field holds every image, whether it is the picture to edit or a guide for subject or style.
There is no role field and no weight, so the prompt assigns the roles.

- Cite each image by its position in the array: "image 1", "image 2", in upload order. The schema
  asks for exactly this form.
- State the role of each image in a clause: "image 1 is the photo to edit", "image 2 is the jacket
  to put on her", "image 3 gives the color palette only".
- For an edit, name the one change, then list what must stay: subject, framing, light, background.
  Because the prompt is always rewritten on an edit, the keep list is the main protection against
  drift.
- Pass an array even for one image. A bare value is ignored, and the run becomes a text-only
  generation with no error.
- Check each reference against the limits before upload: side between 128 and 8,192 px, aspect ratio
  no wider than 4:1, file under 30 MB.

Text inside the image, such as a poster headline, is not stated by the schema. At authoring time,
one run on the fast tier with `enhancePrompt` false and a fixed 2:3 ratio rendered two quoted
strings exactly, with no extra words. One run is not a guarantee: quote the exact copy and proofread
the result before any batch.

## Draft to final without a seed

There is no seed, so a draft cannot be re-rendered as the same image at `4K`. A `1K` draft saves
nothing over `2K`: `dry_run` priced them the same at authoring time, and only `4K` cost more. Two
routes work with what the schema offers:

1. Explore composition at `2K` with `numOutputs` up to 4, settle the prompt, then run the settled
   prompt at the final `resolution` with a few outputs and choose among them.
2. Keep an approved draft and enlarge it with an upscaler found through `recommend`
   (`capability="img2img"`, the user's words about upscaling).

Passing the approved draft back as a reference is an edit, so its prompt is rewritten and the image
may move. Use it for a targeted change, not as an upscale.

## Placing a small object at its true size

Added objects come back too large. At authoring time a dropper bottle on a coffee table came back at
1.1 to 1.5 times the table's height when asked for in centimeters, and at 0.9 to 1.0 times when
asked for as 4 percent of the image height with landmarks in the room. No wording reached true
scale. State the size against a landmark in image 1, then measure. When the scale is a requirement,
do not pay for more runs: cut the object out, scale it to the landmark, and paste it with a soft
shadow onto the original photo, locally. That also keeps every other pixel.

## Worked example: a product placed in a room

1. `search` with `target="models"`, `query="minimax image"`, `public=true`. Keep the standard
   member, e.g. `model_minimax-h3-image` (a live hit at authoring time: re-discover each session),
   or its fast tier. No hit: stop and report.
2. `model_schema_get` on the member you will run. Read the `aspectRatio` values and the reference
   limits.
3. `upload_asset` the room photo and the bottle photo (see the `scenario` skill). `asset_get` the
   room photo for its `width` and `height`: it is 3:2.
4. `model_run` with `dry_run=true` and
   `parameters={"prompt": "Image 1 is the room to keep. Image 2 is the bottle to add. Place the bottle from image 2 on the low table in image 1, about one quarter as tall as the table, lit by the window on the left with a soft shadow on the table. Keep the room, the furniture, the framing and the light of image 1 unchanged. Keep the bottle's shape, label and color from image 2.", "referenceImages": ["<room asset id>", "<bottle asset id>"], "aspectRatio": "3:2", "resolution": "2K", "numOutputs": 2}`.
   `enhancePrompt` is left at true: an edit cannot turn it off. Unattended, run only inside a budget
   or count the task states; otherwise report the price and stop.
5. Run it with `wait=false`, then `jobs_wait` on the job id, re-called with `pending_job_ids` on
   timeout, never a second `model_run`.
6. `asset_display` both options. Compare the room against the source and the label against the
   bottle photo. If the room moved, lengthen the keep list and run again. Measure the bottle against
   the table: too large is the usual result, and the fix is the local composite above.
7. Only when the brief needs more pixels, repeat the settled payload at `"resolution": "4K"`, with
   `dry_run=true` first and the same budget rule: 4K costs more, and it is a new take.

## When to pick this family, when to look elsewhere

Order candidates with a live call: `recommend` with `capability="txt2img"` or `"img2img"` and the
user's own words. A recently added member may have no measurement yet: a missing figure is not a low
one. When two candidates look close and the output matters, run one same-input test.

Hard limits decide before quality does. Look elsewhere when the request needs:

- a mask (`recommend` with `img2img`), or a region that must stay pixel-identical (composite the
  edit back over the source);
- a seed, for a reproducible result;
- a transparent background, layers or a vector file;
- an exact pixel size, since sizing is by ratio and tier;
- a purpose-built step such as background removal or upscaling, where a tool member returns a fixed
  output for a batch.

## Replaced members

| Old member       | Use instead      |
| ---------------- | ---------------- |
| Minimax Image 01 | MiniMax H3 Image |

## Check the result

Use what the job already returns, then one local look at the file.

- `asset_get` the size and ratio and count the assets against what was asked.
- Edit with a keep list: the room, furniture and light are kept and the added object is
  recognizable.
- Read the printed words back from the image, only when text was asked: both strings spelled exactly
  and no other words. Label text cannot be judged if the source has none.

## What you can control and keep consistent

- **References cited by number** (`referenceImages`, up to 16, named "image 1", "image 2" in the
  prompt): give each image a role, so a product, a person or a palette carries into every new
  picture (see "Prompting with references").
- **Keep list in the prompt**: with no mask and no seed, naming what must stay is the only hold on
  an edit.
- **Fixed aspect ratio** (`aspectRatio`, 3:1 to 1:3): keeps a series, or an edit and its source, in
  one shape; auto is the empty string.
- **Exact wording** (`enhancePrompt: false`, fixed ratio, no references): the prompt runs as
  written, for quoted text.
- **Several takes per run** (`numOutputs`, 1 to 4): choose at the final `resolution`, since a draft
  cannot be re-rendered.

## Common mistakes

- Setting `enhancePrompt: false` with a reference image or with auto ratio. Neither combination is
  available: fix the ratio and drop the references, or leave enhancement on.
- Looking for an `auto` value. Auto is the empty string, and it is already the default.
- Passing one reference as a bare value. It is ignored: always send an array.
- Writing "the first photo" or a file name. Cite "image 1", "image 2" in upload order.
- Assuming an edit keeps the source shape. Set `aspectRatio` to match the source.
- Expecting a draft and a final to match. There is no seed: choose among outputs at the final tier.
- Re-running because `jobs_wait` timed out. Re-call it with `pending_job_ids`.
