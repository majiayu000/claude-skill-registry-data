---
name: scenario-pruna-image
description: "Use when generating or editing images with Pruna's P-Image models on Scenario via MCP: text-to-image up to 8 MP, edits by instruction or mask, composites from up to 10 images, transparent cut-outs, a style reference, posters or packaging with exact in-image text, virtual try-on of garments on a person, or upscaling a still. Keywords: Pruna, P-Image 2, P-Image Edit, P-Image Ideogram, P-Image Try-On, P-Image Upscale, txt2img, img2img, inpaint, thinking, turbo."
license: MIT
---

# Scenario Pruna Image

## Overview

P-Image, Pruna's image family on Scenario, is five members:

- P-Image 2: text to image, and edits.
- P-Image Edit: instruction edits and composites.
- P-Image Ideogram: text and layouts.
- P-Image Try-On: garments on a person.
- P-Image Upscale: a larger still.

Every member returns one image per run. None exposes a negative prompt, an output count, or an
output format.

Treat `model_schema_get` as the contract. Rules below marked "to test" come from the provider's
guidance or from practitioner reports on related open-weight models, untested on Scenario at
authoring time: check the first output.

Connection and the core loop: see the `scenario` skill. If a sibling skill named here is missing
from your available skills, load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

The job decides the member (input names from the live schema):

| Job                                          | Member           | Inputs that trigger it                                                |
| -------------------------------------------- | ---------------- | --------------------------------------------------------------------- |
| Text to image, photoreal or with quoted text | P-Image 2        | `prompt`, `aspectRatio`, `megapixels`                                 |
| Text to image in the look of a reference     | P-Image 2        | `prompt`, `styleImage`                                                |
| One precise change, the rest kept            | P-Image 2        | one `referenceImages` entry, `precision: "high"` or `mask`            |
| Transparent cut-out                          | P-Image 2        | `background: "transparent"`                                           |
| Posters and layouts with exact words         | P-Image Ideogram | `prompt` holding the words, `thinking`, `imageSize`                   |
| Relight, restyle, swap text or outfit        | P-Image Edit     | `referenceImages` with the source first, plus `prompt`                |
| Compose one picture from several images      | P-Image Edit     | `referenceImages`, each called "image 1", "image 2" in `prompt`       |
| Dress a person in garments, optional repose  | P-Image Try-On   | `personImage`, `referenceImages` (garments), optional `referencePose` |
| Enlarge a still                              | P-Image Upscale  | `image`, `upscaleMode` with `target` or `factor`                      |

Both editors take up to 10 images. The catalog says P-Image 2 is less reliable at combining several
into one scene. It can also partly ignore relighting, many changes at once, or a change to text
already in the image: try P-Image Edit for those. Flat 2D illustration and busy scenes are weaker on
P-Image 2. Test notes and example prompts: [references/p-image-2.md](references/p-image-2.md).

Limits and dials at authoring time:

| Member           | Size                                                                 | Draft-to-final dial                  | Seed | Prompt rewrite                    |
| ---------------- | -------------------------------------------------------------------- | ------------------------------------ | ---- | --------------------------------- |
| P-Image 2        | ratio plus `megapixels` 0.25 to 8, or custom 256 to 3584 px per side | `mode`, `megapixels`                 | yes  | `promptUpsampling`, on by default |
| P-Image Ideogram | ratio plus `imageSize` 1K or 2K, or custom up to 2560 px and 6 MP    | `thinking`, five levels; `imageSize` | yes  | `promptUpsampling`, on by default |
| P-Image Edit     | `aspectRatio` only; default `match_input_image` follows image 1      | `turbo`, on by default               | yes  | none                              |
| P-Image Try-On   | person image size kept (`preserveInputSize`, on by default)          | `turbo`, off by default              | yes  | none                              |
| P-Image Upscale  | `target` 1 to 8 MP, or `factor` 1 to 8 per side capped at 8 MP       | `target` or `factor`                 | no   | no prompt field                   |

The first P-Image is superseded by P-Image 2: `search` still returns it, tagged Deprecated.

Member ids do not share one prefix, so confirm each with `search` instead of rebuilding it.

Facts an agent guesses wrong:

- With `aspectRatio: "custom"` on P-Image 2 or P-Image Ideogram, `width` and `height` are required
  and `megapixels` or `imageSize` is ignored.
- On P-Image 2, `aspectRatio` defaults to `match_input_image`: set a ratio for text to image.
- P-Image 2 `mask` and `precision: "high"` take exactly one reference image and need
  `mode: "quality"`. White marks the area to edit. The result keeps the image's size, scaled down
  above about 4.4 MP, and is billed at that size.
- P-Image 2 `styleImage` works for text to image only, never with `referenceImages` or
  `mode: "max"`, and ignores `megapixels`.
