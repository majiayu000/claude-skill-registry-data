---
name: scenario-phota
description: "Use when generating, editing or enhancing photos with Phota models on Scenario via MCP: photoreal photos of people from text, instruction edits of a photo such as outfit, background or lighting changes with up to ten images, a no-setting enhancement pass that keeps the person's identity, 1K or 4K output, or several candidates in one run. Keywords: Phota Text to Image, Phota Edit, Phota Enhance, portrait, headshot, photo edit, photo enhance, txt2img, img2img."
license: MIT
---

# Scenario Phota

## Overview

Phota is a photo family on Scenario with three members, one per job. Text to Image makes a photo
from a prompt. Edit changes a photo by instruction and accepts further images next to it. Enhance
improves the quality of a photo of a person and states that it keeps the person's identity. The
contracts are short: a prompt, a resolution, a shape and a number of candidates. Discover members
with `search` and treat `model_schema_get` as the contract.

Connection and the core loop: see the `scenario` skill in this repo; model-agnostic image work: the
`scenario-image` skill. If a sibling skill named here is missing from your available skills, load it
with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Members and limits at authoring time (names from the live schema):

| Job                         | Member        | Inputs that trigger it                           |
| --------------------------- | ------------- | ------------------------------------------------ |
| Photo from text             | Text to Image | `prompt`                                         |
| Edit a photo by instruction | Edit          | `referenceImages` with one image + `prompt`      |
| Edit with further images    | Edit          | `referenceImages` with 2 to 10 images + `prompt` |
| Enhance a photo of a person | Enhance       | `image`                                          |

| Contract      | Text to Image                   | Edit                       | Enhance      |
| ------------- | ------------------------------- | -------------------------- | ------------ |
| Image input   | none                            | `referenceImages`, 1 to 10 | `image`, one |
| `prompt`      | required, 2,048 characters      | required, 2,048 characters | none         |
| `resolution`  | `1K` (default), `4K`            | `1K` (default), `4K`       | none         |
| `aspectRatio` | auto, 16:9, 4:3, 1:1, 3:4, 9:16 | same                       | none         |
| `numOutputs`  | 1 to 4                          | 1 to 4                     | 1 to 4       |

No member takes a seed, a mask or a negative prompt. `numOutputs` and `resolution` carry
`cost_impact`.

## Prompting a photo

The generator's schema asks for four things: the subject, the setting, the lighting and the framing.
Write them as sentences in that order. The member targets photos of people; the schema restricts
nothing, so treat other subjects as untested.

