---
name: scenario-flux-image
description: "Use when generating or editing images with FLUX models on Scenario via MCP: text-to-image, instruction edits that keep the rest of the picture, combining up to 10 numbered reference images, placing objects with bounding boxes, FLUX LoRAs, web-researched subjects, restyle, text replacement, choosing between members, or replacing a deprecated FLUX member. Keywords: FLUX 3.1 Image, FLUX.3, FLUX.2 Dev, Klein, Kontext, FLUX.1 Fill, Schnell, Black Forest Labs, img2img, layout."
license: MIT
---

# Scenario FLUX Image

## Overview

FLUX image members on Scenario split by input. Together they generate from text, edit by
instruction, combine references, place objects by coordinates, and run trained LoRAs. The field you
fill decides the job, and each field exists on some members only. Discover members with `search` and
treat `model_schema_get` as the contract.

Not covered here: FLUX video members (discover them with `recommend`), LoRA training, and upscaling.

Connection and the core loop: see the `scenario` skill in this repo; model-agnostic image work: the
`scenario-image` skill. If a sibling skill named here is missing from your available skills, load it
with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs by the input that triggers them (member names and caps at authoring time):

| Job                             | Input that triggers it                     | Members                             |
| ------------------------------- | ------------------------------------------ | ----------------------------------- |
| Generate from text              | `prompt` alone                             | all but the 3.1 Edit pair           |
| Generate with a set layout      | `boundingBoxes`                            | 3.1 Image, 3.1 Image Fast           |
| Edit by instruction             | `referenceImages` plus the change          | all but the 3.1 Image pair          |
| Combine or restage references   | several `referenceImages`, named by number | all but the 3.1 Image pair          |
| Add an object at a set position | `referenceImages` plus `boundingBoxes`     | 3.1 Image Edit, 3.1 Image Fast Edit |
| Apply a trained LoRA            | `loras` or `modelId`                       | FLUX.2 Dev, Klein                   |
| Research the subject on the web | `webSearch`                                | FLUX.3 Image                        |

Member contracts:

| Members                        | References        | Sizing                                  | Per run                        |
| ------------------------------ | ----------------- | --------------------------------------- | ------------------------------ |
| 3.1 Image, 3.1 Image Fast      | none              | `aspectRatio`, `resolution` 1k, 2k, 4k  | 1 output, no seed              |
| 3.1 Image Edit, Fast Edit      | 1 to 10, required | same; `auto` follows image 1            | 1 output, no seed              |
| FLUX.3 Image (previous)        | 0 to 10           | adds 768sq, 1.5k, and 9:21              | 1 output, no seed              |
| FLUX.2 Dev                     | 0 to 5            | `width`, `height`, 128 to 2048, step 16 | up to 4, seed, steps, guidance |
| FLUX.2 Klein 4B, 9B, and Bases | 0 to 5            | same                                    | same                           |

- No member takes a mask, a control image, or a negative prompt, and none has a transparent
  background setting.
- Prompts reach 10,000 characters on the 3.x members and 2,048 on FLUX.2.
- `referenceImages` is one field for the image to edit and for the images to draw from. The prompt
  decides which is which.
- Each reference needs 256 px per side on the 3.x members. The 3.1 Edit pair scales down images
  above 4 megapixels. FLUX.3 Image accepts at most 16 megapixels.
- A LoRA host takes up to 6 `loras`, with one `lorasScale` value (0 to 2) for each.
- LoRA types do not cross lines. Each host lists its accepted `model_types` in the schema: FLUX.2
  Dev LoRAs on FLUX.2 Dev, Klein LoRAs per size (4B or 9B, shared by a distilled member and its
  Base).

## Pick the member, then climb from draft to final

Start new work on the 3.1 members: the Image pair for text, the Edit pair when a picture goes in.
Leave them only for an input they lack:

- **A seed, steps, several outputs per run, or pixel sizing**: FLUX.2 Dev or Klein.
- **A trained LoRA**: the host whose `model_types` list its type.
- **Web research before generating**: FLUX.3 Image.

The ladder, cheapest first:

1. Explore on the Fast member at `resolution: "1k"`. On the 3.x members one run is one image, and a
   rerun is the only way to get another take.