- P-Image 2 `background: "transparent"` is unavailable with `mode: "max"` or 8 MP.
- `dry_run` priced excluded P-Image 2 combinations without an error at authoring time (transparent
  at 8 MP, high precision in speed mode). Hold to the schema yourself.
- P-Image Edit needs at least one image: there is no text-only run.
- Every `prompt` caps at 2,048 characters.
- Image arrays stay arrays for one asset: a bare value is ignored.
- Variants are separate runs with different seeds. On P-Image 2, `creativity` sets how far seeds
  differ: 1 (default) gives a different image each time, 0.3 to 0.5 keeps characters and
  composition.

## Draft low, finish once

- **P-Image Ideogram.** `thinking` and `imageSize` both move the price, and the default `thinking`
  is `high`, so state the level on purpose. Provider guidance: `very low` and `low` for drafts
  (`low` shows artifacts and fails hard text), `medium` for everyday work, `high` at 2K or
  `very high` for difficult, dense, or small text, `very high` for hero assets only. On a vague
  prompt, `high` can add detail nobody asked for. Raise one step only when a named requirement
  failed.
- **P-Image 2.** Draft with `mode: "speed"` or `"cost"` (cheapest, may wait longer) at a low
  `megapixels`, then finish in `quality`. A run with references is billed at 1 MP or more, so going
  lower saves nothing. `max` takes 20 to 40 seconds longer. 8 MP is generated at 4 MP and upscaled.
  A size or mode change may give a different image on the same seed (to test).
- **P-Image Edit.** Keep `turbo: true` for a simple single change. Set `turbo: false` for
  composites, text edits, and restyles: the schema recommends it for complicated tasks.
  - No wording fixes an object's size. At authoring time "about one quarter of the image height"
    gave a bottle at 44, 28, and 10 percent, and "the whole closed bottle is as tall as the red
    armchair" gave 27 percent on one run and 12 on another. Ask once with a landmark, then measure.
    When the size is a requirement, do not re-roll: cut the object out, scale it, and paste it with
    a soft shadow onto the source photo locally.
  - Name only what image 2 really has: "keep the label" drew a label on a plain bottle.
  - The whole scene is redrawn: a 1152 by 864 photo came back at 1184 by 896 with furniture 2 to 5
    px off. When the rest must stay identical, paste the object's area over the source photo
    locally.
- **P-Image Try-On.** Each garment image adds cost. The schema advises against `turbo` with four or
  more garments, and recommends up to 6 garments although 11 are accepted.
- **P-Image Upscale.** Use it as a finisher on an approved image. Outputs of 5 MP or more cost more.
  `enhanceRealism` "can deviate more from the original", so leave it off when a face, a label, or a
  product must stay identical. The provider warns that both enhance switches amplify the flaws of a
  weak source. Feed the original file, never a pre-enlarged copy (to test).
- For a repeatable image on P-Image 2 or P-Image Ideogram, set `seed` and turn `promptUpsampling`
  off once the prompt is final: whether the rewrite is stable across runs is to test.

## Prompting by member

**P-Image 2.** Put exact words in double quotes and name the surface that carries them. Turn
`promptUpsampling` off to keep a detailed prompt as written. For an edit, call references "image 1",
"image 2", and state one change. Route dense layouts to P-Image Ideogram.

**P-Image Ideogram.** Put every word that must appear in double quotes, say where each block goes,
and keep the copy short with fewer and larger text elements. Leave `promptUpsampling` on for a
natural-language prompt and still quote the exact strings: a rewriter given no quoted text is
reported to invent names and dates (related model, to test). For dense or small text, move to 2K and
a higher `thinking` level. When one word stays misspelled across seeds, swap it for a simpler word
before rerolling (to test).

**P-Image Edit.** Provider formula: the modification, its target, then what is preserved.

- Write "Change [one thing]. Keep [identity, pose, lighting, background] identical." and repeat the
  keep line on every round.
- Make one change per run. Chain edits by passing each output back as image 1.
- For text, quote both strings: `Replace "OPEN" with "CLOSED", same letter style, size and place`.

- For several images, image 1 is the one edited and sets the ratio. Give every other image a role by
  number: "the person from image 1 wears the jacket from image 2".
- The provider documents 1 to 5 input images and the schema accepts 10. Images past the fifth are to
  test, so send the smallest set.

Practitioners report these on a related open-weight model, each untested on Scenario at authoring
time: check the first output.

- A bare "remove X" gets filled with new content. Describe the surface that remains: "a clean, plain
  dark green wooden panel with no letters".
- An element named in the prompt but absent from the source gets drawn, or its color leaks.
- For a full restyle, name the style first and end with "same pose, same layout, same framing". A
  list of objects to keep held those objects in the old style.

