---
name: scenario-z-image
description: "Use when generating or transforming images with Z-Image models on Scenario via MCP: fast text-to-image drafts, photoreal stills, image-to-image redraws by strength, low-strength light redraw passes, restyle, edge, depth, or pose control maps that keep a layout or a pose, Z-Image LoRAs, steps and guidance settings, or choosing between the base and Turbo members. Keywords: Z-Image, Z-Image Turbo, Tongyi, txt2img, img2img, ControlNet, canny, denoise, strength, LoRA."
license: MIT
---

# Scenario Z-Image

## Overview

Z-Image members on Scenario make an image three ways: from text, from a start image redrawn by
`strength`, and from edge, depth, or pose maps that fix the layout. Trained Z-Image LoRAs apply on
top of each. The family has no instruction field, no mask, and no reference-image input. It redraws
the whole picture, so it cannot change one thing and keep the rest, and it follows a subject or a
style only through a LoRA. Two members were public at authoring time: the base member and Turbo, the
few-step member. Discover them with `search` and treat `model_schema_get` as the contract.

Not covered here: LoRA training (`scenario-model-training`), instruction edits and upscaling
(`scenario-image-editing`).

Connection and the core loop: see the `scenario` skill in this repo; model-agnostic image work: the
`scenario-image` skill. If a sibling skill named here is missing from your available skills, load it
with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs by the input that triggers them. Both schemas list them all, but map runs belong on Turbo:

| Job                                 | Input that triggers it                  |
| ----------------------------------- | --------------------------------------- |
| Generate from text                  | `prompt` alone                          |
| Redraw or restyle a start image     | `image` plus `strength`                 |
| Light redraw, not an enhancer       | `image` plus a low `strength`           |
| Keep a layout, a structure, or pose | `controlImage` plus the scale field     |
| Apply a trained look or character   | `modelId` or `loras`, with `lorasScale` |

What separates the members (defaults at authoring time):

| Contract                              | Z-Image                | Z-Image Turbo                   |
| ------------------------------------- | ---------------------- | ------------------------------- |
| `numInferenceSteps` default           | 28                     | 9                               |
| `guidance`                            | 1 to 10, default 5     | no field                        |
| `strength` default                    | 0.6                    | 0.75                            |
| `controlnetConditioningScale` default | 0.75                   | 0.7                             |
| `image` together with `controlImage`  | schema does not forbid | schema says they cannot combine |

Shared contract:

- `prompt` is required and capped at 2,048 characters, as is `negativePrompt`.
- `width` and `height` run from 128 to 2048 px in multiples of 16. No default is stated: set both.
- `numOutputs` runs from 1 to 4 and defaults to 4. It and `numInferenceSteps` carry `cost_impact`.
- `controlImage`, `loras`, and `lorasScale` are arrays even for one value. A bare value is ignored.
- `loras` takes up to 6 LoRAs, each with a `lorasScale` from 0 to 2 in the same order. Both members
  accept the three Z-Image LoRA types.
- `seed` reproduces a result only on the same member, at the same size and settings.

Validation is loose. At authoring time `dry_run` priced a Turbo payload with `image`,
`controlImage`, and a height of 1080, without an error. Hold to the schema yourself.

## Draft on Turbo, finish on the base member

Practitioner reports in this skill are untested on Scenario at authoring time: check the first
output.

- Compose on Turbo. Keep its default step count: practitioners stay between 8 and 10 and report
  worse images above that.
- Turbo has no `guidance` field. Whether `negativePrompt` acts on it is untested, so state what the
  picture shows in the prompt and keep exclusions for the base member.
- Move a kept text prompt (no control map) to the slower base member when likeness or an art style
  matters. Its `guidance` and `negativePrompt` both act. Practitioners run it near guidance 4 with
  20 to 30 steps and report artifacts at higher step counts.
- Draft near 1024 px on the long edge. Practitioners report that large single-pass output turns soft
  and desaturated, with broken framing.
- For a larger final, enlarge the keeper with an upscaler (`recommend` with capability `img2img`),
  then, if a light restyle is wanted, run one low-strength pass here, within the 2048 px cap.
- Full HD is not on the 16 px grid. Ask for 1920 by 1088 and crop 8 px.

## Write a long, literal prompt

Scenario adds no prompt expansion on these members. Write the long version yourself, or call
`prompt_spark` on a short draft.