The editor's schema asks what to change and gives outfit, background and lighting as examples. Name
the change and say what stays ("change the jacket to a navy blazer, keep the face, hair, pose and
background").

## The editor: the first image is the source

`referenceImages` is required and is an array even for one image. The first image is the primary
source: it is the photo that gets edited. Up to nine more can follow as references (a garment, a
place, a person). Refer to them by order in the prompt ("dress her in the coat from the second
image").

When a reference is not a photo, the person can take its style, so confirm on one run before a
batch. At authoring time, one run placed a photo of a man in an illustrated bakery given as the
second image. The bakery was kept and the man stayed recognizable (glasses, hair, shirt), but he was
redrawn in the illustration's style. The output was 1365 by 768 with `aspectRatio` on auto.

`aspectRatio: "auto"` lets the member choose. Set a ratio only when the edit should also re-frame.

## Candidates and the resolution ladder

`numOutputs` returns up to four candidates of the same prompt, not four distinct images. Use it to
choose, and run distinct subjects as distinct jobs.

`4K` gives much more detail and costs more than `1K`. There is no seed, so a `4K` rerun of a text
prompt is a new photo, not a larger copy of the `1K` pick. Two routes follow:

- From text: settle the prompt at `1K` with several candidates, then run the settled prompt at `4K`,
  again with candidates, and choose there.
- From a photo: the source carries the content, so repeat the approved edit on the same source at
  `4K`.

`dry_run` both steps: both settings move the cost.

## Enhance

Enhance takes one `image` and nothing else but `numOutputs`. There is no prompt, factor, size, mode
or strength. Several outputs are alternative versions of the same pass. The schema promises better
quality with the person's identity kept and states no output size.

The output size varies and cannot be set. At authoring time, a clean 2048 by 2048 portrait came back
at the same size with only a subtle change (less lens glare, a slightly cleaner background), and a
1200 by 896 edit came back at 2400 by 1792 with sharper hair and fabric. For a larger file or a
visible gain on an already clean photo, call `recommend` with `capability="img2img"` and the user's
words for an upscale. Run Enhance on the result only if the identity pass is wanted. `asset_get` the
output for `width` and `height` and compare with the source. It is meant for photos of people.

## When to pick this family, when to look elsewhere

Pick it for photos of people when a short contract and several candidates per run suit the job, and
for an enhancement pass where identity must hold and no setting should be tuned. Hard limits that
send the job elsewhere:

- a mask or a region-exact edit;
- a seed or any repeatable output;
- a transparent background, or a ratio outside the five listed;
- in-image text: the schema does not state it;
- an upscale to a stated factor or size, or one that follows a prompt;
- illustration and stylized work: the members target photos.

Run `recommend` with capability `txt2img` or `img2img` and the user's own words. When two picks are
close and the output matters, run one same-input test. Unattended, only inside the task's budget or
count; otherwise report both prices.

## Worked example: a headshot, an outfit change, an enhancement

1. `search` with `target="models"`, `query="phota"`, `public=true`. Keep the three hits whose name
   starts with Phota (Text to Image, Edit, Enhance), e.g. `model_phota` for the generator (a live
   hit at authoring time: re-discover each session; the query also returns unrelated members). No
   hit: stop and report.
2. `model_schema_get` on each before its run.
3. `model_run` on the generator with `dry_run=true` and
   `parameters={"prompt": "A woman in her forties with short gray hair, seated at a wooden desk in a bright studio office. Soft daylight from a window on the right. Head and shoulders, eye level, shallow depth of field.", "aspectRatio": "3:4", "resolution": "1K", "numOutputs": 4}`.
   Read the cost. Unattended, run only inside the budget or count the task states; otherwise report
   the price and stop. Then run it with `wait=false`.
4. `jobs_wait` on the returned job id, re-called with `pending_job_ids` on timeout, never a second
   `model_run`. `asset_display` the four candidates and keep one asset id.
5. `model_run` on the editor with
   `parameters={"referenceImages": ["asset_pick"], "prompt": "Change the top to a navy blazer over a white shirt. Keep the face, hair, pose, desk and lighting unchanged.", "resolution": "1K", "numOutputs": 2}`,
   `dry_run=true` first, same budget rule, then `wait=false`, `jobs_wait` and `asset_display`.
6. `model_run` on Enhance with `parameters={"image": "asset_edit", "numOutputs": 1}`, `dry_run=true`
   first, same budget rule, then `wait=false` and `jobs_wait`. `asset_get` the result for its size,
   and compare the face with step 5.

## Check the result

Use what the job already returns, then one local look at the file.

- `asset_get` on source and output: compare `width` and `height` (Enhance may keep or double it).
- Edit: read the output size against the first reference, and check the first image is the one
  edited.
- Look at source and output side by side once for the face; the change on a clean source is subtle.

## What you can control and keep consistent

- **Source and references by order** (`referenceImages`, Edit): the first image is the photo edited,
  the others are called by order in the prompt (a garment, a place, a person); see "The editor: the
  first image is the source".
- **Keep clause** (in `prompt`, Edit): name the change and what stays (face, hair, pose,
  background), so one person holds across outfit or setting changes.
- **Identity pass** (Enhance, `image` only): quality improved with the person's identity kept, no
  setting to tune.
- **Shape and candidates** (`aspectRatio`, `resolution`, `numOutputs`): one ratio across a set, and
  up to four candidates of one prompt to pick from before the `4K` run.

## Common mistakes

- Putting a reference first in `referenceImages`: the first image is the one edited.
- Passing one image as a bare value: `referenceImages` is an array, and a bare value is ignored.
- Sending `referenceImages` to Enhance or `image` to Edit: the field names differ per member.
- Expecting `numOutputs` to return different subjects: it returns candidates of one prompt.
- Running the `1K` pick again at `4K` from text and expecting the same photo: no seed exists.
- Sending a prompt to Enhance: it has none, and no strength or factor either.
- Assuming Enhance returns a given size: one run kept the source size, another doubled each side.
- Asking for 3:2, 2:3 or 21:9: the ratio list stops at 16:9, 4:3, 1:1, 3:4 and 9:16.