- An `aspectRatio` other than the source's is accepted, and the schema does not say whether the
  frame is extended, redrawn, or cropped. Test it before using it as an outpaint.

**P-Image Try-On.** Leave `prompt` empty for flat-lay or packshot garments. Set it only for garments
worn by a model or for multi-item photos, naming the color, the garment, and the image number. Send
one garment per category. The provider rates tops, outerwear, dresses, and bottoms as reliable,
underwear, headwear, neckwear, bags, and jewelry as moderate, footwear as variable, and eyewear,
gloves, handheld items, and stacked bracelets as unsupported. The person image caps the quality. At
authoring time, with `turbo: false` and the input size preserved, closures, base layers, and
metallic fabric were the usual failures: route those to a general-purpose editing model.

## When to pick this family, when to look elsewhere

Hard limits decide first:

- Mask, style image, and transparent output exist on P-Image 2 only.
- No size control on P-Image Edit beyond the ratio.

- No reference image on P-Image Ideogram.
- No edge, depth, or pose map on any member, except the pose image of P-Image Try-On.
- Crops, exact composites, and other tool-model edits: `scenario-image-editing`.

Each job then has two lanes. Purpose-built: a member with fixed inputs for the job (try-on, upscale,
text rendering). General-purpose: a frontier image model that generates and edits from many
references in one call. Call `recommend` with capability `txt2img` for generation or `img2img` for
edits, try-on, and upscaling, passing the user's own words, and let it order the candidates. When
two candidates are close and the output matters, run the same input on both and compare. Unattended,
only inside the task's budget or count; otherwise report both prices.

## Worked example: a product placed into a scene

1. `search` with `target="models"`, `query="p-image"`, `public=true`. Take the edit member, e.g.
   `model_p-image-editing` (a live hit at authoring time: re-discover each session). No hit: stop
   and report.
2. `model_schema_get` with that id: field names, the `turbo` default, and the ratio list.
3. `upload_asset` the scene photo and the product photo (see the `scenario` skill) for two asset
   ids.
4. `model_run` with that `model_id`, `dry_run=true`, and
   `parameters={"referenceImages": ["asset_scene", "asset_product"], "prompt": "Place the perfume bottle from image 2 on the marble counter in image 1, left of the sink. The whole closed bottle is as tall as the faucet beside it, with empty counter around it. Keep the bottle's shape and cap from image 2 exactly, with no label and no text added. Match the existing light of image 1, with a small contact shadow under the bottle. Keep everything else in image 1 identical.", "turbo": false, "aspectRatio": "match_input_image", "seed": 1}`.
   Unattended, run it only inside a count or budget the task states; otherwise report the estimate
   and stop.
5. Repeat `model_run` without `dry_run` and with `wait=false`, then `jobs_wait` with the returned
   job id, re-called with `pending_job_ids` on timeout, never a second `model_run`.
6. `asset_display` the result beside image 1. Check the scale, any invented label or text, and
   anything that moved in the scene. Wrong scale: resize the object locally, as above. Another fix:
   pass the output as the new image 1. One fix per run, `dry_run` first under the same unattended
   rule.
7. For a larger file, find P-Image Upscale the same way, `model_schema_get` it, and run it on the
   approved image with `{"image": "asset_result", "upscaleMode": "target", "target": 4}` and both
   enhance switches off, `dry_run=true` first, under the same unattended rule.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- `asset_get` the output size: Edit follows image 1's ratio, not its exact pixels.
- Look for text or labels on the object that image 2 does not have.
- Measure the placed object against the frame (bounding box height over image height) instead of
  trusting the prompt's fraction, only when the brief gives a size.

## What you can control and keep consistent

- **Numbered images** (`referenceImages`, up to 10, Edit and P-Image 2): each plays a stated role.
  On Edit, chaining outputs as image 1 holds a scene across changes.
- **Person, garments and pose** (`personImage`, up to 11 garments in `referenceImages`,
  `referencePose`, Try-On): one person dressed in each outfit, or reposed.
- **Masked or precise edit** (`mask`, `precision: "high"`, P-Image 2): everything outside the edit
  is kept.
- **Look and variation** (`styleImage`, `creativity`, P-Image 2): one style across text-to-image
  runs, and how far seeds differ.
- **Text care and repeatability** (`thinking`, `seed` with `promptUpsampling` off, Ideogram): trade
  speed for layout and spelling, then fix the final prompt.

## Common mistakes

- Picking the Deprecated first P-Image from `search`: use P-Image 2.
- Sending two references with a `mask`, or a mask outside `mode: "quality"`.
- Upscaling a rejected image to rescue it: the upscaler does not fix a weak source.
- Writing a prompt for flat-lay garments on P-Image Try-On, or sending eyewear, gloves, or handheld
  items.
