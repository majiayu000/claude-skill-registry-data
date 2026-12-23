---
name: blender-look
description: Defaults that make a Blender still or scene look finished on the first try (what it is made of, framing the place, light in layers, real materials, dressing, Cycles render and a look before done). Use before writing or changing any Blender Python (bpy) model, scene or render.
---

# Blender look: defaults, not rules

Tested 2026-12-16: on three new prompts (a guitar on a stage, a kitchen table in the morning, an old car in a
garage), the person judging preferred the builds that followed these defaults over plain builds in all three. A longer guide with
forced rules (house toon shading, fixed engine camera, dim pooled light, required wear) lost to plain builds, so
keep these as defaults, never as forced rules.

Defaults that make a Blender still or shot look finished without anyone asking for "add snow, use oak".
They are starting points. Where the request, the project's own style notes or your own eye says otherwise,
do that instead. Nothing here is tied to one subject: apply it to any object or scene.

## 1. Decide what it is before you model
- Ask what the real thing is made of, how old it is and where it lives. "A piano" could be a lacquered
  upright in a living room or a plastic stage keyboard; pick the one the request implies and say it in one
  line at the top of the script. Pick materials from that answer (real wood species, real metal, real
  plastic), not from a generic "wood" or "metal".
- If the project already has a style or a studio setup (a style file, a kit script, an engine), build inside
  it and keep its look. Use the defaults below only where it is silent.

## 2. Frame the place, not only the object
- Show the subject in its setting: the subject fills about half to two thirds of the frame height, and the
  rest shows where it lives (a wall, a window, a shelf, a floor that meets a wall). No endless void, no plain
  grey floor running to the horizon.
- Put at least one light source of the setting in frame or just off it (a window, a lamp, a sky, a sign),
  so the light has a reason.
- Lens: 35-50 mm for objects and tables, 18-28 mm for rooms and first-person views. Camera a little above
  the subject's middle, looking slightly down; avoid dead-front and dead-top views.
- Depth of field: focus on the subject, f/2-4 so the background stays readable but softer. Never so shallow
  that the setting turns to mush.
- Nothing large and dark in the frame's foreground unless it is the point.

## 3. Light in layers, warm against cool
- Key: one motivated light (a practical in the scene, the sun, a window), soft (area light or a lamp with a
  real size), from the side or three-quarters, never from the camera.
- Counter colour: a second source of the opposite temperature from the setting (cool window or sky against
  a warm lamp, or the reverse), weaker than the key.
- Fill: a weak large area light opposite the key so shadows are dark, not black.
- Rim/back light: a small light behind the subject so its outline separates from the background.
- Bounce: a very weak warm light low and in front, so the bottom of the frame is not dead.
- Practicals (bulbs, screens, lamp glass) glow with emission; their own mesh casts no shadow.
- Haze, dust or particles only when the setting has air you would see (a beam of light, a dusty room, a
  stage). Keep it thin: the darkest parts of the frame stay dark.

## 4. Materials that read as real
- Physically based Principled BSDF. Metal is metallic 0.8-1.0 with roughness 0.2-0.4; painted and plastic
  surfaces are non-metallic; varnished wood and lacquer get a clear coat (0.3-0.6).
- Real colours: woods are darker and less orange than they look in your head; avoid fully saturated colours
  except on small accents.
- Subtle procedural variation on every large surface (noise in colour and roughness, grain along the right
  axis), low contrast. Bevel every hard edge so it catches a highlight.
- Age only where the request says old or used, and then where hands and feet touch it (edges, corners,
  handles), not as an even overlay.

## 5. Dress the setting
- 3-6 props that say who uses it and when (a mug, papers, a coat, tools of the trade), grouped, not spread
  evenly. They are smaller and quieter than the subject.
- Fill the background's structure (panelling, a shelf, a print, a window frame) so every part of the frame
  has something, even if it is dim.

## 6. Render and look
- Cycles, 96-128 samples, OpenImageDenoise. AgX view with "Medium High Contrast" (Standard if the project's
  previews use Standard). Exposure so the subject sits in the middle tones and the key's brightest spot is
  just below clipping.
- Light bloom on practicals only, small.
- Look at the render before you call it done: subject clear at phone size, nothing important lost in black,
  no large area blown to white, the setting readable.
- At most 3 looks, each on a small preview (about 768 px on the long edge, 16-32 samples, denoised), then one
  full-size final render with the settings above. Each look costs context, so fix everything you saw before the
  next preview. If it still isn't right after the third look, stop: render the final anyway only if it's close,
  and say under "Not checked:" what is still off and what you would try next, instead of looping.
- If it moves, stills don't prove it. Use one of the 3 looks on a small sheet of consecutive frames around the
  action, and run `scripts/motion_check.py` from this skill's folder: it measures foot slide, ground gap, rotation spikes
  and the loop seam (it renders nothing, so it isn't a look). How to run it, limits, sources and the F-curve API note:
  `~/.claude/donewell/kit/guides/blender.md`, "If it moves".

## 7. Notes from the tests
- First-person shots: the camera stays at the player's eyes. Pulling it back to show more room turns the arms into
  long sticks; show the room by what is in front of the player instead.
- A scene tuned for EEVEE looks foggy and washed out in Cycles: its volume haze needs roughly a sixth of the
  density, and the exposure a little lower.
- A very shallow depth of field (f/1.2) reads as blurry; f/2-4 keeps the setting readable.
