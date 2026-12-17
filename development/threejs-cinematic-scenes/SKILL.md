---
name: threejs-cinematic-scenes
description: "Turn a reference image into a cinematic real-time three.js scene or trailer: film-lens post chain, golden-hour atmosphere, volumetric clouds, hero materials, shots cut to music, sound, testing, offline 4K render and publishing."
---

# Cinematic three.js scenes from a reference image

Use this skill when someone gives you a picture (a frame, a concept painting, a photo, an AI image) or describes one and
wants it **alive in three.js**: a landscape with a hero structure, a vehicle, life, weather, maybe a short trailer cut to
music. The target is a frame that reads as **filmed through a cine lens**, not "rendered by a game engine".

Every number in this skill was tuned on real productions built over many review rounds with a director: the daylight
trailer *Last Autumn on Earth* (64 s, 12 shots, three.js r187) and the night trailer *Last Harbor* (56 s, 10 shots: a
domed station above a cloud sea, matched to its reference by measurement). Start from these values, not from three.js
defaults. The full source of both ships with this skill in the repository
(`github.com/michaelheina/threejs-cinematic-skill-for-agents`, folder `example/`) — lift modules from it. Live:
https://www.michaelheina.com/lab/last-autumn-on-earth/ · https://www.michaelheina.com/lab/last-harbor/

**Reference files** (read the one you need, when you need it):
| File | Covers |
|---|---|
| `references/post-chain.md` | MSAA, AO, volumetrics, DOF, depth-aware motion blur, bloom, streaks, god rays, film pass, grade, grain |
| `references/sky-clouds-atmosphere.md` | atmosphere chunk, volumetric clouds, second deck, cirrus, storm, a cloud sea below the camera, light from jets in clouds, horizon blaze, cloud shadows, god-ray checklist |
| `references/terrain-vegetation.md` | terrain mesh, baked light, strata, snow, ground scrub, trees, leaves |
| `references/hero-materials.md` | hero structure, weathering, rust, an art-directed wear patch, station detail, metal without glare, beacons and lamps |
| `references/vehicles-life.md` | vehicles, characters, cloth, shadow of a moving hero, flames, jets into clouds, distant traffic, dust, birds, dust devil |
| `references/trailer-music-sound.md` | shot table, end card, music clock, ambience |
| `references/page-ui-delivery.md` | loader, controls, mobile, publishing, versions |
| `references/testing.md` | headless tools, A/B, motion checks, matching a reference by measurement, debug params |
| `references/ai-reference-loop.md` | using image models as art director |
| `references/offline-render.md` | frame-by-frame 4K render and encode, auto-render page, re-rendering only the tail, deliverables |
| `references/lessons.md` | bug catalogue: symptom → cause → fix |

---

## How to use this skill (for the person asking)

Works with any coding agent that can run code and look at images: Claude (claude.ai with skills, Claude Code),
Codex, Cursor and similar.

- **Claude Code**: copy this folder to `~/.claude/skills/threejs-cinematic-scenes/` (or `.claude/skills/` in a project).
- **claude.ai**: Settings → Capabilities → Skills → upload the zipped folder.
- **Codex / other agents**: put the folder in the repo and add to `AGENTS.md`:
  `For cinematic three.js work follow skills/threejs-cinematic-scenes/SKILL.md and its references.`

Then attach an image and ask, for example:

> Recreate this image as a cinematic real-time three.js scene using the threejs-cinematic-scenes skill.
> 21:9, golden hour, slow camera push-in, film grain. Deliver one HTML page.

> Using the cinematic skill, turn this concept art into a 40-second trailer with 8 shots cut to music.

> Here is my scene — run the skill's look-dev audit and fix what makes it look like a game.

Useful things to say up front: aspect ratio, still vs. camera move vs. trailer, length, whether there is music, where it
will be published, the hardware it must run on (phone? laptop?).

---

## Agent rules (read before coding)

1. **Look before you claim.** Render a check frame after every change and actually look at it (headless Chrome +
   SwiftShader works: `references/testing.md`). Numbers lie; crops don't.
2. **Never overwrite a version.** Snapshot `src` + build into `versions/vN/` before every risky change; each review round
   is a new version (v2, v3, 3.1, 3.2 …). Keep the version the client approved as the *base*.
3. **Always show before/after**: same camera, same time, labelled crops stacked old over new. Contact sheets at 640 px hide
   subtle changes; crop.
4. **Ask only what decides the build** (still or trailer, length, music, aspect). Otherwise start, and send a short look
   brief in 5–8 lines with the first frame.
5. **The look lives in post and light, not in polygons.** Build the full post chain on day one.
6. **Every animated thing is a pure function of trailer time `T`** (seekable, loopable, renderable frame by frame).
7. **Artifacts only appear in motion** (motion blur ghosts, flicker, shimmer): verify with stepped frame sequences at a
   real `dt`, never only with stills.
