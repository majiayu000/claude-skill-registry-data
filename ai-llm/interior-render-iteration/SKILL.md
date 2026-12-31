---
name: interior-render-iteration
description: Refine an AI-generated interior image one change at a time — keeping the room, camera, materials and light that already work — by writing a controlled edit or inpainting prompt with explicit keep and change lists. Use when someone has an interior render or AI image that is close but wrong (light, proportions, furniture, materials) and asks to fix, tweak, iterate, edit or adjust it without regenerating from scratch.
license: CC BY 4.0
section: Visualisation and rendering
tags: rendering, interior, iteration
updated: 2026-12-07
source: construction-prompts/prompts/04-visualisation-and-rendering/02-interior-render-iteration.md
---

# Interior render: iteration prompt

The first interior image is close but wrong — the light, the proportions or the materials — and you want
to change one thing at a time rather than regenerate from scratch.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can. If the user can share the image, look at it and describe what you see before
asking.

- **The room** — What type of room, and roughly how big?
- **What is right** — What must stay the same (layout, camera, mood, a material, a piece of furniture)?
- **What is wrong** — What needs to change, in the user's words.
- **Light** — Where the light comes from (windows, which side) and what lighting should stay.
- **Image tool** — Which generator or editor, and whether it supports inpainting, masks or image editing.

## Instructions

1. Turn "what is wrong" into at most three specific changes. If the user listed more, ask which three
   matter most: changing everything at once loses the parts that already work.
2. Choose the method the tool supports:
   - **inpainting or a mask**, when the change is local (a sofa, a light fitting, a floor finish): write a
     prompt for the masked area only;
   - **image-to-image at low strength**, when the change is global but mild (colour temperature, time of day);
   - **an edit instruction**, for conversational editors ("change only the floor to light oak; keep everything else").
3. Write the prompt with an explicit keep list and change list, and keep the room's scale cues: ceiling
   height, door height, furniture size, and one consistent light direction.
4. Add the avoid list: text, logos, fisheye distortion, duplicated furniture, furniture floating or
   cut by walls, impossible joinery, light from two directions.
5. Suggest what to check in the result before accepting it.

## What good output looks like

- Only the requested things changed, which is how you keep a client-approved image recognisable.
- Realistic daylight behaviour for the room type and time: a north-facing office at noon should not
  look like a sunset.
- Believable scale cues — door heights, furniture, ceiling grid — because that is what clients
  subconsciously judge.

## Follow-ups

- "Now produce the same room in late afternoon with the blinds half closed."
- "Give me the same image with a wider camera and the ceiling visible."
- "Describe the changes a client is most likely to ask for based on this image."

## Worked example

[examples/hotel-room-fix.md](examples/hotel-room-fix.md) — fixing the scale and light in a hotel room image.

## Guardrails

Keep an approved version of any image a client has signed off, so an iteration cannot overwrite the
record. Never present an interior image as a specification of finishes — schedules and
specifications govern, not pictures.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
