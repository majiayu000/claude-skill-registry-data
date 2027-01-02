---
name: scenario-wan-image
description: "Use when generating or editing images with Alibaba's Wan image models on Scenario via MCP: text-to-image, instruction edits of an input image, style transfer, multi-reference generation from up to 9 images, a consistent image set from one prompt, quoted in-image text, 4K text-to-image on the Pro member, first frames and reference stills for Wan video, or choosing standard against Pro. Keywords: Wan 2.7 Image, Wan 2.7 Image Pro, Alibaba, image set mode, thinking mode, img2img, txt2img."
license: MIT
---

# Scenario Wan Image

## Overview

Wan's image line on Scenario is two members whose schemas differ only in `size`: a standard member
and a Pro member. Each generates from text, edits an input image by instruction, transfers a style,
builds a new picture from several references, and returns a consistent set of related images from
one prompt. The inputs you fill decide the job. There is no mode field. Discover members with
`search` and treat `model_schema_get` as the contract.

Wan video members, including what to do with a first frame or a reference still once it exists: the
`scenario-wan` skill. Connection and the core loop: the `scenario` skill in this repo;
model-agnostic image work: `scenario-image`. If a sibling skill named here is missing from your
available skills, load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs by the input that triggers them (both members, at authoring time):

| Job                         | Input that triggers it                                |
| --------------------------- | ----------------------------------------------------- |
| Generate from text          | `prompt` alone, `images` left empty                   |
| Edit by instruction         | one entry in `images` plus the change                 |
| Transfer a style            | the picture and a style image in `images`             |
| Compose from references     | 2 to 9 entries in `images`, roles given in the prompt |
| A consistent set of images  | `imageSetMode: true`, each image described in turn    |
| Several takes of one prompt | `numOutputs` 2 to 4                                   |

What separates the members:

| Member   | `size` values                                      | With input images |
| -------- | -------------------------------------------------- | ----------------- |
| Standard | `1K`, `2K`, and exact sizes up to 2048 px per side | same values       |
| Pro      | adds `4K` and exact sizes up to 4096 px per side   | 1K and 2K only    |

- `prompt` is required and capped at 5,000 characters.
- `size` is the only sizing field and defaults to `2K`. There is no `aspectRatio`. A tier (`1K`,
  `2K`, `4K`) sets the detail, and an exact size sets the shape, written width by height with an
  asterisk: `"1280*720"`.
- The exact sizes cover five shapes: 1:1, 16:9, 9:16, 4:3, and 3:4. Read the list on each member.
- `images` takes 0 to 9 entries and must be an array, even for one image.
- `seed` exists on both members. `numOutputs` is a cost input. `size` is not: `dry_run` priced `1K`
  and `4K` the same on Pro at authoring time, and also priced `4K` with an input image, which the
  schema excludes.
- `thinkingMode` is on by default. It applies to text to image only, outside image set mode, and it
  is slower.
- No member takes a mask, a negative prompt, a strength value, or a LoRA.

## One field, roles in the prompt

`images` holds the picture to edit, a style image, and subject references alike. Nothing in the
schema marks which is which, and it defines no tag syntax. The prompt assigns the roles. The wording
below was untested on Scenario at authoring time: check the first output before a batch.

- Refer to each image by its order in the array and give it one job: "Put the woman from the first
  image in the kitchen from the second image, wearing the apron from the third image."
- For an edit, write the change and then what must stay: "Change the wall to dark green. Keep the
  sofa, the lamp, the framing, and the daylight."
- For a style transfer, say which image gives the style and which gives the content.
- When an edit comes back as a new picture, check that `images` went as an array. A bare value is
  ignored, and the run becomes text to image.
- For text inside the image, put the exact words in quotes.

## Image set mode

`imageSetMode: true` returns a consistent series of related images from one prompt.

- Describe each image in turn, starting each part with its position: "First image: ...", "Second
  image: ...".
- Use it for ordered beats of one story, views of one subject, or a matching set of illustrations.
- `numOutputs` is the size of the set when `imageSetMode` is true. At authoring time, a two-beat
  prompt with `numOutputs: 1` returned one image, the second beat. The same kind of prompt with
  `numOutputs: 2` returned both images with the same character, beard, and clothes: in the order
  described on one run, reversed on another. Match each image to its beat by content. Set
  `numOutputs` to the number of images you described, 1 to 4. Without a set it means several takes
  of one prompt.
- A set with input images is not excluded by the schema and was untested at authoring time.

## Draft to final

1. Draft on the standard member at `1K`, or at the smallest exact size of the shape you need.
2. Turn `thinkingMode` off for quick text drafts. Leave it on for the keeper.
3. Fix `seed` while you adjust the prompt, so one change is visible at a time.
4. Raise `size` on the approved prompt. Move to the Pro member when the output must pass 2048 px per
   side.
