---
name: cartoon-shorts-kit
description: Make vertical 55-70 s story shorts (1080x1920, 30 fps) of flat 2D "card" characters inside a detailed painted 3D world, with narration, word-by-word subtitles, very quiet music and sound effects on the frame, rendered with three.js inside Remotion. Use it when the user asks for a cartoon short or vertical video with 2D characters in a 3D world, a history or science fable told as a short, an idea or a script for one, or says "use the cartoon shorts kit".
---

# Cartoon shorts: 2D card characters in a painted 3D world

The short is a small fable about something real: a hook that tells what someone did, one big exaggeration, an ending that
loops into the first frame. The characters are flat cards (the face always looks at the camera) with a 3D skeleton under them;
the world is built in code with three.js and turned into video by Remotion, frame by frame.

**Be honest with the user.** This is not a magic button. The first short made with this kit will look like the example scene,
not like a channel's thirtieth video. The checkers only WARN: they measure and say PASS or FAIL, they never fix anything.
If something fails, show the failing line and the number; never invent a fix you have not tested.

## Working rules (they save usage and rounds)
1. Read only the reference for the step you are in. Never read the whole kit or the same file twice.
2. Files over ~300 lines: `grep -n` and line ranges, never the whole file.
3. Do not rewrite `kit/`. Copy `examples/pirate_ship/` to `shorts/<name>/` inside the working copy (same depth, so the
   `../../kit/` imports keep working) and change only your video's files. If the character system itself needs a change,
   explain it and ask first.
4. Never open a frame at full resolution: make a contact sheet ~800 px wide and look at it once; crop only the detail you judge.
5. Measure before looking: run the checkers first; look at the image when a number fails or for the final review.
6. Logs go to a file; show only `tail -5` plus `grep -iE "error|warn"`. Nothing that prints more than ~40 lines.
7. Tests at 540x960 (`--scale=0.5`). One final render per language.
8. One review pass at the end, no QA loops. Fix what is serious, re-render only if needed, deliver.
9. The only plan document is the production sheet (`references/production_sheet.md`).

## One builds, one judges · notes become tests
- **Never judge your own work.** After each piece (the set still, each block of shots, the final cut), a separate reviewer
  looks at it: a subagent with a fresh context in Claude Code, or a second model if the user has one. It compares the
  picture with the spec, the production sheet and the measured targets in `references/`, and sends back ONE list of fixes.
  The builder fixes that list; at most two rounds per piece.
- **Every note from the user becomes a test.** Write it as a numbered rule in `shorts/<name>/RULES.md` and, wherever it can
  be measured, as a check in that short's `checks.ts` that prints PASS or FAIL. Run every check before you call anything
  finished, and never say "done" on a FAIL.

## The four stops with the user (and no more)
1. **Idea** (end of step 1). 2. **Script + voice** (end of step 1): the user approves the script and records the voice.
3. **The set still** (end of step 3): one still of the set, approved before anything is animated.
4. **The final video** (step 8).
Between stops, decide with the references and keep going.

## What is in the folder
| Path | What for |
|---|---|
| `references/script.md` | idea recipe, script formula, the G checklist |
| `references/production_sheet.md` | one row per sentence: action, face, camera, transition |
| `references/look_and_light.md` | measured look targets, light per place, ink, set detail |
| `references/character_sheet.md` | the measured character: proportions in head widths, line, colour, shading, movement |
| `references/character_techniques.md` | face shade that follows the light, clothes on a cylinder, skeleton with planted feet |
| `references/acting_and_poses.md` | poses, faces, emotions, chain reactions, the big exaggeration |
| `references/camera_and_cuts.md` | lens, movement, hook, transitions, loop |
| `references/sound_and_subtitles.md` | voice, word timings, sound, subtitles, languages, delivery |
| `references/known_errors.md` | symptom → cause → fix |
| `kit/character/` | the character system (`build.ts`, `skeleton.ts`, `motion.ts`, `paint.ts`, `hats.ts`, `props3.ts`, `debug.ts`) |
| `kit/` | set toolkit: `light.ts`, `sea.ts`, `ink.ts`, `painted_wood.ts`, `materials.ts`, `builder.ts`, `rope.ts`, `cloth.ts` |
| `examples/pirate_ship/` | a complete 10 s shot to copy: set, lights, cast, acting, camera, checks |
| `checkers/` | `camera_check.ts`, `contacts.ts` (no render needed); `flaw_scan.py`, `hit_scan.py`, `cam_dump.cjs` (on renders) |
| `audio/` | `voice_prep.py`, `sound.py`, `sfxlib.py`, `loudness.py` |