8. Reply in the user's language; code comments and on-screen UI in English unless asked otherwise.
9. **Check the build you ship is the build you approved**: build-time substitutions (look variant, version tag) must be
   verified in `dist/` before a render or a publish — a wrong key silently falls back to another look.
10. **Show the final video to the user before publishing it anywhere.**

---

## The order of work

1. **Read the reference** (§1) → look brief.
2. **Scaffold** with the full post chain (`references/post-chain.md`).
3. **Block the world at the hero camera**: terrain + sky + atmosphere + sun → hero → vegetation → life (birds, dust,
   leaves). Check frame after each layer.
4. **Match the reference side by side** (reference | render). Fix composition, sun side, haze, palette.
5. **AI-reference loop** (optional, very effective): render 4–5 key frames, send them to an image model as
   image-to-image "make this a live-action film still, keep the composition", list the differences, implement them.
   See `references/ai-reference-loop.md`.
6. **Shots** (§5) → **music + sound** (`references/trailer-music-sound.md`) → **UI** (`references/page-ui-delivery.md`).
7. **Verify motion** (§9), then publish; optional offline 4K render (`references/offline-render.md`).

---

## 1. Reading the reference

Write down before coding:
- **Aspect**: deliver 21:9 letterboxed inside a 16:9 stage (the bars carry the UI).
- **Lens**: vertical FOV — wide 35–40°, normal 24–30°, long 12–18°. Long lenses magnify mid-distance terrain facets.
- **Sun**: azimuth and elevation from shadows and rims. Two looks that work:
  - *Daylight*: ~34° up, behind the camera to one side.
  - *Golden hour* (strongest): **12–15° up, behind the hero** for most shots → rim light, rays fanning behind the
    hero, backlit dust and glowing leaves.
- **Derive light colour from sun height** (transmittance through a spherical atmosphere: Rayleigh, Mie ×1.8 for dust,
  ozone) instead of hand-tinting. At 13° the sun ≈ `(1, 0.76, 0.47)` vs `(1, 0.93, 0.80)` at 34°.
- **Atmosphere**: haze colour (blue-grey away from the sun, warm only toward it), cloud types, storm or clear.
- **Grade**: where warmth and saturation sit. Avoid a global sepia: warm highlights, cool shadows (§3).
- **Scale cues**: people ~24 px tall, cables, railings, windows.
- **Hero vs background**: hero gets geometry + shader detail; everything else silhouette + atmosphere.

## 2. Project scaffold

```
src/   index.html main.js core.js glsl.js post.js sky.js terrain.js flora.js fauna.js boids.js
       <hero>.js trailer.js music.js ambience.js world.js render.js
tools/ build.mjs cams.mjs seq.mjs flick.mjs      dist/ index.html + audio      versions/vN/
```
- three.js from a CDN import map (r187+), bundle with esbuild (`external: ['three']`), inline into one HTML file.
- `core.js`: fullscreen-pass helper, half-float targets, a **shared uniform object `U`** and **`patch(mat)`** that binds
  `U` into every material via `onBeforeCompile` with a unique `customProgramCacheKey`. **Every material goes through
  `patch()`** — an unpatched material compiles the stock fog chunk against the replaced one → NaN black blocks.
- **Replace three's fog chunks** with your atmosphere (haze, height fog, cloud shadows on every material), and **clamp
  pixel luminance to ~14 before the MSAA resolve** (single-pixel glints become flickering streaks otherwise).

## 3. The look (summary — full code in `references/post-chain.md`)

Scene MSAA×4 (sky drawn inside it) → SAO (fixed noise) → volumetric shadowed in-scattering (½ res) → exposure adaptation
→ DOF with oval anamorphic bokeh + edge softness → **depth-aware** reprojection motion blur → bloom → anamorphic streaks
+ ghosts (subtle) → light shafts → film pass (distortion, CA, halation, Hable, grade, vignette, grain).

Grade that reads as film, not sepia (v3.7):
```glsl
col *= mix(vec3(0.98,1.0,1.03), vec3(1.045,1.0,0.91), smoothstep(0.12,0.70,l)); // warm only mids/highlights
col  = mix(col, col*vec3(0.90,0.985,1.10), (1.0-smoothstep(0.0,0.38,l))*0.65); // cool shadows
col  = col*(1.0-0.012) + vec3(0.009,0.010,0.012);                               // a breath of black lift
col  = mix(col, col*col*(3.0-2.0*col), 0.50);                                   // S-curve
col  = mix(vec3(luma), col, 1.10);                                              // +10 % colour
```

## 4. World recipes (details in references)

- **Sky and clouds** → `references/sky-clouds-atmosphere.md`: raymarched cumulus into a per-shot sky buffer, octave
  multiple scattering, merged cloud masses, a second altocumulus deck, cirrus, cloud shadows, storm per shot, god rays.
