---
name: scenario-muse-image
description: "Use when generating or editing images with Meta Muse models on Scenario via MCP: text-to-image with in-image text, instruction editing of a photo or illustration, add or remove an object, relight, restyle, pose change, composing from 1 to 10 reference images, a new subject in a reference style, character sheets, expression grids, icon grids, posters with exact copy, ratios from 4:1 to 1:4. Keywords: Meta Muse Image 2, Muse Image 2 Edit, Muse Image, txt2img, img2img, image edit, text rendering."
license: MIT
---

# Scenario Muse Image

## Overview

Muse Image, Meta's image family on Scenario, has two members with few settings. The text member
takes a prompt, a ratio and a count. The edit member takes the same three plus 1 to 10 images, and
both edits a picture by instruction and composes a new one from references. Everything else is done
in the prompt: there is no mask, no seed, no negative prompt, no resolution setting and no
transparent background.

Discover members with `search` (`target="models"`, `query="muse image"`, `public=true`) and treat
`model_schema_get` as the contract. The same query returns Muse video members, not covered here.

Connection and the core loop: see the `scenario` skill in this repo; model-agnostic image work: the
`scenario-image` skill. If a sibling skill named here is missing from your available skills, load it
with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs and the input that triggers each (names and caps from the live schema, at authoring time):

| Job                                      | Member | Trigger                                                |
| ---------------------------------------- | ------ | ------------------------------------------------------ |
| Image from text, with any text to render | text   | `prompt`                                               |
| Edit by instruction: add, remove, change | edit   | `referenceImages` with the picture, `prompt`           |
| Relight or restyle a picture             | edit   | the picture plus the instruction                       |
| New subject in a reference's style       | edit   | the style image plus a `prompt` for the subject        |
| Same character in a new pose or scene    | edit   | the character image plus the instruction               |
| Sheet or grid from one reference         | edit   | the reference, the layout spelled out, a fitting ratio |
| Compose from several images              | edit   | up to 10 `referenceImages`, roles stated in words      |
| Several options of one prompt            | both   | `numOutputs` 1 to 4                                    |

Member differences:

| Contract          | Text member (Muse Image 2) | Edit member (Muse Image 2 - Edit) |
| ----------------- | -------------------------- | --------------------------------- |
| Capability        | `txt2img`                  | `img2img`                         |
| `referenceImages` | none                       | required, 1 to 10, 30 MB each     |
| `prompt`          | required, 4,096 characters | required, 4,096 characters        |
| `aspectRatio`     | 13 values or empty; 1:1    | same values; empty by default     |
| `numOutputs`      | 1 to 4                     | 1 to 4                            |

- The ratios are 4:1, 21:9, 16:9, 3:2, 4:3, 5:4, 1:1, 4:5, 3:4, 2:3, 9:16, 9:21 and 1:4.
- An empty string lets the model pick the size. There is no `auto` value.
- The schema gives about 2.4 megapixels at every ratio (4:3 came back at 1792 by 1344, 2:3 at 1264
  by 1904), but a 1:4 run came back at 1024 by 4096: read the size with `asset_get`. For a larger
  file, run `recommend` for an upscaler.
- Only `numOutputs` carries `cost_impact`.

The catalog tags the first generation as deprecated. Move a request for Muse Image to Muse Image 2,
and one for Muse Image Edit to Muse Image 2 - Edit.

## What Muse Image 2 showed

From about 60 runs at authoring time. Prompts and checks:
[references/muse-image-2.md](references/muse-image-2.md).

- Long copy came back correct: posters, menus with prices, a 1:4 infographic, a 4:1 banner, and
  signs in Japanese, Arabic, Hindi and accented Portuguese. Rare words in small body text could
  scramble.
- Exact counts held where the first generation missed: seven placed objects, twelve numbered jars.
- The edit member kept every subject of a 10-reference poster. Recolors, text swaps, translations
  and sketch-to-render passes came back clean.
- Weak: mirrors and reflections, "behind" read as "beside", and invented extras in empty space.
- A 2D character drifted toward a 3D render in a new pose: restate the medium.

The measurements in the next sections were made on the first generation. Treat them as starting
points, and check the first output on the current members before a batch.

## Set the ratio on every edit

The edit member's default is the empty string: the model picks the size. The schema does not say
that it follows the source. When the shape must hold:

1. `asset_get` the source and read `width` and `height`.
2. Set `aspectRatio` to the matching value, or to the nearest of the thirteen.
3. For a source between two ratios, expect a crop or a recomposition at the edges, and check them.

The ratio is also a layout tool for sheets. Pick it from the layout, then state the layout:

- Four views of a character on a square canvas came back squeezed. The same request returned four
  figures in one row on 16:9, with the reference centered on a canvas of that ratio and the layout
  spelled out.
- Six expressions returned a varying number of rows on a square. They held as 3 columns by 2 rows on
  3:2 once the grid was written out.

## Prompting

State the subject, style, mood, composition, lighting, and any text that should appear. The prompt
is the only control, so it carries what other families put in settings.

- Text in the image: quote the exact strings and say where each goes. One run rendered three exact
  strings (a logo, a button, a tagline) next to a referenced character. Proofread every result all
  the same.
