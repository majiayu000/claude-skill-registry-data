---
name: scenario-recraft
description: "Use when generating images or vector graphics with Recraft models on Scenario via MCP: logos, emblems, icons, and illustrations as editable SVG, posters or packaging with exact in-image text, editorial photos, palette or background color steering with RGB values, drafting candidates with a seed, or tracing a raster image into SVG for print, cutters, or plotters. Keywords: Recraft V4.1, Pro, Flash, Utility, SVG, Vectorize, text-to-vector, txt2img, brand palette, cut out."
license: MIT
---

# Scenario Recraft

## Overview

Recraft, a design-oriented image family on Scenario, does three jobs: raster images from text, SVG
files from text, and tracing an existing raster image into SVG. Every generator is text only. No
member takes a reference image, a mask, a style input, or a negative prompt, so the family does not
edit, restyle, or carry a product or a face from a photo. What it adds to a plain prompt is color
control as parameters and vector output as a file.

Discover members with `search` and treat `model_schema_get` as the contract: the generators split
into two parameter shapes that do not mix.

Connection and the core loop: see the `scenario` skill in this repo; model-agnostic image work: the
`scenario-image` skill; upscaling, background removal, and other edits of an existing image,
including this family's own upscalers (Recraft Crisp and Creative Upscale): the
`scenario-image-editing` skill. If a sibling skill named here is missing from your available skills,
load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs, and the input that triggers each:

| Job                       | Member line           | Trigger                                       |
| ------------------------- | --------------------- | --------------------------------------------- |
| Raster image from text    | base, Pro, Utility    | `prompt`, optional size and color fields      |
| Several seeded candidates | Flash                 | `prompt` + `numOutputs` + `seed`              |
| SVG from text             | SVG, Pro SVG          | `prompt`; the output asset is the vector file |
| Raster to SVG trace       | Vectorize and its Pro | one image; no prompt, nothing is generated    |

Three contracts at authoring time. Names and caps come from the live schema: re-read them each
session.

| Field         | Preset contract: base, Pro, Utility, Utility Pro, SVG, Pro SVG | Flash contract                                   |
| ------------- | -------------------------------------------------------------- | ------------------------------------------------ |
| Sizing        | `imageSize`: six presets (two squares, 4:3 and 16:9 each way)  | `aspectRatio`: 14 ratios from 2:1 to 1:2         |
| Outputs       | one per run, no count field                                    | `numOutputs` 1 to 6, each billed                 |
| Seed          | none                                                           | `seed`                                           |
| Background    | three numbers: `backgroundColorR`, `G`, `B`                    | `backgroundColor`: array of one `{r, g, b}`      |
| Palette       | `colors`: up to 10 `{r, g, b}`                                 | `colors`: up to 10 `{r, g, b}`, optional weights |
| Color weights | none                                                           | `weight` 0 to 1 on background and palette        |

The third contract is the tracer: one image (PNG, JPEG, or WebP, up to 20 MB) and `shapeStacking`.
The image field is `referenceImage` on Vectorize and `image` on Vectorize Pro. A source outside 256
to 4096 pixels per side or over 16 megapixels is resized to fit.

Tier notes:

- Pro, Utility Pro, and Pro SVG take the same fields as their standard siblings. They differ in
  size.
- Catalog sizes: about 1 MP on base and Utility, about 4 MP on Pro and Utility Pro (2048 by 2048 for
  a square). The SVG canvas is 1024 by 1024 for a square, and 2048 by 2048 on Pro SVG.
- Flash maps every ratio to about 1K pixels.
- Utility targets product shots, banners, and app promos. Its schema equals the base member's, so
  judge the difference on one same-prompt pair before routing a batch to it.
- `prompt` caps at 10,000 characters on every generator.

## Color is a parameter

Brand color goes in the color fields first and in the prompt second.

- `colors` is an array of objects even for one color: a bare value is ignored. All three channels
  are needed to define a color.
- The background has two shapes. Sending the Flash array to a preset member, or the three numbers to
  Flash, sets nothing.
- Flash weights are all or none: set `weight` on every palette color or on no color, and keep the
  sum at or below 1.0.