- **Terrain** → `references/terrain-vegetation.md`: log-polar mesh around the hero, baked sun shadow, strata, snow line,
  footprint-faded detail; vegetation with alpha-to-coverage and crown self-shadowing.
- **Hero materials** → `references/hero-materials.md`: panels, weathering, rust bleeds, **metal without blown glints**.
- **Vehicles, characters, life** → `references/vehicles-life.md`: deterministic paths, raymarched afterburner, dust, cloth,
  boids, falling leaves, dust devil, roadside scrub, a shadow map that follows the vehicle.

## 5. Camera language

Every shot: `{ name, dur, fov, dof:[K, focus, maxPx], mb?, punch?, tint?, vol?, shaft?, hand?, cam(u, ctx) }`.
- Constant-speed moves, cut mid-motion; rack focus linearly **in dioptres**; focus breathing `fov *= 1 − 0.12/focus`.
- Operator's hand: slow unrelated sines + tremor, ±5 cm, look 0.42 %, roll 0.2°, × per-shot `hand` (chase 1, finale 0.15).
- Close foliage in front of the lens: **defocus it hard** (`dof [120, 140, 24]`) — sharp near leaves read as polygons.
- Dolly-zoom finale: pull back while the lens tightens; the hero holds size while the world swells.
- Telephoto at hills 1–3 km shows mesh facets: frame far ranges at 6–10 km through haze, or go wider.
- A shot that follows a moving subject (a flock, a vehicle): put the camera on the line from the landmark through the
  subject, so the landmark is always behind it whatever the simulation did; time the subject's path so it passes the
  sunlit side then (lit birds against a dark sky read; birds against a grey storm vanish). Predict the subject's position
  at the shot's world time for the sky window, with a margin — the boot-time pose gives a seam.

## 6. Trailer, music, sound, UI, delivery

See `references/trailer-music-sound.md`, `references/page-ui-delivery.md`, `references/offline-render.md`.
Cut to bars (60 BPM → 4 s); put the most spectacular move on the climax; audio clock is the master clock; end card fades in
from black after the last hit.

## 7. Testing

`references/testing.md`: headless Playwright + SwiftShader tools (`cams.mjs` stills by trailer time, `seq.mjs` stepped
sequences with motion blur, `flick.mjs` flicker maps), URL debug params, A/B procedure, false-colour masks, and the
**bug catalogue** (`references/lessons.md`) — read it before shipping: most "looks fake" problems are already in it.

---

## Defaults cheat-sheet

| Thing | Value |
|---|---|
| Picture | 21:9 in 16:9 stage, MSAA 4, HDR half-float, ≤1.45 MP, DPR ≤ 2 |
| Sun (golden hour) | 13° up, behind the hero, colour from transmittance |
| DOF | `[30, focus, 11]`, 56 samples, oval 0.6, edge blur 10.5 px; near foliage `[120, f, 24]` |
| Motion blur | reprojection, 16 taps, **depth-aware gather**, 70 px max, shutter from **smoothed dt**, per-shot ×1–4.2 |
| Streaks / ghosts | 0.085 / 0.014, threshold 1.9, clamp 14, temporal 0.14 s |
| Lens | distortion 0.085, CA 0.0034, film grain 0.05 (size 1.35) |
| Grade | Hable ×1.9, warm highlights / cool shadows, lift 0.01, S-curve 0.5, sat 1.1 |
| Haze | away from sun `(0.60,0.67,0.75)`, toward sun warm `sa²`, ×0.92; uniform density 0.36e-4/m |
| Volumetric pass | ½ res, 36 steps, 4.5 km, dust 0.6e-4/m · 350 m, per-shot `vol` (0 in a chase into the sun) |
| God rays | ¼ res, 40 samples, decay 0.955, sky only; per-shot ramp e.g. `shaft:[1.6,2.8]`, `shth:0.8` |
| Clouds | 4 scattering octaves (a×0.52, b×0.38, c×0.55), erosion 0.40, billow tile 10.4 km, alto deck 7.3 km |
| Metal hull | metalness 0.55, roughness ×0.6, env 1.9, glint soft-knee `s/(1+s/3.2)`, grazing spec ×0.3 |
| Pixel clamp | 14 (in the atmosphere chunk, before MSAA resolve) |
| Crown shadow | `mix(0.24, 1, exp(−2·tl))` |
| Hand-held | ±5 cm, look 0.42 %, roll 0.2° × per-shot hand |
| Night grade (Last Harbor) | teal shadows `×(0.82,1.05,1.04)`, black point 0.0022, gamma 0.90, S-curve 0.68, colour ×1.30, exposure 1.75 |
| Cloud sea under the camera | slab −620…520 m, ½ res, ≤190 steps, tops 185/235/285 m (soft-min), coverage ≥ 0.6 near the hero, TAA 0.88 |
| Jets' light in clouds | `4.2/(1+d²/55²) + 0.08·e^(−d/140)`, colour `(0.30,0.56,1.0)`, haze ×`mist` per shot |
