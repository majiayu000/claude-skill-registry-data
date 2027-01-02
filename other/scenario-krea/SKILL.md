---
name: scenario-krea
description: "Use when generating or editing images with Krea models on Scenario via MCP: text-to-image from long prompts, style reference images with a strength per image, a style-consistent series, 2.35:1 widescreen frames, instruction edits with no mask, combining up to 8 images cited by tag, restyle, background swap, try-on, or choosing between members. Keywords: Krea 3, Krea 3 Edit, Krea 2 Large, Medium, Medium Turbo, Turbo, Turbo Style, txt2img, img2img, style transfer, moodboard."
license: MIT
---

# Scenario Krea

## Overview

Krea members on Scenario split by input, and no member does every job. One line generates from text
with a planning level. One member edits and combines existing images by instruction. One line
generates under style reference images. The field a member exposes decides what it can do, so pick
the member from the job, then treat `model_schema_get` as the contract.

Connection and the core loop: see the `scenario` skill in this repo; model-agnostic image work: the
`scenario-image` skill; upscaling, background removal, and finishing: `scenario-image-editing`. If a
sibling skill named here is missing from your available skills, load it with `skill_get` (Scenario
MCP) or ask the user to install it (https://github.com/scenario-labs/skills#install); unattended,
proceed from tool schemas and flag the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs by the input that triggers them (member names and caps at authoring time):

| Job                                  | Input that triggers it                      | Members                                         |
| ------------------------------------ | ------------------------------------------- | ----------------------------------------------- |
| Generate from text                   | `prompt` alone                              | all but Krea 3 Edit and Turbo Style             |
| Generate in the look of other images | `styleReferenceImages`                      | Krea 2 Large, Medium, Medium Turbo, Turbo Style |
| Edit one image by instruction        | `referenceImages` with one image            | Krea 3 Edit                                     |
| Combine or restage several images    | `referenceImages` with 2 to 8, cited by tag | Krea 3 Edit                                     |
| Restyle, relight, swap a background  | `referenceImages` plus the instruction      | Krea 3 Edit                                     |
| Draft several takes in one run       | `numOutputs`                                | Krea 2 Turbo, Turbo Style                       |

Member contracts:

| Members                            | Image input                                                  | Sizing                              | Controls                                                     |
| ---------------------------------- | ------------------------------------------------------------ | ----------------------------------- | ------------------------------------------------------------ |
| Krea 3                             | none                                                         | `imageSize`: `auto` or 6 presets    | `model`, `thinkingLevel` low or medium, `negativePrompt`     |
| Krea 3 Edit                        | `referenceImages`, 1 to 8, required                          | same                                | same, plus `thinkingLevel` high                              |
| Krea 2 Large, Medium, Medium Turbo | `styleReferenceImages`, 0 to 10, each with `strength` 0 to 1 | `aspectRatio`, 9 values with 2.35:1 | `creativity`, `intensity`, `complexity`, `movement`          |
| Krea 2 Turbo                       | none                                                         | `imageSize`: 6 presets              | `numOutputs` 1 to 4, `enablePromptExpansion`, `acceleration` |
| Krea 2 Turbo Style                 | `styleReferenceImages`, 1 to 3, required                     | same                                | same, plus `styleScale` 0 to 4                               |

- Every member takes a `prompt` up to 5,000 characters and a `seed`.
- Only the two Turbo members return more than one image per run. Image i uses seed + i.
- `model` on the Krea 3 members picks the inner model: `berry` (default) favors quality, `jam`
  favors speed. `negativePrompt`, up to 1,024 characters, is read by `berry` only.
- `imageSize: "auto"`, the Krea 3 default, lets the model pick the ratio at about 2048 by 2048.
- `creativity` is `raw`, `low`, `medium` (default), or `high`.
- `intensity`, `complexity`, and `movement` run from -100 to 100, with 0 as neutral. They push the
  image from muted to stylized, from minimal to dense, and from static to dynamic.
- No member takes a mask, a pixel size, or a transparent background setting.
- Style images carry the look only. They are never edited and never act as a subject reference.
- The two style shapes differ. Large, Medium, and Medium Turbo take objects:
  `[{"image": "asset_x", "strength": 0.5}]`. Turbo Style takes plain asset ids and one `styleScale`
  for all of them.
- Arrays stay arrays for one image. A bare value is ignored.

Draft to final: explore wording on a Turbo member with `numOutputs`, then render the keeper on the
member the job needs. On Krea 3, raise `thinkingLevel` only when the lower level missed part of the
prompt. These move the price, so `dry_run=true` the exact payload after touching any: `imageSize`,
`numOutputs`, `referenceImages`, `thinkingLevel` on the edit member, and `styleReferenceImages` on
Large, Medium, and Medium Turbo.

## Prompt a generation

Write natural sentences, not tag lists. The cap leaves room for a long brief.

1. Order the prompt: framing, main subject with its details, secondary subject and action,
   environment, light, then the style as the closing words.
2. Build in layers when a scene is complex. Start with subject, pose, and backdrop. Add the setting
   and the main light source. Add shot type and scale last. Cut an earlier sentence when a new one
   restates it.
3. Choose literal words. The members render what the word says: write "20-year-old woman" when
   "girl" would return a child.
4. For a photo, name the capture: lens, light source, the kind of shoot. "Realistic" alone can pull
   toward a 3D render.
5. For a painted look, describe the handling ("visible brush strokes", "low contrast background,
   high contrast foreground"), not only a style name.
6. To explore looks, fix the content sentences and swap only the closing style sentence. A style
   sentence can change content too, so reread the subject after each swap.
7. With no reference available, hold a character by restating the full description in every prompt
   and repeating the style sentence word for word.

`enablePromptExpansion` on the Turbo members rewrites a short idea into a detailed prompt. Leave it
off when the wording is already exact. `prompt_spark` does the same job for any member.

## Style references

- Start a series from one approved style frame at `strength` 0.5 and `creativity` medium. An omitted
  `strength` is 1, full influence, and an omitted `styleScale` is 1 of 4. Keep the style sentence in
  the text and change only the content per image.
- A reference brings its motifs with its look. A lens flare in the reference returns in every
  output. Pick a reference without content you do not want repeated.
- Full strength with a single image can reproduce the reference, background included. Lower the
  strength before rewriting the prompt.
- Several references each take their own `strength` on Large, Medium, and Medium Turbo. Keep the
  text prompt simple when references carry the look.
- `creativity` high can turn a painterly style abstract. `raw` reads plainer on a stylized project.
- Compare any setting on one fixed `seed`, then try other seeds.

## Edit and combine

Krea 3 Edit has no mask. The instruction is the only selector.

- Cite every input by tag, in upload order: `<image-1>` to `<image-8>`.
- Give each image one role, then the action: the scene from one tag, the person from another, the
  garment from a third.
- Put the scene or base image first and the element to insert after it.
- Open a single-image edit with a verb and the target: "Replace the suit with a yellow t-shirt."
  Then say what stays: "Keep the face, the pose, and the background unchanged."
- Point at the reference in the wording. "Add the chair from `<image-2>` to the room in `<image-1>`"
  uses the attached chair. A plain placement instruction may invent one.
- Name leftovers to remove. An inserted object can sit next to the item it should replace.
- Ask for a contact effect (a shadow on the floor, ripples on water) so an insert does not float.
- For try-on, crop the outfit reference so no head shows. Otherwise the output can take that
  person's identity.
- Give character references a plain background so it does not bleed into the scene.
- `thinkingLevel: "high"` plans the edit with segmentation, web search, and reference photos, keeps
  unedited areas of a single input image, and fixes required text. It is slower and costs more. Use
  it when a single-image edit must leave the rest untouched.
- `imageSize` is independent of the source shape. A preset of another shape reframes: at authoring
  time `landscape_16_9` returned 1024 by 576 and cropped a 3:2 scene at top and bottom. There is no
  3:2 preset. Compare the result with the source.
- Chain edits one instruction per run, each output fed back as `<image-1>`, with a new `seed`.
  Proportions drift a little each pass, so restart from the original after a few rounds.

## When to pick this family, when to look elsewhere

Hard limits to check against the request first:

- No mask, no layout boxes, no pixel sizing, no transparent output.
- The generation members take no subject or product reference. Identity enters through the edit
  member only.
- The current text-to-image line takes no style reference. The style members are the previous line.
- One image per run outside the two Turbo members.
- Small in-image text is unreliable, after an edit too.

When a limit blocks the job, or the user named no family, call `recommend` with the capability
(`txt2img` or `img2img`) and the user's own words, and read its `next_step`. When two candidates are
close and the output matters, run one same-input test. Unattended, only inside the task's budget or
count; otherwise report both prices. A team that already works with an approved member keeps it
unless a hard limit blocks the job.

## Worked example: combine three images into one scene

1. `search` with `target="models"`, `query="krea"`, `public=true`, and read the names. Keep the edit
   member, e.g. `model_krea-3-edit` (a live hit at authoring time: re-discover each session). FLUX 1
   Krea (Dev), also returned, is a deprecated FLUX member. No hit: stop and report.
2. `model_schema_get` with that id. Confirm the `referenceImages` range, the `thinkingLevel` values,
   and the `imageSize` presets.
3. `upload_asset` the room, the person, and the prop (see the `scenario` skill). Note the order: it
   sets the tags.
4. `model_run` with `dry_run=true` and
   `parameters={"prompt": "Use <image-1> as the scene. Place the woman from <image-2> behind the counter, holding the lantern from <image-3> in her right hand, its light falling on the counter. Keep the room, the camera angle, and the daylight of <image-1> unchanged.", "referenceImages": ["asset_room", "asset_woman", "asset_lantern"], "model": "jam", "imageSize": "landscape_16_9", "thinkingLevel": "low", "seed": 7}`.
   Read `creativeUnitsCost`. Unattended, run only inside a budget or count the task states;
   otherwise report the price and stop.
5. Run the same payload with `wait=false`, then `jobs_wait` on the returned job id. On timeout, call
   `jobs_wait` again with `pending_job_ids`, never a second `model_run`.
6. `asset_display` the result next to the three inputs. Check the face, the prop, and the parts of
   the room that should not have moved.
7. A missed detail: change the `seed` first. A drifted room: switch `model` to `berry` and tighten
   the keep clause. After any change, `dry_run`, run and `jobs_wait` again under the same budget
   rule. Then `asset_download` the keeper.

## Check the result

Use what the job already returns, then one local look at the file.

- Read width and height with `asset_get`: the aspect follows `imageSize` (a 16:9 scene came back
  square at authoring time), so framing changes with it.
- With several input images, check that each subject appears in the result. When a reference is
  style only, check that none of its objects crept in.
- Crop any small text (a shop sign, a chalkboard) and read it back, only when the brief depends on
  it: it came back garbled in a combined scene at authoring time.

## What you can control and keep consistent

- **Style references with weights** (`styleReferenceImages`, up to 10 weighted by `strength` on
  Large, Medium, Medium Turbo; 1 to 3 under one `styleScale` on Turbo Style): one look held across a
  series (see Style references).
- **Creativity** (`creativity` on Large, Medium, Medium Turbo): stays close to the prompt or drifts.
- **Look sliders** (`intensity`, `complexity`, `movement`, -100 to 100, on Large, Medium, Medium
  Turbo): fixed values keep a series equally stylized, dense, and dynamic.
- **Tagged references** (`referenceImages`, 1 to 8 on Krea 3 Edit, cited `<image-1>` to
  `<image-8>`): each image gets a role, so a person, product or scene carries into the result.
- **Thinking level** (`thinkingLevel` on the Krea 3 members): plans a complex prompt first; `high`
  on the edit member keeps unedited areas of a single input image and fixes required text.
- **Negative prompt and seed** (`negativePrompt` with `model: "berry"`; `seed` on every member):
  keep named things out; one fixed seed compares settings.

## Common mistakes

- Sending an image to a text-only member to edit it. Krea 3 and Krea 2 Turbo take no image. Editing
  runs on the edit member.
- Using a style reference as an identity or product reference. It transfers the look and loose
  motifs, never the face or the object. Send the subject to the edit member.
- Writing "the first image" when several are attached. Use the `<image-N>` tags in upload order.
- Carrying one style payload across members: objects with `strength` on Large, Medium, and Medium
  Turbo, plain ids with `styleScale` on Turbo Style.
- Calling Turbo Style with no style image. At least one is required.
- Setting `negativePrompt` with `model: "jam"`. Only `berry` reads it.
- Expecting an edit to stay local. A region edit can change the background, a face can shift after a
  removal or a zoom. Compare every edit with the source and keep the original.
- Stacking several changes in one instruction, then missing the one that did not land. Check each
  change, and rerun the missing one alone.
- Expecting an insert identical to its reference. Small accessories get lost. Try a new `seed`, then
  a larger `imageSize`.
- Trusting a real place or building generated from text. At authoring time, a known monument came
  back with an invented structure. Check against a photo of the site, or carry the structure as an
  image input.
- Expecting a new `seed` to give a new take on a Turbo member. Variance between seeds is reported as
  low: change the wording.
- Shipping skin or food close-ups straight from one pass. Surfaces can read smooth or plastic at
  large sizes. Add a refine or upscale step (see `scenario-image-editing`).
- Relying on the prompt for shot size or exact age. Wide and close-up requests can return a medium
  shot. Check the framing on one image before a batch.