- The schema calls palette and background preferences, not exact fills. Check the result against the
  brand values. On an SVG, correct a fill in the file; on a raster, re-run or grade it.
- Hex codes go to RGB before the call: `#0B2A4A` is `{"r": 11, "g": 42, "b": 74}`.

## Prompting

The `prompt` field carries everything else, including the words to print and the exclusions, since
no negative field exists.

- **Photo and editorial.** Start short: subject, framing, background color. Add art direction only
  when the first result misses it: fabric, lighting direction, lens, depth of field, expression.
- **Illustration.** Name the style precisely: flat vector characters, bold graphic shapes, textured
  pencil sketch, ink sketch, soft storybook. Repeat the same style sentence across a set.
- **In-image text.** Write the exact wording in quotation marks and say where it sits. Proofread
  every word on the output. Fix a wrong letter in a design tool or in the SVG; a re-run changes the
  whole image.
- **Logos and marks.** State subject, mood, palette, and constraints, and ask for a simple mark that
  reads at small size. Keep to one or two visual elements: a crowded brief hides which idea works.
  Generate the mark alone with "no text", then typeset the brand name outside the model.
- **Sets.** No member takes a style reference, so a set holds through repetition: one object per
  run, the same style sentence, the same `colors`. Lay the pieces side by side, compare line weight,
  color, and shape language, and re-run only the pieces that drift.

Review marks and icons at thumbnail size and at large size, on a light and on a dark background.

## Two routes to an SVG

- **Native**: an SVG member draws vector paths from the prompt. Choose it when the brief starts from
  words.
- **Trace**: generate or receive a raster, then run a tracer on it. Choose it when an existing
  drawing must be kept shape for shape, or when a chosen Flash candidate is the approved design.

`shapeStacking` decides what the traced file is for. `hierarchical` (default) stacks overlapping
shapes, which suits screen use and later editing. `cut_out` gives every region to exactly one shape
with no overlap, for cutters, plotters, and multi-color print. Flat art with few colors and clean
edges traces into fewer shapes than a photo. At authoring time the standard tracer left wobbly edges
on a two-color emblem, and Vectorize Pro, at 2.6 times the price, traced them straight. Start with
standard, zoom in, and pay for Pro only when the edges need it.

Saving the file: at authoring time, `asset_download` with no format, and with `format` set to `svg`,
returned the SVG (`image/svg+xml`); `format` set to `png` returned a raster. The stored file from
`asset_get`'s `url` is the same SVG. Fetch either with `curl -L`, then open it and confirm it holds
paths.

## When to pick this family, when to look elsewhere

Hard limits, read from the schemas:

- An image must guide the result (product, face, style, layout, mask): no member accepts one. Run
  `recommend` with capability `img2img` and the user's own words, naming SVG when the output must be
  vector.
- Exact pixel dimensions, or a ratio outside the presets: only Flash goes past six shapes, and no
  member takes a width and height.
- Reproducibility or several candidates per run on a Pro, Utility, or SVG member: neither exists
  there.
- A transparent background: no field asks for one. Generate on a flat background, then cut it out
  with a tool from `scenario-image-editing`.

Two lanes exist for vector output. The purpose-built lane holds members that only write SVG, this
family's among them. The general-purpose lane holds frontier image models with an SVG output mode or
reference inputs. Do not assume either lane wins. Run `recommend` with capability `txt2img`, the
user's request in `prompt`, and the word SVG in it; follow its `next_step`. When two picks are close
and the output matters, run one same-prompt test on each and compare the files. Unattended, only
inside the task's budget or count; otherwise report both prices. For tracing, call `recommend` with
capability `img2img` and "vectorize to SVG".

A workable pattern when a real product must appear in an editorial photo: generate the photo here
with a generic stand-in object, then place the real product with an edit-capable model found through
`recommend` (`img2img`).

## Worked example: a two-color emblem delivered as SVG

1. `search` with `target="models"`, `query="recraft"`, `public=true`. Read the names and take the
   Flash member, e.g. `model_recraft-v4-1-flash-v2` (a live hit at authoring time: re-discover each
   session), and the standard SVG member. No hit: stop and report.