- Order: subject and outfit in detail, then setting, camera angle, depth of field, lighting, color
  grading, and surface texture.
- State the person's appearance: age, complexion, hair. With none given, practitioners report that
  Turbo returns the same look across runs.
- Vary by changing the prompt. On Turbo a new seed changes little.
- Words are read literally. When a defect appears, find the sentence that describes it by metaphor,
  delete it, and rerun.
- Use double quotation marks only around text wanted in the image. Elsewhere the quoted words can
  come back as garbled lettering.
- Open with the medium ("A watercolor painting of..."), and repeat it for the setting. A style word
  attached to the subject styles the subject only.
- With a LoRA, put its trigger word first, then restate fixed traits such as hair and eye color.
  Start `lorasScale` near 0.8. Practitioners report that a LoRA trained on the base member carries
  to Turbo, and that the reverse is weaker.

## Set strength and control scale by the job

`strength` decides how much of the start image survives. Practitioner-reported ladder, to confirm on
your own input:

| `strength`  | What comes back                                             |
| ----------- | ----------------------------------------------------------- |
| 0.05 to 0.1 | the same picture                                            |
| 0.2 to 0.3  | light redraw: layout and pose hold, small details can shift |
| about 0.5   | composition kept, detail added, a person's face changes     |
| 0.7 and up  | a different image on the same rough layout                  |

- Both defaults are redraw values. Set `strength` yourself for a light pass.
- Limit: a low-`strength` pass is a redraw that keeps the layout, not a detail or skin enhancer. At
  authoring time, on a 2048 px studio portrait of a man in glasses, 1024 px out: Turbo at 0.25 kept
  framing, pose, glasses and shirt, with a touch more stubble texture, and the Laplacian detail
  measure came out at 0.68 of the source's. The base member at 0.3, guidance 4, default steps showed
  more skin grain but changed the glasses frame. On a flat illustration at 0.25 the output stayed
  flat. For a sharper or more detailed copy of an image, call `recommend` with
  `capability="img2img"` and the user's words (upscale or enhance).
- Use a low `strength` to restyle lightly or to move an image to a new size while keeping its
  composition. Keep the prompt to a short description of the picture.
- A light pass does not repair structure: a wrong finger count stays. Regenerate, or raise
  `strength` and accept the drift.

Control maps carry structure only, and they are made beforehand.

- Find the preprocessor with `recommend`: `capability="img2img"`, `features=["modality"]`, and the
  map in words ("make a canny edge map of this photo to use as a control image"). Read its fields
  with `model_schema_get`.
- Keep the `features` filter. Without it, at authoring time, a depth request ranked first a model
  that returns a color-coded map, not a grayscale one.
- Pass the map in `controlImage`, never the photo.
- Send maps to Turbo only. At authoring time the base member returned pure noise in both runs with a
  canny map (scale 0.7 with guidance 4, and all defaults), while the same prompt without the map
  came out clean. The job still reports success, so look at the output.
- Check the map before using it. On a bright photo the default canny thresholds lost the window, and
  lower ones (20 and 60) kept it.
- Hold `controlnetConditioningScale` between 0.6 and 0.8. Near 1 the map overrides the prompt. At
  authoring time, a canny map of a living room at 0.7 kept the sofa, lamp, window, plant, table and
  camera angle in a new night scene on Turbo.
- Describe the new picture in full. The map adds no subject, color, or light. When a run invents
  furniture or swaps colors, tie each color to a place ("the armchair left of the table is red"),
  say what is empty, and raise the scale to 0.8.
- Give `width` and `height` the map's aspect ratio.

## When to pick this family, when to look elsewhere

Pick it for volume: photoreal drafts, start frames for video, layout-locked scenes from a map, and
runs with a Z-Image LoRA. It is a light, fast lane.

Hard limits, each with the live call that finds another route:

- Change one element and keep the rest, or fill a masked region: `recommend` with capability
  `img2img` and the edit as `prompt`.
- Follow a subject or style reference image with no LoRA: `recommend` with
  `features=["referenceImages"]`.
- Exact copy on a poster, logo, or label: text comes back with typos and doubled labels. Route
  through `recommend`, or add the text afterwards as an overlay.
- Above 2048 px per side, or a transparent background: no field for either.

