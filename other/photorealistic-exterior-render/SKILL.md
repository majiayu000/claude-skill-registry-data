---
name: photorealistic-exterior-render
description: Write an image-generation prompt for a photorealistic architectural exterior — building, materials, camera, light, season and context — tuned for Midjourney, DALL-E, Stable Diffusion, Flux or similar, with variants and a negative list that removes the usual AI artefacts. Use when an architect, designer or developer wants an exterior render, architectural visualisation, façade study, marketing image or "make this building look real" prompt, especially before a proper 3D render exists.
license: CC BY 4.0
section: Visualisation and rendering
tags: rendering, visualisation, marketing
updated: 2026-12-07
source: construction-prompts/prompts/04-visualisation-and-rendering/01-photorealistic-exterior-render.md
---

# Photorealistic exterior render prompt

You need a client-ready exterior visual quickly, before the model is advanced enough for a proper render,
or to explore a façade direction.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can. Suggest sensible defaults for camera and light, and say they are defaults.

- **The building** — Type, number of storeys, overall shape.
- **Materials** — Cladding, glazing, roof, and the colours.
- **The view** — Where the camera is (street corner, across a park, from above), and what the image must
  show.
- **Light and time** — Time of day, weather and season.
- **Context** — Neighbours, street, landscape, and how much of it should be visible.
- **People and activity** — Busy, quiet, or empty.
- **Image tool** — Which generator, and whether there is a reference image, a massing model or a
  screenshot to start from.

## Instructions

1. Use [the prompt template](templates/prompt-template.md) and fill each slot from the user's answers.
   Use the words in [the material vocabulary](references/material-vocabulary.md) rather than vague ones
   ("charcoal standing-seam zinc", not "dark metal").
2. Choose camera and light from [the camera and light guide](references/camera-and-light.md): an eye-level
   view at 24 to 35 mm with level verticals unless the user wants otherwise.
3. Adapt the syntax to the tool: weighted terms and a negative prompt for Stable Diffusion, plain
   sentences for DALL-E and Flux, parameters such as aspect ratio for Midjourney. If the tool is not
   given, write plain sentences and say how to adapt them.
4. If the user has a massing model, a sketch or a screenshot, tell them to use it as an image reference
   or a ControlNet input and to describe only materials, light and context in the prompt. Geometry from a
   reference is far more faithful than geometry described in words.
5. Return the main prompt, a negative prompt or "avoid" list, and two variants that each change one
   thing (time of day, or the camera position).

## What good output looks like

- Reads as a photograph, with believable light direction and no geometry that would embarrass you in
  front of an architect.
- Shows context — a building in a void is a diagram, not a visual.
- Is close enough to the design intent that you can use it to have a conversation, not to prove
  anything.

## Follow-ups

- "Same building, dusk, interiors lit, wet paving, people arriving, warmer palette."
- "Same view at eye level from the street with more of the neighbouring context visible."
- "Change the cladding to a lighter brick and keep everything else the same."

## Files in this skill

- [templates/prompt-template.md](templates/prompt-template.md) — the slots, in the order generators weight them.
- [references/camera-and-light.md](references/camera-and-light.md) — lens, height and light choices, and what each says.
- [references/material-vocabulary.md](references/material-vocabulary.md) — precise words for cladding, glazing and landscape.
- [examples/brick-and-timber-housing.md](examples/brick-and-timber-housing.md) — a worked example with two variants.

## Guardrails

Never present a generated image as a representation of what will be built. Label it clearly as an
illustrative visual, keep it out of planning submissions and contracts, and check that no
generated image contains a real building, brand or person that creates a rights problem.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
