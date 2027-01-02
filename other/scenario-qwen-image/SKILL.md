---
name: scenario-qwen-image
description: "Use when generating or editing images with Alibaba's Qwen image models on Scenario via MCP: text-to-image, edit by instruction, combine up to 10 numbered reference images, transparent cutouts, remove, add, recolor, relight, restyle, in-image text, character sheets, a camera angle set by numbers, splitting a flat image into layers, or edits with a trained LoRA and a seed. Keywords: Qwen Image 3.5, 3.0, 3.0 Pro, Qwen Edit 2511, Multiangle, Qwen Image Layered, Alibaba, txt2img, img2img."
license: MIT
---

# Scenario Qwen Image

## Overview

Qwen is Alibaba's image family on Scenario. Four lines are in use, and each does a different job:

- Qwen Image generates from a prompt and edits or combines reference images: up to 10 on 3.5, up to
  three on 3.0 and 3.0 Pro.
- Qwen Edit only edits. It takes one or several images, trained LoRAs, a seed, steps, and guidance.
- Qwen Edit Multiangle re-renders one image from a camera position given as numbers. It has no
  prompt.
- Qwen Image Layered splits one flat image into separate layers. It generates and edits nothing.

No member documents a mask. A local edit is steered by the wording of the prompt or by a mark drawn
on the image before upload. Treat `model_schema_get` as the contract: field names differ between the
lines and between Qwen Image versions.

