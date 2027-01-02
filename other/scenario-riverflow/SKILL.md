---
name: scenario-riverflow
description: "Use when generating or editing images with Sourceful Riverflow models on Scenario via MCP: brand and packaging images with label text in your own typeface or font file, edits or composites from up to ten reference images, transparent or solid-color backgrounds, thinking levels that trade time for quality, a scoring prompt or rubric that steers which candidate is returned, or output up to 4K. Keywords: Riverflow 2.5 Pro, 2.5 Fast, 2.0, Sourceful, custom fonts, label, txt2img, img2img."
license: MIT
---

# Scenario Riverflow

## Overview

Riverflow, Sourceful's image family on Scenario, generates from a prompt and edits or builds from
reference images through the same member: the references decide which. Three inputs set it apart:
lettering copied from a picture of your typeface, a thinking level that sets the effort spent on a
result, and a scoring prompt and rubric that tell it how to pick among its own candidates. Discover
members with `search` and treat `model_schema_get` as the contract.

Connection and the core loop: see the `scenario` skill in this repo; model-agnostic image work: the
`scenario-image` skill. If a sibling skill named here is missing from your available skills, load it
with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Two members were current at authoring time (names from the live schema). They share every input and
differ on three caps:

| Contract          | Riverflow 2.5 Fast | Riverflow 2.5 Pro        |
| ----------------- | ------------------ | ------------------------ |
| `referenceImages` | up to 4            | up to 10                 |
| `resolution`      | `1K`, `2K`         | `1K`, `2K`, `4K`         |
| `thinkingLevel`   | low, medium, high  | low, medium, high, xhigh |

Jobs and the inputs that trigger them, on both members:

| Job                                  | Inputs                                                               |
| ------------------------------------ | -------------------------------------------------------------------- |
| Image from text                      | `prompt`                                                             |
| Edit an image by instruction         | `referenceImages` with one image + `prompt`                          |
| Build or combine from several images | `referenceImages` with several images + `prompt`                     |
| Text in your own typeface            | quoted string in `prompt` + a lettering picture in `referenceImages` |
| Transparent or solid background      | `background: "transparent"`, or `"solid"` + `backgroundColor`        |
| Steer which candidate is returned    | `scoringPrompt`, `scoringRubric`                                     |

Shared contract:

- `prompt`: required, 2 to 2,048 characters.
- `referenceImages`: optional, an array even for one image. The schema calls them "images to edit or
  build from" and gives them no roles.
- `aspectRatio`: `auto` (default), 21:9, 16:9, 3:2, 4:3, 5:4, 1:1, 4:5, 3:4, 2:3, 9:16.
- `resolution`: default `1K`. On Fast, `2K` costs more than `1K`. On Pro, `1K` and `2K` cost the
  same and `4K` costs more.
- `enhancePrompt`: off by default. When on, the member expands the instruction before generating.
- One image per run. No seed, no mask, no negative prompt.

## Text in your own typeface

Send a picture of the words, not a link to the font. `fontUrls` rarely sets the typeface: at
authoring time, on Fast at `1K`, one of eight runs that relied on it matched the font file. The
others came back in a serif, a sans-serif or another script. A direct link, a higher `thinkingLevel`
and a `scoringPrompt` about the letterforms did not fix it.

1. Render the exact words from the font file yourself, for example with Pillow: dark letters on
   plain white, one line, the whole word inside the frame. Open the picture before using it. With no
   font file, crop the wordmark from existing artwork.
2. `upload_asset` the picture and add it to `referenceImages` after the product photo.
3. In `prompt`, give the picture its role and quote the copy: "Image 2 shows the exact lettering of
   the brand name. The label shows the text \"NORTH FIELD\" centered in large dark type, copying the
   letterforms of image 2 exactly."
4. Leave out `fontUrls` and `fontTexts`. With the picture and the font link together, one of two
   runs fell back to a serif, and a font adds to the cost (it about doubled a `1K` Fast run).