Text-to-image and map-guided work have two lanes: this light one, and a general-purpose frontier
member where quality comes first. Call `recommend` with the capability, a `priority`, and any
required input in `features` (for example `["controlImage"]`) to order them at request time. A model
with no measurement is unmeasured, not low. When two are close and the output matters, run one
same-input test. Unattended, only inside the task's budget or count; otherwise report both prices.

## Worked example: a new scene on a kept room layout

1. `search` with `target="models"`, `query="z-image"`, `public=true`. No hit: stop and report,
   before any paid step. `upload_asset` the room photo for its asset id. It is 4:3 here: for another
   shape, set `width` and `height` in step 4 to the photo's ratio.
2. `recommend` with `capability="img2img"`, `features=["modality"]`, and
   `prompt="make a canny edge map of this room photo to use as a control image"`. Stop and report on
   `no_match`. `model_schema_get` on the pick, then `model_run` on it with `dry_run=true` and, if
   its fields match, `parameters={"image": "asset_room", "modality": "canny"}`. Unattended, run
   billed work only inside a budget or count the task states; otherwise report the price and stop.
   Run it with `wait=false` and `jobs_wait`, re-called with `pending_job_ids` on timeout. The output
   is the edge map.
3. `model_schema_get` on the Turbo hit of step 1, e.g. `model_z-image-turbo` (a live hit at
   authoring time: re-discover each session). Check that `controlImage` is still an array field.
4. `model_run` with `dry_run=true` and
   `parameters={"prompt": "A cozy bedroom at night, warm string lights along the headboard, a knitted blanket on the bed, snow visible through the window. Eye-level wide shot, soft warm practical lighting, shallow depth of field, muted teal and amber color grading.", "controlImage": ["asset_edge_map"], "controlnetConditioningScale": 0.7, "numOutputs": 1, "width": 1024, "height": 768}`
   to read the price; same unattended rule. Run it with `wait=false`, then `jobs_wait` on the job
   id. On a timeout call `jobs_wait` again with `pending_job_ids`, never a second `model_run`.
5. `asset_display` the result next to the photo. Walls or furniture moved: raise the scale to 0.8.
   Prompt ignored: lower it to 0.6.
6. To finish on the base member, pass the approved Turbo output as `image`, with no `controlImage`,
   `strength` 0.3, `guidance` 4 and 28 steps, `dry_run` first, same unattended rule. At authoring
   time this kept the furniture within a few pixels and refined the snow and light, but one run
   changed a plant's species. For a larger file, use an upscaler (`recommend` with
   `capability="img2img"`).

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- `asset_get` the output size against `width` and `height` asked.
- Layout hold: put source and output side by side once and check pose, framing and objects.
- Map runs: confirm the edges of the map reappear in the output (sofa, window, lamp at the same
  place).
- Detail claims: a 100 percent crop of source and output, and a Laplacian variance of the two (PIL
  and numpy; a ratio under 1 means no sharpness gain), only when the brief depends on sharpness.

## What you can control and keep consistent

- **Control maps** (`controlImage` with `controlnetConditioningScale`): an edge, depth or pose map
  holds a layout or a pose across new scenes (see "Set strength and control scale by the job").
- **Trained LoRAs** (`loras` with `lorasScale`, or `modelId`; up to 6): hold a trained style or
  character across a series, trigger word first.
- **Redraw strength** (`image` plus `strength`): how much of a start image survives, from the same
  picture to a new one on its layout.
- **Size and seed** (`width`, `height`, `seed`): repeat a result on the same member at the same size
  and settings.

## Common mistakes

- Passing the photo as `controlImage`: the field expects an edge, depth, or pose map.
- Passing `controlImage` or `loras` as a bare value: it is ignored without an error.
- Sending `image` and `controlImage` together on Turbo: the schema excludes it and `dry_run` does
  not catch it.
- Sending a control map to the base member: noise came back at authoring time. Pass it the Turbo
  output as `image` instead.
- Running a light pass at the default `strength`: the picture is redrawn. Set 0.2 to 0.3.
- Expecting a low-`strength` pass to add skin or fabric detail: it keeps the layout and can shift
  small details.
- Asking for "turn the cat into a dog" on a start image: there is no instruction field. The prompt
  describes the whole target picture.
- Trusting in-image text, counts, or fine structures (strings, mosaics, keycaps): inspect every
  output and regenerate.