Connection and the core loop: see the `scenario` skill. Model-agnostic image work: the
`scenario-image` skill. Views that must agree in shape: the `scenario-orbit-views` skill. If a
sibling skill named here is missing from your available skills, load it with `skill_get` (Scenario
MCP) or ask the user to install it (https://github.com/scenario-labs/skills#install); unattended,
proceed from tool schemas and flag the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Members and limits, read from the schemas at authoring time (3.5 has its own section below):

| Contract    | Qwen Image 3.0 and 3.0 Pro                    | Qwen Edit                                    | Multiangle                          | Layered                  |
| ----------- | --------------------------------------------- | -------------------------------------------- | ----------------------------------- | ------------------------ |
| Text field  | `prompt`, 2500 chars, English or Chinese      | `prompt`, 2048 chars                         | none                                | `description`, a caption |
| Image input | `images`, optional, 1 to 3, 20 MB each        | `referenceImages`, required, no cap set      | `images`, exactly one               | `image`, one file        |
| Sizing      | `size`, 12 presets                            | `width`, `height`, 128 to 2048, step 16      | no field                            | no field                 |
| Outputs     | `numOutputs` 1 to 6                           | 1 to 4                                       | 1 to 4                              | `numLayers` 2 to 8       |
| Seed        | no                                            | yes                                          | yes                                 | yes                      |
| Speed dial  | none                                          | `goFast`, `numInferenceSteps`                | `acceleration`, `numInferenceSteps` | `goFast`, on by default  |
| Own fields  | `negativePrompt`, `promptExtend` and its mode | `modelId`, `loras`, `lorasScale`, `guidance` | angles, `zoom`, `loraScale`         | none                     |

The input combination picks the job:

| Job                                    | Member and inputs                                                |
| -------------------------------------- | ---------------------------------------------------------------- |
| Generate                               | Qwen Image, `prompt` alone                                       |
| Edit by instruction                    | Qwen Image `images` or Qwen Edit `referenceImages`, source first |
| Combine, swap, dress, insert           | the same fields with 2 or more images, each named by its order   |
| Several changes to one picture         | Qwen Image 3.5, every change in one prompt                       |
| Combine four to ten references         | Qwen Image 3.5                                                   |
| Transparent cutout, sprite, icon       | Qwen Image 3.5, `background: "transparent"`                      |
| Edit at a marked spot                  | the source with a red circle or box drawn on it before upload    |
| Restyle, relight, recolor, change text | one source plus the instruction and a keep sentence              |
| Character sheet, new pose, new view    | the character as image 1, a pose image as image 2 when needed    |
| Camera by numbers                      | Multiangle: `horizontalAngle`, `verticalAngle`, `zoom`           |
| Split into layers                      | Layered: `image`, `description`, `numLayers`                     |
| Edit with a trained LoRA               | Qwen Edit only                                                   |
| Repeatable take from a fixed seed      | Qwen Image 3.5 or Qwen Edit, `seed`                              |

Start on Qwen Image 3.5: in side-by-side tests on text, a portrait, and editing, one image per
prompt, it did as well as or better than 3.0 and 3.0 Pro. Those two share one schema, which does not
state what Pro adds. When the output matters and the budget or count covers it, run two versions on
the same input. Qwen Edit requires an image.

| Replaced member                | Use instead        |
| ------------------------------ | ------------------ |
| Qwen Image, Qwen Image 2512    | current Qwen Image |
| Qwen Edit Plus, Qwen Edit 2509 | current Qwen Edit  |
| Qwen Edit Multi-Angle          | current Multiangle |

## Qwen Image 3.5

Fields read from the schema at authoring time:

- **Limits**: `prompt` up to 5000 characters, `images` 1 to 10, `numOutputs` 1 to 6.
- **Several edits**: put every change in one prompt, run on the original. Many edits in a row wear
  down untouched areas, even with Consistent Edit: textured walls and hair start to look
  oversharpened. For a further change, extend the list and rerun from the original.
- **`consistentEdit`**: off by default. `true` keeps what the prompt does not mention. It excludes a
  transparent background.
- **`background`**: `transparent` returns a PNG cutout for sprites, icons, and stickers, clean in
  testing. The default is `auto`.
- **`size`**: the 3.0 presets plus `auto`, which keeps the reference's shape and is priced as 2K.
  The default is `1024*1024`.
- **`promptExtendMode`**: `agent` by default, `direct` on 3.0. Set it when moving a 3.0 call.
- **`thinking`**: on by default, used only with `promptExtend`. Off is faster, at the same price.
- **`seed`**: with the same settings, gives a similar image again.
- **No negative prompt**: write exclusions in `prompt`.
- **Price**: `images`, `size`, and `numOutputs` carry `cost_impact`. `dry_run=true` after touching
  any of them.

Check gaze, exact counts, front and back views, and long made-up words. How to prompt around each:
[references/qwen-image-3-5.md](references/qwen-image-3-5.md).

## Settings ladder

On any Qwen Image version, draft at a 1K size, then finish at the matching 2K size.

- A 2K run is a new take, not a larger copy of a draft. Settle the prompt at 1K with 2 to 4 takes,
  then choose among 2K takes.
- `size` presets, 1K: `1024*1024`, `1344*768`, `1152*864`, `1216*832`, and their portrait twins. 2K:
  `2048*2048`, `2688*1536`, `2368*1728`, and twins. The 3:2 pair has no 2K twin. `2368*1728` is 1.37
  to 1: crop it to 2304 by 1728 for a true 4:3.
- On 3.0 Pro, `size` carries `cost_impact`: up to about 1.5 MP bills as 1K, larger as 2K. On 3.0 it
  does not. `images` and `numOutputs` carry it on both.
- Raise the size first when hands, faces, held objects, or small text fail.

`promptExtend` is on by default and rewrites the prompt. Leave it on for a short prompt. Turn it off
when your wording must be used as written: quoted copy, a keep list, numbered image roles. On 3.0
and 3.0 Pro, mode `agent` works for text to image only. A rewrite can add a defect: rerun, or use
your own prompt.

On Qwen Edit, `referenceImages`, `numOutputs`, `numInferenceSteps`, and `goFast` carry
`cost_impact`. Explore with `goFast: true` (8 steps), finish with `goFast: false` at the default
steps and guidance. Fix `seed` and change one thing when comparing. After a miss, change the seed
first, then the wording. There is no negative prompt: write exclusions as "no ..." phrases.

## Prompting and references

Practitioners report the patterns below (untested on Scenario at authoring time: check the first
output). Lines naming 3.5 come from testing.

Edits:

- Name every image by its order and say what it supplies: "Replace the coffee server in image 1 with
  the bag from image 2." The order of the array is the order the model sees.
- Image 1 is the edit target and sets the framing. The others are sources. On Qwen Image, set `size`
  to the preset closest to image 1: the square default cropped a portrait subject on an earlier
  version.
- End with a lock sentence that lists what stays: "Keep her face, hair, and pose the same. Keep
  everything else unchanged."
- On members other than 3.5, make one change per run. Chain large changes by passing the output back
  as image 1.
- Give one role per reference and name every swap: "In image 1, the top must come from image 3. The
  shorts and shoes must come from image 2." A vague "dress her in these" returned the reference's
  boots.
- Removal or insert: name the object and its place, and say how the area is rebuilt: "Remove the
  wristwatch from the left wrist in image 1. Rebuild the skin and sleeve naturally."
- Text: state the words and their carrier, "HAPPY BIRTHDAY is written on the banner". Short words
  hold. On 3.5, short flat text came out exact in testing, Japanese and Chinese included. On the
  other members, long copy, logos, and non-English words garble.
- State the scale between references, then check it. It is not inferred, and can still run large.

Read [references/edit-patterns.md](references/edit-patterns.md) before a Multiangle or Layered run,
and for marks drawn in place of a mask, a larger canvas, character sheets, or new poses.

Generation: write long, explicit sentences, each element stated once, in this order: subject,
composition, environment, lighting, details, output. Put exclusions in the prompt as "no ..."
phrases, or on 3.0 in `negativePrompt`, capped at 500 characters.

## When to pick this family, when to look elsewhere

Pick it for instruction edits and multi-image combines with numbered roles, for edits that need a
trained LoRA or a seed, for transparent cutouts, for a camera move given in degrees, and for a layer
split.

Two jobs have both lanes inside the family. A camera change goes to Multiangle (numbers, same image,
no other change) or to an instruction edit (a new view plus other changes). A layer split goes to
Layered; isolating one element goes to an instruction edit on a plain background, or on 3.5 with a
transparent one.

Hard limits that send the job elsewhere, through `recommend` unless a skill above covers it:

- a region that must stay pixel-identical, or a mask-driven inpaint;
- a size the Qwen Image schema does not offer, or above 2048 pixels a side on Qwen Edit;
- upscaling without redrawing (`scenario-image-editing`), a cutout that must keep the source's own
  pixels, or vector output;
- views that must agree in shape for 3D work;
- long copy that must be letter-perfect (legal lines, price lists), and real logos.

Decide live: call `recommend` with `capability` (`txt2img` or `img2img`) and the user's own words.
It orders the purpose-built tools and the general-purpose models on measured data. When two
candidates are close and the output matters, run one same-input test at the cheapest settings.
Unattended, only inside the task's budget or count; otherwise report both prices.

## Worked example: swap a product from a second image

1. `recommend` with `capability="img2img"` and the user's request; follow its `next_step`, and stop
   on `no_match`. To run this family, `search` with `target="models"`, `query="qwen image"`,
   `public=true`, and read the names. Take the version the user chose, else Qwen Image 3.5,
   `model_alibaba-qwen-image-3-5` (a live hit at authoring time: re-discover each session).
2. `model_schema_get` on the chosen id: the reference field and its cap, the sizes, the defaults.
3. `upload_asset` the scene (4:3) and the product photo (see the `scenario` skill).
4. `model_run` on the chosen id with `dry_run=true` and
   `parameters={"prompt": "Replace the kettle on the counter in image 1 with the teapot from image 2. Keep the teapot's shape, color, and pattern exactly as in image 2, at the size of the kettle. Match the light and shadows of image 1. Keep the counter, the window, the other objects, and the camera unchanged. No extra objects, no added text, no logo.", "images": ["asset_scene", "asset_product"], "consistentEdit": true, "size": "1152*864", "promptExtend": false, "numOutputs": 2}`.
   On 3.0 or 3.0 Pro, drop `consistentEdit` and rely on the keep list in the prompt. Read
   `creativeUnitsCost`. Unattended, run only inside a budget or count the task states; otherwise
   report the price and stop.
5. Run it with `wait=false`, then `jobs_wait` on the job id, re-called with `pending_job_ids` on
   timeout. Never send a second `model_run` for the same take.
6. `asset_display` the takes next to both sources. Check the product's pattern, its scale, and the
   objects that had to stay.
7. If a neighbor moved, name it in the lock sentence and rerun. If the product drifted, say what to
   take from image 2 and nothing else.
8. Final: the same parameters and the original assets at the matching 2K size (`2368*1728`), one
   output, `dry_run=true` first, under the same unattended rule. Run it and `jobs_wait` as in
   step 5.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- Read width and height with `asset_get` against the `size` asked and against the source.
- Edit: put the result next to the source. The new object sits where the old one was and the rest is
  unchanged; for a drawn-mark edit the mark is gone too.
- Read printed text back at full size, only when text was asked.

## What you can control and keep consistent

- **Reference images by order** (Qwen Image, Qwen Edit): image 1 is the target, the others are named
  sources.
- **Trained LoRAs** (Qwen Edit `loras`, `lorasScale`): up to 6 trained styles or characters at a set
  strength.
- **A fixed seed** (Qwen Image 3.5, Qwen Edit): comparisons when one thing changes.
- **Protected areas or a cutout** (Qwen Image 3.5): `consistentEdit` or a transparent `background`.
- **Camera by numbers** (Multiangle): the same image from a stated angle, repeatable across a set.
- **Exclusions and literal wording** (Qwen Image): "no ..." phrases, `promptExtend` off.
- **Layer split** (Layered): 2 to 8 layers, steered by a caption.

## Common mistakes

- Sending `referenceImages` to Qwen Image or `images` to Qwen Edit, or one image as a bare value:
  read the schema and pass an array. Layered is the exception, with a single `image`.
- Carrying `loras`, `goFast`, or `width` to Qwen Image, `negativePrompt` to 3.5 or Qwen Edit, or
  `size` to Qwen Edit: the fields do not exist there.
- Describing only the change: the whole image is regenerated, so subjects shift and colors move. Add
  the lock sentence. For pixel-exact areas, paste the edited region back over the original.
- Stacking references on 3.0 or Qwen Edit: faces blend, a person appears twice. Use fewer and chain
  the edits, or move to 3.5.
- Passing a reference with extras in it: mannequin hands or the style image's background carry over.
  Say "only the dress, ignore the mannequin", or "the drawing style only".
- Finishing on `goFast`: texture drops and takes converge. Use full steps for the final.