With the picture alone, five of five runs returned the right typeface (two fonts, Fast, `1K`,
`low`). One of them deformed a letter with hairline strokes, so check each result:

- Crop the lettering, enlarge it, and compare it letter by letter with your picture. A wrong
  typeface or a deformed letter is a miss, even when the spelling is right.
- After a miss, rerun the same payload inside the budget: there is no seed, so each run is a new
  draw. Asking for larger type may help hairline strokes (untested).
- The member redraws the letters, so weight and width can differ slightly from the font. When they
  must be identical, generate the scene with a blank label and set the words in a compositing step
  (see the `scenario-text-overlay` skill).

When the user insists on the font link, try it once inside the budget, then send the picture, and
say which method made the delivered image.

Without a typeface to match, quote the copy in `prompt` and give its place and size. A prompt that
only said "the brand name sits centered in large cream lettering", with a font link, printed the
font file's name. Keep `enhancePrompt` off when the wording matters.

## Thinking and scoring

`thinkingLevel` is the quality dial: higher levels take longer. Draft at `low` on the Fast member,
keep `medium` for everyday work, and raise it only when the level below left a named defect. `xhigh`
exists on the Pro member only.

The member produces candidates internally and returns one. Two optional inputs steer that choice:

- `scoringPrompt`: plain instructions on how to judge ("prefer the candidate where the label text is
  fully legible and the bottle is centered").
- `scoringRubric`: a JSON list of 1 to 8 dimensions, each with a key, a label, a description and a
  weight, passed as a string. For example:
  `[{"key": "legibility", "label": "Label legibility", "description": "Every word on the label reads cleanly", "weight": 0.6}, {"key": "framing", "label": "Framing", "description": "Product centered with even margins", "weight": 0.4}]`.

The weights above are an illustration: the schema does not state their scale. Use scoring to state
the acceptance criteria you would apply yourself when reviewing the output, then still review the
image: nothing in the schema says the scores come back.

## Background

`background` takes `original` (default), `transparent`, or `solid` with a hex `backgroundColor`
(default `#ffffff`). `transparent` removes the background of the result. Used on one supplied image
with a prompt that asks to keep the subject unchanged, it returned an RGBA PNG with a real alpha
channel and the same bottle at authoring time. On Fast at `1K` the output was 1024 px square from a
2048 px source: the pixel size follows `resolution`, not the source. The schema still does not
promise the subject is untouched: check one run before a batch.

## References

Assign roles in the prompt by order ("image 1 is the bottle to keep, image 2 is the pattern for the
label"). The schema states no roles.

For a label repair, send the base image plus the true artwork in `referenceImages`, an instruction
to rebuild the detail, and a high `resolution` (untested at authoring time).

## When to pick this family, when to look elsewhere

Pick it when a label must follow a brand's own lettering, when the acceptance criteria can be
written down as a rubric, or when one member must take many references and return up to 4K. It is a
general-purpose family; purpose-built tools form the second lane. Hard limits that decide:

- a mask or a region-exact edit;
- a seed, or several outputs in one run;
- letterforms that must be identical to the font file, not redrawn;
- more than ten references;
- a cutout that must leave the subject pixel-identical, or an upscale of an existing file.

Run `recommend` with capability `txt2img` or `img2img` and the user's own words, and read both lanes
from its answer. When two picks are close and the output matters, run one same-input test.
Unattended, only inside the task's budget or count; otherwise report both prices.

## Worked example: a label in the brand typeface, draft then final

1. `search` with `target="models"`, `query="riverflow"`, `public=true`. Keep the two current hits,
   Fast and Pro, e.g. `model_sourceful-riverflow-2-5-fast` (a live hit at authoring time:
   re-discover each session, and skip any hit tagged Deprecated). No hit: stop and report.
2. `model_schema_get` on both: confirm the caps in the table above.
3. Render "NORTH FIELD" from the brand's font file as dark letters on white and open the picture.
   `upload_asset` it and the product photo (see the `scenario` skill).
4. Draft on the Fast member: `model_run` with `dry_run=true` and
   `parameters={"prompt": "Image 1 is the amber glass bottle to keep unchanged, with the same background, lighting and framing. Image 2 shows the exact lettering of the brand name. Add a cream paper label on the front of the bottle. The label shows the text \"NORTH FIELD\" centered in large dark type, copying the letterforms of image 2 exactly. No other text on the label.", "referenceImages": ["asset_bottle", "asset_lettering"], "resolution": "1K", "aspectRatio": "1:1", "thinkingLevel": "low"}`,
   with `aspectRatio` set to the photo's own ratio. Read the cost. Unattended, run only inside a
   budget or count the task states; otherwise report the price and stop. Then run it with
   `wait=false`.
5. `jobs_wait` on the returned job id, re-called with `pending_job_ids` on timeout, never a second
   `model_run` for the same draft. `asset_download` the result and compare the enlarged lettering
   with your picture. On a miss, rerun step 4 inside the budget; out of budget, report the miss.
6. Final on the Pro member: the same parameters with `"resolution": "4K"`, `"thinkingLevel": "high"`
   and
   `"scoringPrompt": "Prefer the candidate where NORTH FIELD copies the letterforms of image 2 and the bottle shape is unchanged."`.
   `dry_run=true` first, under the same unattended rule, then run it and check it as in step 5: the
   lettering picture was not tested on Pro at authoring time. With no seed the final is a new image:
   the draft validated the wording and the layout, not the pixels. When the user wants that exact
   draft larger, skip this step and enlarge it with an upscaler from `recommend` (`img2img`).

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- `asset_get` for the size: 4:5 at `1K` returned 896 by 1120 on Fast, so the pixels follow
  `resolution` and the ratio, not the source.
- Transparent background: open the PNG with PIL and confirm an alpha channel with transparent
  pixels.
- Read the rendered string by eye against the quoted copy, letter by letter. When the brief names a
  typeface, compare it with your lettering picture too.

## Replaced members

| Old name            | Use instead        |
| ------------------- | ------------------ |
| Riverflow 2.0 Fast  | Riverflow 2.5 Fast |
| Riverflow 2.0 Pro   | Riverflow 2.5 Pro  |
| Riverflow 2.0 REFSR | Riverflow 2.5 Pro  |

## What you can control and keep consistent

- **Reference images by order** (`referenceImages`, up to 4 on Fast, 10 on Pro): the product to keep
  and the parts to combine, each role named in the prompt.
- **Lettering picture** (one entry of `referenceImages`): the same typeface on every image of a
  series, with one picture per name (see "Text in your own typeface").
- **Background** (`background`, `backgroundColor`): transparent, one solid color, or the original,
  held across a product set.
- **Scoring** (`scoringPrompt`, `scoringRubric`): your acceptance criteria steer which candidate is
  returned.
- **Thinking level** (`thinkingLevel`, `xhigh` on Pro only): the effort spent per result.

## Related skills

- `scenario-image-editing`: to upscale an existing file.
- `scenario-image`: for image rules shared across families.

## Common mistakes

- Trusting `fontUrls` for a brand typeface: it takes up to two links to font files (not asset ids),
  paired by position with `fontTexts`, and it usually misses. Send a lettering picture instead.
- Passing a render as the lettering picture without opening it: a long word can run past the frame.
- Sending `4K` or `xhigh` to the Fast member: neither value is in its schema.
- Carrying `superResolutionRefs`, `transparency` or `maxIterations` to the current members: those
  inputs belong to Riverflow 2.0. Use `background` and `thinkingLevel`.
- Passing `scoringRubric` as an object: it is a string holding a JSON list of 1 to 8 dimensions.
- Rerunning to get the same picture: no seed exists. Keep the approved asset.
