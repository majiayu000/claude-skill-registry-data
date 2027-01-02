---
name: scenario-bria
description: "Use when generating or editing images with Bria models on Scenario via MCP: text-to-image that returns a structured prompt for repeatable series, reproducing or refining an earlier result, style presets, instruction or masked edits of one image, combining two to four images, background removal to a transparent PNG, or a faithful upscale that keeps alpha. Keywords: Bria FIBO 2.0, FIBO Edit, RMBG 3.0, Upscale Exact, structured prompt, seed, mask, inpaint, cutout, txt2img, img2img."
license: MIT
---

# Scenario Bria

## Overview

Bria's family on Scenario holds two generative members and two tools. FIBO generates from text or
from one inspiring image and returns a structured prompt with each result. FIBO Edit changes one
image by instruction or under a mask, or combines up to four. RMBG cuts a subject out onto
transparency. Upscale Exact enlarges an image and carries its alpha channel through. A seed plus the
returned structured description reproduces a FIBO result. Discover members with `search` and treat
`model_schema_get` as the contract.

Connection and the core loop: see the `scenario` skill in this repo; model-agnostic image work: the
`scenario-image` skill; other upscalers, grades, and finishing tools: the `scenario-image-editing`
skill. If a sibling skill named here is missing from your available skills, load it with `skill_get`
(Scenario MCP) or ask the user to install it (https://github.com/scenario-labs/skills#install);
unattended, proceed from tool schemas and flag the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Members and limits at authoring time (names from the live schema):

| Job                           | Member        | Inputs that trigger it                                     |
| ----------------------------- | ------------- | ---------------------------------------------------------- |
| Image from text               | FIBO          | `prompt`, optional `style`                                 |
| Image inspired by one image   | FIBO          | `referenceImages` with one image, `prompt` optional        |
| Reproduce an earlier result   | FIBO          | `structuredPrompt` + that result's `seed`, no `prompt`     |
| Refine an earlier result      | FIBO          | `structuredPrompt` + a `prompt` describing the change      |
| Edit one image by instruction | FIBO Edit     | `referenceImages` with one image + `prompt`                |
| Edit inside a mask            | FIBO Edit     | one image + `mask` + `prompt`                              |
| Edit or combine 2 to 4 images | FIBO Edit     | `referenceImages` with 2 to 4 images, named in the prompt  |
| Repeat an earlier edit        | FIBO Edit     | same images + `structuredInstruction` + that edit's `seed` |
| Remove the background         | RMBG          | `image`                                                    |
| Upscale, transparency kept    | Upscale Exact | `image` + `upscaleFactor`                                  |

- Prompts run up to 2,048 characters and structured fields up to 30,000.
- Images run up to 10 MB each on FIBO, FIBO Edit, and RMBG. Upscale Exact states no file size limit.
- Every run returns one output. No member takes a negative prompt, and the two tools take no prompt.
- An old request for Bria Remove Background goes to RMBG.

## The generator: three modes that exclude each other

FIBO runs in one of three modes, and the schema states they cannot be combined:

1. **Prompt alone**, with an optional `style`: `kodak_film`, `hard_flash`, `hazy_dreamy` or
   `rough_realism`. A style applies with a prompt alone and at `1MP` only.
2. **One reference image** to inspire the result, with or without a prompt. No `structuredPrompt`,
   no `style`. The schema names no role for the image, so check on one run what the output keeps.
3. **A structured prompt** from a previous result. With that result's `seed` and no prompt it
   reproduces the image. With a new `prompt` it refines it, and the image itself is not sent back.
   No reference image, no `style`.

A refine redraws the subject. At authoring time a one-line recolor with the same seed kept the wall,
light and framing but lost a figurine's railing, redrew its roof, and gave a dull blue for "cobalt
blue". The same request to FIBO Edit, with the picture in `referenceImages`, kept the shape and
landed the color. When only one attribute may change, use FIBO Edit. If you do refine, name the
parts to keep: one run that listed the railing, roof, windows and door moved only a few railing
posts and window panes, but another also redrew the lantern room and moved the shelf.

`dry_run` does not check the mode rules: it priced `21:9` with `4MP` and a `style` without an error.

One of `prompt`, `referenceImages` or `structuredPrompt` must be set.

Sizing is `aspectRatio` (21 values, default `1:1`) and `resolution`, a cost input that `dry_run`
priced the same at both values at authoring time:

- `1MP` (default) gives about one megapixel at every ratio: 1024 by 1024, or 1408 by 792 at 16:9.
- `4MP` sets the longer side to 2048 px. Only `1:1` reaches four megapixels; 16:9 gives 2048
  by 1152.
- Twelve ratios exist at `1MP` only: 16:10, 10:16, 2:1, 1:2, 21:9, 9:21, 3:1, 1:3, 4:1, 1:4, 5:1,
  1:5.

For a series, set `seed` yourself on the first run and store the structured prompt with the asset.
Each later image is then a refine close to a known base instead of a fresh draw.

## The editor: one image, a mask, or several

FIBO Edit always needs at least one image in `referenceImages`, an array even for one. Its modes:

- **One image and a prompt.** The source shape is kept; a fixed `aspectRatio` has no effect here.
- **One image, a mask and a prompt.** White marks the region to edit, black the region to keep. The
  mask is resized to the image. It works with a single image only.
- **Two to four images.** Refer to them as image 1, image 2 in the prompt. `aspectRatio: "auto"`
  keeps the first image's shape; a fixed ratio applies in this mode only. The schema gives the later
  images no role, so state each role in the prompt.
- **Repeat.** Send the same images with the `structuredInstruction` the earlier edit returned and
  its `seed`, in place of a prompt. The schema states reproduction only. Adding a prompt to refine
  an edit is not stated: test it before relying on it.

The editor has no resolution setting and no transparency setting.

## The two tools

RMBG takes one `image` and returns the subject on transparency. Its only switch is `preserveAlpha`:
true (default) keeps partial transparency the file already has, false recomputes the whole alpha
channel. There is no prompt to choose the subject, no color fill and no shadow.

Upscale Exact takes one `image` with each side at least 256 px and an `upscaleFactor` from 1 to 4 in
steps of 0.1 (default 2). The result is capped at 70 megapixels. `preserveAlpha` (default true)
resizes existing transparency with the image; the member does not create transparency. It takes a
`seed`. Cost rises in steps with the output size: `dry_run` the exact factor.

The members chain: generate, cut out, then upscale with alpha kept. Keep PNG through every hop.

## When to look elsewhere

Hard limits that send the job elsewhere:

- more than one reference on the generator, or more than four images on the editor;
- several candidates in one run;
- generated output above 2048 px on the long side, or an upscale past factor 4;
- an upscale that should invent detail from a prompt;
- a cutout with a chosen subject, a color fill or a shadow;
- in-image text set in a given font: the schema offers no control for it.

Run `recommend` with capability `txt2img` or `img2img` and the user's own words. When two picks are
close and the output matters, run one same-input test. Unattended, only inside the task's budget or
count; otherwise report both prices.

## Worked example: a base image, then two controlled variants

1. `search` with `target="models"`, `query="bria"`, `public=true`. Keep the generator hit, e.g.
   `model_bria-fibo-2` (a live hit at authoring time: re-discover each session). No hit: stop and
   report.
2. `model_schema_get` on it: confirm the mode rules, the ratio list and the `4MP` note.
3. `model_run` with `dry_run=true` and
   `parameters={"prompt": "A ceramic pour-over coffee set on a pale oak counter, soft window light from the left, shallow depth of field, editorial product photograph.", "aspectRatio": "4:5", "resolution": "1MP", "seed": 4120}`.
   Read the cost. Unattended, run only inside a budget or count the task states; otherwise report
   the price and stop. Then run it with `wait=false`.
4. `jobs_wait` on the returned job id, re-called with `pending_job_ids` on timeout, never a second
   `model_run`. `asset_display` the result.
5. Read the structured prompt with `job_get` and `verbose=true`. At authoring time it sat in
   `metadata.output.structured_prompt` (a JSON string), and `model_run`, `jobs_wait` and `asset_get`
   did not return it. Store it next to the asset id.
6. Variant: `model_run` with `dry_run=true`, then `wait=false` and `jobs_wait` as above, with
   `parameters={"structuredPrompt": "<the JSON from step 5, unchanged>", "prompt": "Change the counter to dark walnut. Keep everything else.", "aspectRatio": "4:5", "resolution": "1MP", "seed": 4120}`.
   No `style` and no `referenceImages` in this mode. Compare the subject's shape with the first
   result: if it drifted, send the approved picture to FIBO Edit instead.
7. Final size: repeat the approved payload with `resolution: "4MP"` after a new `dry_run`, under the
   same budget rule. 4:5 is available at `4MP`.

## Check the result

Use what the job already returns, then one local look at the file.

- Read width and height with `asset_get`: a fixed 16:9 edit came back 1408x792 at authoring time.
- Edit with two images: look for the first image's scene kept and the object from the second in
  place.
- Reproducing a result to test it costs a second generation: do it only when the brief depends on
  reproducibility.

## What you can control and keep consistent

- **Structured prompt and seed** (`structuredPrompt`, `seed` on FIBO): reproduce a result, or refine
  it by one change, so an editorial series stays close to one base. For the same object unchanged,
  use FIBO Edit.
- **One inspiring image** (`referenceImages` on FIBO): one picture steers the result; no role is
  stated, so check what it keeps on one run.
- **Mask** (`mask` on FIBO Edit): limit an edit to the white region of a single image, the rest held
  as is.
- **Images by number** (`referenceImages` on FIBO Edit, 2 to 4): combine images, each given its role
  as image 1, image 2 in the prompt; `structuredInstruction` plus `seed` repeats an edit.
- **Preserve alpha** (`preserveAlpha` on RMBG and Upscale Exact): keep or recompute existing partial
  transparency through a cutout then upscale chain.

## Common mistakes

- Mixing modes on the generator: a reference image, a structured prompt and a style exclude each
  other.
- Asking for 21:9 or another wide ratio at `4MP`: those ratios are `1MP` only.
- Sending a mask with two or more images: the mask works with a single image.
- Setting a fixed `aspectRatio` on a one-image edit: the source shape is kept.
- Dropping the seed or editing the structured prompt by hand before a reproduction: send both as
  returned.
- Expecting the upscaler to add transparency: it only carries what the file has.