## The flow

### Step 0. Environment (always first)
- **Work in the user's working copy, never inside the skills folder.** The working copy is a folder with this kit's
  `package.json`, `kit/` and `examples/` (the README calls it `my-shorts`). If the current folder is not one, ask the user
  where to make it, copy this skill folder there (without `node_modules/`, `public/` and `out/`) and run the setup in it.
- Setup, once per working copy: `npm install`, `npm run fetch-assets` (free CC0 skies and one texture), `npm run typecheck`
  (must say nothing) and `npm run check` (must end in `RESULT: PASS`). On Windows PowerShell type `npm.cmd` / `npx.cmd`
  if `npm` is blocked ("running scripts is disabled").
- Each short lives in `shorts/<name>/` (a copy of `examples/pirate_ship/`). Its commands:
  `npx remotion studio shorts/<name>/index.ts`, and for its checks
  `npx esbuild shorts/<name>/checks.ts --bundle --platform=node --outfile=out/checks.cjs --log-level=error && node out/checks.cjs`.
- The first render downloads Remotion's browser (Chrome Headless Shell, ~125 MB) once. If it cannot: `npx remotion browser ensure`.
- Sound and video checks need Python 3 with `numpy scipy pillow` and `ffmpeg` on the PATH.
- If this environment cannot render (no Node, no browser), say so plainly: idea, script, production sheet and code can still be done here; the render runs on the user's computer.

### Step 1. Script → `references/script.md`
- Idea: a real mechanism with a spectacular or ridiculous side. Check every fact of "the truth" with a search; if a fact does not hold, drop it or change idea.
- Script: hook "He + past-tense verb", ~205-235 words, one big exaggeration, an ending that loops into the first frame. Count the G list with numbers before showing it.
- Mostly narrator: 0-4 short lines from characters, never a conversation.
- **Stops 1 and 2.** The user records or generates the voice; the kit does not make voices.
- `python audio/voice_prep.py take.mp3 --out voice_en.wav --lang en --text script.txt` gives the clean voice and `words.json`. The word times are the clock of everything: beats, mouths, sound effects, subtitles.

### Step 2. Production sheet → `references/production_sheet.md`
- One row per sentence: what the character does (one complete action), a face to camera in every beat, something happening every second, the camera move, the transition.

### Step 3. The set, with an approved still → `references/look_and_light.md`
- Write the set's level spec first: every part with its detail, materials, lights and living elements. Then build it complete, once. Never build a basic version to improve later.
- Build it from functions you can reuse (see `examples/pirate_ship/ship.ts`, `world.ts`, `props.ts`): `Builder`, `paintedWood`, `Ropes`, `cloth`, `inkOutline`, `Sea`.
- Light: one preset per time of day (`examples/pirate_ship/lights.ts`): a strong warm key with a crisp shadow, a blue fill, a painted sky over a free HDRI. Neutral tone mapping. Night is blue and bright, never black. Light comes from sources you can see.
- Put everything in `layout.ts` as numbers (marks, sizes, timing, camera): the scene and the checkers read the same numbers.
- Render ONE still at 540x960, look at it, then one at 1080. **Stop 3:** the user approves the still before anything moves.

### Step 4. The characters → `references/character_sheet.md`, `references/character_techniques.md`
- `cast.ts` is data only: a `Style3` (clothes in layers, hat or hair, at most one mark on the face) and a resting `Face`. 2-4 big saturated shapes per character; invented designs, never another series' characters.
- Unit: D = one head width. The characters hang from the set in a group scaled to `D_SCALE` (0.5 m per D in the example).
- Built in: face shade that follows the site light (`applySiteLight`), clothes painted on an invisible cylinder, a skeleton with two-bone IK and planted feet, staged face changes (`faceChange`).
- To see the skeleton: the `PirateShipSkeleton` composition, the `skeleton` prop, or `setSkeletonDebug(true)` from `kit/character/debug.ts`.