- Edits: name the change, then list what stays. "Keep everything else identical" is too loose: in
  one run a pose change with that wording duplicated the character's scarf. List the accessories and
  props by name, with their count.
- Local edits held with a plain instruction:
  - adding one animal with its reflection and a matching shadow;
  - removing two objects with the background rebuilt;
  - relighting a daylight portrait to night with two colored lights, identity and pose kept.
- Restyle: a subtle target gave a subtle result. A strict target (a flat three-color illustration,
  composition locked) gave a clear one. Name the medium, the color count and what must not move.
- Style reference: pass the style image and describe the new subject. Also describe the style in
  words (medium, palette, outline weight, proportions), since the image has no stated role.
- Grids and sets in one image: give the exact count, the columns and rows, and the order. Nine named
  icons in a 3 by 3 grid from a style sheet came back as nine.
- Several references: there is no role field. Say what each image is for, in the order uploaded.
- Exact counts and positions from text alone were weak on the first generation. A five-object scene
  with a size order, one object upside down and fixed placements did not come back with every clause
  right. Split such a brief: generate the base, then correct one clause per edit.

There is no seed, so nothing reproduces exactly. Ask for up to four options with `numOutputs` and
continue from the one kept, passing it to the edit member as the next source.

## Worked example: remove two objects from a courtyard photo

1. `search` with `target="models"`, `query="muse image"`, `public=true`. Keep the edit member, e.g.
   `model_meta-muse-image-2-edit` (a live hit at authoring time: re-discover each session). Skip a
   hit tagged Deprecated. No hit: stop and report.
2. `model_schema_get` on the edit member. Confirm `referenceImages` is required and read the
   `aspectRatio` values.
3. `upload_asset` the photo (see the `scenario` skill), then `asset_get` it: 1,536 by 1,024, so 3:2.
4. `model_run` with `dry_run=true` and
   `parameters={"referenceImages": ["<photo asset id>"], "prompt": "Remove the bicycle leaning on the left wall and remove the two laundry lines across the courtyard. Rebuild the wall, the paving and the sky behind them. Keep the fountain, the three potted plants, the green door, the framing, the light and the colors unchanged.", "aspectRatio": "3:2", "numOutputs": 2}`.
   Unattended, run only inside a budget or count the task states; otherwise report the price and
   stop.
5. Run it with `wait=false`, then `jobs_wait` on the job id, re-called with `pending_job_ids` on
   timeout, never a second `model_run`.
6. `asset_display` both options next to the source. Count the plants, check the door and the edges
   of the frame.
7. For a second change, pass the kept result as the new `referenceImages` entry with one new
   instruction and the same `aspectRatio`, `dry_run` first under the same budget rule. One change
   per pass keeps drift readable.

## When to look elsewhere

Order candidates with a live call: `recommend` with `capability="txt2img"` or `"img2img"` and the
user's own words. A recently added member may have no measurement yet: a missing figure is not a low
one. When two candidates look close and the output matters, run one same-input test.

Look elsewhere when the request needs:

- a mask, or a region that must stay pixel-identical;
- a chosen resolution, an exact pixel size, or a ratio outside the thirteen;
- a seed, for a reproducible result or controlled variants;
- a transparent background, layers or a vector file;
- more than 10 reference images, or references with a weight or a role field;
- background removal or upscaling, where a tool model returns a fixed output for a batch.

## Check the result

Use what the job already returns, then one local look at the file.

- Read width and height with `asset_get` against the source.
- Edit: put the result next to the source for the added object, and for furniture, light and colors
  kept.
- Read any printed text back, only when text was asked: every string spelled exactly and no other
  lettering.

## What you can control and keep consistent

- **Input images** (`referenceImages`, 1 to 10, edit member): the picture to edit, the character to
  restage or the style to follow; state each role in upload order.
- **Keep list by name** (in the prompt): list props and accessories with their count; the prompt is
  the only hold on them.
- **Aspect ratio** (`aspectRatio`, thirteen values from 4:1 to 1:4): match the source on every edit
  and pick it from the layout for sheets and grids (see "Set the ratio on every edit").
- **Chained edits** (the kept result as the next `referenceImages` entry): one change per pass keeps
  drift readable, with no seed to fall back on.
- **Several takes per run** (`numOutputs`, 1 to 4): choose the keeper to continue from.

## Common mistakes

- Leaving `aspectRatio` empty on an edit that must keep its shape. Read the source and set it.
- Leaving the text member at its default when the brief is not square: it is 1:1.
- Sending `"auto"` as a ratio. The automatic choice is the empty string.
- Calling the text member with an image, or the edit member without one. Each does one half.
- Passing one reference as a bare value. It is ignored: always send an array.
- Writing "keep everything else" on an edit. List the props and accessories that must survive.
- Asking for a sheet on a square canvas. Choose the ratio from the layout and write the grid out.
- Packing counts, order and placements into one text prompt without checking each clause. Fix a miss
  with one clause per edit.
- Expecting the same image twice. There is no seed: keep the asset you approved.
- Re-running because `jobs_wait` timed out. Re-call it with `pending_job_ids`.