2. Move the approved prompt to the standard member, at 2k when faces or hands are small in frame.
3. Go to 4k only for the keeper: `resolution` is a cost input, and the FLUX.3 schema says 4K can
   take several minutes.
4. On the LoRA hosts, draft on a distilled Klein member (4 steps by default), then run the approved
   prompt on its Base (28 steps by default) with the same LoRA.

`dry_run` the exact payload at every rung: tier, steps, and output count move the price.

## Prompt the edit and name every reference

The prompt guidance in this section and the next comes from practitioner reports on this family. It
was not yet run on Scenario at authoring time: check the first output before a batch.

- Write the change, then what must stay, in one sentence: "Change the steel facade to concrete while
  maintaining the same building and photo style." Anything unlisted is open to change.
- Open with an action verb (change, replace, remove, add) and describe the change, not the finished
  picture.
- Give each image one job by its number: "the man from image 1, on the beach from image 2, wearing
  the jacket from image 3." Numbers follow the order of the array.
- Restrict a reference when it could leak: "use image 2 only as a clothing reference."
- Replace text with both strings in quotes, then "while maintaining the same font style."
- Restyle by the medium's visible traits ("pencil sketch with graphite lines, cross hatching,
  visible paper texture"), not its label alone. Then lock composition, pose, and facial features.
- For a background swap, lock position, scale, pose, camera angle, and framing in words.
- For text in a generated image, quote every word and state where each line sits.
- Short prompts underperform on the 3.x members. Expand them with `enablePromptExpansion` on the 3.1
  members or `prompt_spark` on any member.
- Chain edits one change per run, passing each output back as the input. If an element starts to
  move, name it in the keep clause.

## Boxes place, they do not confine

`boundingBoxes` takes up to 32 boxes. Each has a `description` (500 characters), four edges (`xMin`,
`yMin`, `xMax`, `yMax`) as 0 to 1 fractions from the top-left, and an optional `label`. The prompt
calls a box by `<label>`.

- On the Image pair a box places one object of the picture. On the Edit pair a box adds one new
  object to the picture.
- A box is guidance, not a mask. Nothing in the schema protects the pixels outside it, so keep the
  preservation clause.
- Leave `enablePromptExpansion` off (its default) when boxes or numbered images carry the layout.
  Practitioners report the rewritten prompt dropping box and reference names.

## When to pick this family, when to look elsewhere

Run `recommend` with `txt2img` or `img2img` and the user's own words before committing. A member too
new to be measured is missing from its answer, not judged weak. When two picks are close and the
output matters, run one same-input test. Unattended, only inside the task's budget or count;
otherwise report both prices.

Hard limits that send the request elsewhere (run `recommend` with the capability named):

- An edit confined to a mask, or an outpaint: `img2img`. `scenario-gpt-image` covers one masked
  route.
- A generation that follows a pose, depth, or edge map: `img2img`, with the control map named in the
  prompt.
- A transparent background or alpha output: `img2img` for a cutout, `txt2img` for native alpha.
- An edit that must return every untouched pixel identical: composite the edit back over the source.
- A file larger than 4k on the 3.x members or 2048 px per side on FLUX.2: upscale afterwards
  (`img2img`).
- Seamless tiles, exact object counts, and four-view turnarounds failed or slipped on a previous
  member at authoring time. Test on a current member before a batch relies on them.

## Worked example: add an object at a set position

A room photo needs a floor lamp at the left wall, with everything else kept.

1. `recommend` with `capability="img2img"` and the user's request as `prompt`. Continue here when a
   FLUX member is among the picks or the user asked for FLUX. Stop and report on `no_match`.
2. `model_schema_get` on the Fast Edit member, e.g. `model_bfl-flux-3-1-image-fast-editing` (a live
   hit at authoring time: re-discover each session with `search`). Confirm `boundingBoxes`, the
   `referenceImages` bounds, and the `resolution` values.
3. `upload_asset` the room photo (see the `scenario` skill) for its asset id.
4. `model_run` with `dry_run=true` and
   `parameters={"prompt": "Add <lamp> to image 1, lit, casting a warm pool of light on the floor. Keep the room, the furniture, the camera angle, the framing and the daylight exactly as in image 1.", "referenceImages": ["asset_x"], "boundingBoxes": [{"label": "lamp", "description": "a tall brass floor lamp with a cream linen shade", "xMin": 0.05, "yMin": 0.2, "xMax": 0.25, "yMax": 0.95}], "resolution": "1k"}`.
   Unattended, run only inside a budget or count the task states. Otherwise report the price and
   stop.