### Step 5. Animation → `references/acting_and_poses.md`
- A pose is a pure function of the frame (`examples/pirate_ship/acting.ts`): same frame in, same pose out.
- Tools: `stance()` (weight on one leg), `stepWalk()` (planted feet, 10.6 f per step), `talk()` (one mouth shape per syllable from the word times), `blinkAt()`, `faceChange()`, `ramp()`/`mix3()` for gestures.
- Every action: anticipation, strike, settle. Chain reactions: body, then head, then arm, then the object. Breathing and a blink every few seconds: nobody freezes.
- Hands on things: compute the contact point from the object's real shape (a function in `layout.ts`), never by eye.
- The big gag: silence, charge, hit, a wave, and the world reacting. The hero faces the camera; the people it hits are framed at their own height.

### Step 6. Camera → `references/camera_and_cuts.md`
- The camera is also a pure function of the frame (`shipCam` in `layout.ts`). On a moving object, define it in that object's local space.
- At most 10-12 cuts per short. Inside one place, travel instead of cutting. Moving in almost every frame, but slowly; slow pushes towards a face.
- Fisheye only on purpose (vertical field ≤ 112°); roll ≤ 18°.

### Step 7. Checkers, before any long render → `references/known_errors.md`
- `npm run check` measures the camera (cuts, still frames, roll, field, pace) and every contact (hand ≤ 1 cm from its object and never 3 mm inside, planted feet that do not slide, ≥ 3 cm of air between bodies and props). Fix the numbers and run it again until every line says PASS.
- Every character is placed in every section where its place is on screen. Nothing vanishes: it leaves, falls or flies out of frame. Anything laid over a surface sits ≥ 4 cm above it (or it flickers). Marks on faces are checked on 1080 crops.
- After a test render WITHOUT captions (they change on every word and would count as pops; see the `PirateShipNoCaptions`
  composition): `python checkers/flaw_scan.py video.mp4 outdir --meta flaw_meta.json` (flicker and pops). Look at every
  sheet; intended events (a blink, a step) go in the meta file as `planned`, like `examples/pirate_ship/flaw_meta.json`. If your scene logs collisions, `checkers/hit_scan.py` with `cam_dump.cjs` lists the ones the lens sees.

### Step 8. Render, sound and delivery → `references/sound_and_subtitles.md`
- First measure the cost: render 10 frames at 540x960, multiply, and tell the user the total before the full render.
- `npx remotion render <entry> <Composition> out/<name>_en.mp4 --crf=16 --gl=angle --concurrency=2 --timeout=120000 > logs/render.log 2>&1`
  (`--gl=angle` renders on the graphics card; without it the browser draws in software and a 3D scene can time out. On a
  computer without a graphics card use `--gl=swangle` and `--concurrency=1`.) Rendering in batches: start each batch 5 frames early and drop them (the first frames of each browser tab may come out with a different light).
- Keep one render without subtitles: another language is a new subtitle track over the same frames, never a new render.
- Sound: cue times come from the animation code (frame / 30), never typed by hand. `audio/sound.py` mixes the voice untouched, effects on their frames, music about 20 LU under the voice. Effects come from the user's own CC0 library (`audio/sfxlib.py`); no effect that sounds like a voice.
- One review pass: a contact sheet of the whole video, `flaw_scan.py`, the loop strip (last 12 frames + first 6), the loudness. Fix what is serious, once.
- **Stop 4:** hand over the files with a three-line summary: what passes and what does not, with numbers. Never publish or upload anything.

## Rules that are never broken
- Characters are 2D cards: the face always to camera, the body turns only around the vertical axis. Never a 3D volume puppet.
- Everything sharp (blur only towards the edges, and only sometimes). Varied colour, no sepia cast; no purple or dirty-pink cast on walls and skies.
- Word-by-word subtitles always on. No on-screen text except signs that belong to the world. No call to action.
- Music very low; no sound effect that sounds like a voice.
- What the user approved is not touched again. At most two rounds per piece, and only for serious faults.
- Study a style by measuring it; never copy another channel's scripts, characters, shots, frames, voices or sounds.