5. `4K` on the Pro member works for text to image only. An edit or a reference run stays at 1K or
   2K. Upscale it afterwards (`recommend` with `img2img`).

`dry_run` the exact payload at every rung.

For a first frame or an end frame, pick the exact size that matches the clip's shape, such as
`"1280*720"` or `"720*1280"`, then hand the still to the video member (`scenario-wan`).

## When to pick this family, when to look elsewhere

Both members are general-purpose: one prompt and optional references for generation and editing. The
family has no purpose-built member for a single operation.

Run `recommend` with `txt2img` or `img2img` and the user's own words before committing. A member too
new to be measured is absent from its answer, not a weak pick. When two picks are close and the
output matters, run one same-input test. Unattended, only inside the task's budget or count;
otherwise report both prices.

Hard limits that send the request elsewhere (run `recommend` with the capability named):

- An edit confined to a mask, or an extension of the canvas: `img2img`.
- Every untouched pixel returned identical: composite the edit back over the source.
- A transparent background: `img2img` for a cutout.
- A shape outside the five listed, such as 21:9 or 3:2: `txt2img`, or generate wider and crop.
- More than 9 references, a trained LoRA, or a negative prompt.
- A 4K edit: edit at 2K, then upscale.

## Worked example: a three-image set for a storyboard

A short film needs three ordered stills of one character, in the shape of the clips that follow.

1. `recommend` with `capability="txt2img"` and the user's request as `prompt`. Continue here when a
   Wan member is among the picks or the user asked for Wan. On any other `no_match`, stop and
   report.
2. `model_schema_get` on the standard member, at authoring time `model_wan-2-7-image` (re-discover
   each session with `search`). Confirm `imageSetMode`, the `size` values, and `seed`.
3. `model_run` with `dry_run=true` and
   `parameters={"prompt": "A consistent series of three film stills of the same lighthouse keeper: an old man with a white beard, a navy wool sweater, and a yellow oilskin coat. Overcast coastal light, muted colors. First image: wide shot, he climbs the cliff path toward the lighthouse. Second image: medium shot, he unlocks the red door. Third image: close-up, he lights the lamp, warm glow on his face.", "imageSetMode": true, "size": "1280*720", "numOutputs": 3, "seed": 7}`.
   Unattended, run only inside a budget or count the task states. Otherwise report the price and
   stop.
4. Set `numOutputs` to the number of beats described. Run the same call with `wait=false`, then
   `jobs_wait` on the job id. On timeout, call it again with `pending_job_ids`, never a second
   `model_run`.
5. `asset_display` the results. Count them and match each to its beat, then check the beard, the
   sweater, and the coat from one image to the next.
6. If one still is off, fix it as an edit: pass the two good stills in `images` and ask for the
   missing beat with the same character. This run takes the edit route, so `thinkingMode` does not
   apply.
7. `asset_download` the approved stills, or pass each on as a first frame (`scenario-wan`).

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- Count the returned assets against the number of beats described, and `asset_get` the size
  (`1280*720` came back exactly).
- Look at the set once for the same character across images: face, beard, clothes colors.

## What you can control and keep consistent

- **Reference images** (`images`, up to 9, roles given by order in the prompt): edit, restyle or
  blend; a subject image carries a character or product into a new picture.
- **Image set mode** (`imageSetMode: true`, `numOutputs` equal to the images described, up to 4): a
  consistent series from one prompt, the same character across beats (see Image set mode).
- **Exact size** (`size`, such as `"1280*720"`, five shapes): one shape held across a set and
  matched to the clip that follows.
- **Seed** (`seed` on both members): one change visible at a time while the prompt is tuned, on one
  member and one payload.
- **Quoted text** (in `prompt`): the exact words to render in the image.

## Related skills

- `scenario-image-editing`: to upscale an approved image.
- `scenario-wan`: to animate an approved still as a Wan first frame.

## Common mistakes

- **Writing a size with an x or a ratio**: `size` takes the listed strings only, such as
  `"2048*1152"`.
- **Sending `aspectRatio`**: the field does not exist here. Pick an exact size.
- **Asking the Pro member for a 4K edit**: 4K is for text to image without input images.
- **Expecting `thinkingMode` to help an edit or a set**: it applies to plain text to image only.
- **Leaving `numOutputs` at 1 in set mode**: you get one image. Set it to the number of images
  described.
- **Confusing a set with several takes**: without `imageSetMode`, `numOutputs` returns takes of one
  picture.
- **Leaving roles unstated**: with several images and no roles in the prompt, the model chooses what
  each one is for.
- **Carrying a seed across members**: a seed fixes a result on one member and one payload only.
- **Redrawing to change one thing**: pass the approved image in `images` and write the one change.