5. Run the same call with `wait=false`, then `jobs_wait` on the job id. On timeout, call it again
   with `pending_job_ids`, never a second `model_run`.
6. `asset_display` the result beside the source. Check the lamp sits in the box, then check the
   sofa, the windows, and the framing.
7. If the room moved, rerun once: these members have no seed, so a rerun is a new take. If it moves
   again, name the drifting element in the keep clause.
8. `model_schema_get` on the standard Edit member, then send it the approved payload at
   `resolution: "2k"`, with `dry_run` first and the same budget rule. Run it and `jobs_wait` as in
   step 5, then `asset_download` the final.

## Replaced members

The catalog tags these as deprecated:

| Old member in a request                       | Use instead                                   |
| --------------------------------------------- | --------------------------------------------- |
| FLUX.1 Dev, Schnell, Krea Dev, 1.1 Pro, Ultra | 3.1 Image                                     |
| FLUX 2 Pro, FLUX 2 Max                        | 3.1 Image, or 3.1 Image Edit when editing     |
| Kontext, FLUX 2 Flex, FLUX 2 Turbo Edit       | 3.1 Image Edit                                |
| FLUX.1 Pro Fill                               | 3.1 Image Edit, which has no mask: see limits |

One exception: a LoRA trained on an old base still runs on that base, such as a FLUX.1 LoRA on
FLUX.1 Dev or a Kontext LoRA on Kontext. `model_schema_get` on the LoRA returns `run_with`, the base
member and the wiring to send. Its own id cannot be passed to `model_run`.

## Check the result

Use what the job already returns, then one local look at the file.

- Read width and height with `asset_get`. The output follows the ratio and the size tier (1248x832
  and 1360x768 came back at `1k` at authoring time), so a size is a request.
- Numbered references: check that each appears in the result and that a held object is in the hand
  named.
- Box edit: look inside the box for the object asked, and outside it for the layout kept. Tone
  outside can drift (one room came back slightly warmer at authoring time).

## What you can control and keep consistent

- **Numbered references** (`referenceImages`: up to 10 on the 3.1 Edit pair and FLUX.3 Image, 5 on
  FLUX.2 Dev and Klein): one job per image carries a character, product or place into each scene.
- **Bounding boxes** (`boundingBoxes`, 3.1 members): up to 32 objects at set positions repeat a
  layout; guidance, not a mask.
- **Trained LoRAs** (`loras`, `lorasScale` or `modelId`, on the hosts listed above): hold a trained
  look or character across a series.
- **Seed** (`seed`, FLUX.2 Dev and Klein only): the same payload gives a reproducible result.
- **Keep clause** (in the prompt, every edit member): the only hold on what must not change.

## Common mistakes

- **Sending an edit without its image**: on the members where `referenceImages` is optional, the run
  silently becomes text to image. Check the array before judging the result.
- **Passing one reference as a bare string**: the field is an array even for one image, and a bare
  value is ignored.
- **Treating a box as a mask**: pixels outside can change.
- **Carrying fields across members**: `seed`, `numOutputs`, `width`, and `height` do not exist on
  the 3.x members. `resolution`, `boundingBoxes`, and `webSearch` do not exist on FLUX.2, and
  `webSearch` is on FLUX.3 Image only.
- **Running a LoRA on the wrong host**: the type must appear in that member's `model_types`.
- **Dropping the keep list**: an unlisted accessory disappeared in a new pose on a previous member.
  List accessories, face, hair, and background by name.
- **Asking for a grid on the wrong canvas**: spell out rows, columns, and order, and pick an
  `aspectRatio` that fits the grid.
- **Expecting a new camera angle or a turnaround from one image**: side and back views drift.
  Reword, rerun, or supply a posed reference.
- **Rewriting before rerunning**: multi-reference results swing from run to run. Rerun first.
- **Going straight to 4k**: an edit at the top tier was reported to alter untouched areas. Approve
  one tier lower first.