2. `model_schema_get` on both. Confirm which contract each one uses.
3. Draft on Flash. `model_run` with `dry_run=true` and
   `parameters={"prompt": "Flat vector emblem of a bluefin tuna leaping in a circle, bold graphic shapes, two colors, thick even outlines, centered, generous margin, no text.", "aspectRatio": "1:1", "numOutputs": 4, "seed": 11, "backgroundColor": [{"r": 250, "g": 246, "b": 238}], "colors": [{"r": 11, "g": 42, "b": 74, "weight": 0.6}, {"r": 232, "g": 93, "b": 47, "weight": 0.3}]}`.
   Unattended, run billed work only inside a budget or count the task states; otherwise report
   `creativeUnitsCost` and stop.
4. Run it with `wait=false`, then `jobs_wait` on the job id, re-called with `pending_job_ids` on
   timeout, never a second `model_run`.
5. `asset_display` the four candidates. Tighten the prompt if the mark is crowded.
6. Final on the SVG member with the preset contract:
   `parameters={"prompt": "<same prompt>", "imageSize": "square_hd", "backgroundColorR": 250, "backgroundColorG": 246, "backgroundColorB": 238, "colors": [{"r": 11, "g": 42, "b": 74}, {"r": 232, "g": 93, "b": 47}]}`.
   `dry_run=true` first: a different member prices differently. Same unattended rule as step 3, then
   run it and `jobs_wait` as in step 4. The SVG member has no seed, so it draws a new composition
   from the same brief. If one Flash candidate must be kept as drawn, trace that asset with a tracer
   instead (`referenceImage` or `image`, per its schema), with the same steps.
7. `asset_get` the output, fetch its `url` with `curl -L`, and check the file: paths present, fills
   close to the two brand colors, no stray shapes. `asset_display` to show it.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- `asset_get` the size or ratio and count the assets against `numOutputs`.
- SVG: fetch the file with `curl -L` from the `url` or `asset_download` and confirm it holds paths
  (`grep -c "<path"`).
- Colors: list the `fill` values in the SVG against the two brand colors, or take one look at a
  raster, only when the brief names brand values.

## Replaced members

| Replaced member            | Use instead            |
| -------------------------- | ---------------------- |
| Recraft V4.1 Flash (first) | the current Flash (v2) |
| Recraft V4                 | Recraft V4.1           |

## What you can control and keep consistent

- **Palette** (`colors`, up to 10 RGB values, weighted on Flash): steers every image of a set toward
  the brand colors (see "Color is a parameter").
- **Background color** (`backgroundColorR`, `G`, `B` on the preset members, `backgroundColor` on
  Flash): one backdrop across a set.
- **Same style sentence** (in the prompt): with no style input, a repeated style sentence plus the
  same `colors` holds a set of icons or illustrations.
- **Seeded candidates** (`seed`, `numOutputs`, Flash only): several takes to pick from, repeatable
  while drafting.
- **Trace instead of redraw** (Vectorize, `shapeStacking`): keeps an approved drawing shape for
  shape as SVG, layered for screen or cut-out for cutters.

## Related skills

- `scenario-ideogram`: when a logo or poster needs exact text on a transparent PNG.
- `scenario-image`: for what all image families share.

## Common mistakes

- Passing a reference image, a mask, or a style id to a generator: no such field exists. Route the
  job through `recommend` with capability `img2img`.
- Sending `seed`, `numOutputs`, or `aspectRatio` to a preset member, or `imageSize` to Flash: the
  two contracts share only `prompt` and `colors`.
- Passing one color object bare, or a color with a missing channel: it is ignored. Wrap it in an
  array and set `r`, `g`, and `b`.
- Weighting some palette colors and not others on Flash, or a sum above 1.0.
- Expecting the SVG final to match the Flash draft line for line: it is a new drawing. Trace the
  draft when the drawing itself is approved.
- Using `referenceImage` on Vectorize Pro or `image` on Vectorize: the names are swapped between the
  two tracers.
- Leaving `shapeStacking` at `hierarchical` for a cutter or plotter file: overlapping shapes cut
  twice. Use `cut_out`.
- Passing a raster `format` such as `png` to `asset_download` and expecting the SVG back: leave
  `format` off, or use `svg`.
