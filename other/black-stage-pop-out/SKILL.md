---
name: black-stage-pop-out
description: Turn raw talking footage into a 9:16 reel where graphics play on a textured near-black stage and the speaker talks in a rounded window along the bottom, their head breaking out over its top edge. Two-line titles in heavy type with one thin italic word and a glowing line or solid orange bar, graphics that flicker on and drift, glowing tiles, cards on an orbit, maps the camera travels over, phone zooms with counters, one or two word captions above the head, and full-frame close-ups between. Handles cutting, voice clean-up, the cutout, captions, render and checks. Use for "black background with me in a window", "my head popping out of the box on black", or a dark explainer reel with graphics on top and the speaker below. Not for a white board (split-screen-whiteboard), warm paper (paper-pop-out), one full-frame shot (gradient-backdrop-explainer) or videos with no speaker.
---

# Black stage pop-out reel

Read `docs/style.md` before writing any scene. `examples/bakery-shorts/` is a full 50 s example: ten scenes and three close-ups, with drawn pictures.

## Needs

- macOS with ffmpeg, Node 22 or newer and the Xcode command line tools (the cutout uses Apple Vision). `install.sh` from this repo makes the Python environment
  (`~/.cache/reels-edit/venv`). `REELS_PYTHON` points the tool at another Python.
- HyperFrames 0.10.41, fetched with npx on the first build, and an internet connection at build time (the animation library loads from a CDN).
- Raw **landscape** footage of someone talking, 4K if possible (3840x2160), with some room above the head and the whole thought in it. Retakes are fine. The clips are only read.
- Disk space: a render writes about 0.55 GB of temporary frames per second of reel, so about 30 GB for 50 s. It stops before it starts if there is too little.
  `REELS_RENDER_CACHE=/Volumes/Drive/folder` moves them to another drive. The frames are deleted when the render is done.
- Optional: DeepFilterNet at `~/.cache/deepfilternet-venv/bin/deepFilter` to remove room noise. Without it that step is skipped.

Never add a call to action that was not said on camera.

`B=~/.claude/skills/black-stage-pop-out/tools/stage`. A bare project name goes in `~/reels/<name>` (`REELS_HOME` changes the folder).

## Steps

1. **Start.** `$B new my-reel CLIP [CLIP ...]`, then `$B listen my-reel`. It cleans the voice, transcribes with word times and writes `transcript.txt`. Put product names that are said
   in `names_said` in `reel.json` first, and they get spelled right.
2. **Pick the takes** in `reel.json`. `takes`: name -> [clip, first second, last second], the last good try of each sentence, cut in real pauses. `body`: the takes every version shares.
   `versions`: letter -> its hook takes. `names`: letter -> file name. `close_ups`: `[open take, seconds, close take, seconds]`; -0.2 opens just before the take starts.
   `fix`: words the transcriber mishears, `{"Cloud": "Claude"}`. No hat and high hair: `"tall_hair": true`. Hold longer after the last word: `"tail": .3`.
   Pick moments with energy and one clear point. The style does not rescue a flat one.
3. **Cut.** `$B cut my-reel`. It frames on the face, lifts the exposure, trims dead air, speeds up to 1.08x and prints when each word lands. Fix every note in its table.
4. **Cutout.** `$B matte my-reel` (a few minutes; run it in the background). Look at `qa/matte_A.jpg`: a clean head, no wall, no chair.
5. **Captions.** `captions.json` is filled in for you. Keep one or two words a group and fix spelling. The number is how many spoken words the group covers.
6. **Scenes.** Plan first: one picture per sentence, and which word each part lands on. Then write `scenes.py` (markup, helpers in `engine/parts.py`), `scenes.js` (motion, helpers in
   `engine/stage.js`) and `sfx.json`. Copy shapes from the example, not its content. The starter's plain scene only proves the pipeline runs; never deliver it.
7. **Look.** `$B build my-reel`, `$B check my-reel`, then `$B snap my-reel A 3.2,3.6 --top` while you work on a scene. When all are in, `$B sheet my-reel`: look at every still and
   every open and close of the window (`qa/turns_A.jpg`).
8. **Render and prove it.** `$B render my-reel` (several minutes for 50 s; run it in the background), then `$B verify my-reel`: every word heard, -14 LUFS, a peak under -1 dBFS and
   0 black frames. Look at `qa/final_strips.jpg` and check that the head in the cutout sits exactly on the window behind it.
9. **Deliver.** `$B deliver my-reel [folder]` copies the finals and small phone previews (default `final/` in the project). It never replaces a file that is already there.

## What to look for

- Captions clear the head everywhere, close-ups included. No graphic passes behind a caption, not even on its way in. A title never sits on top of a graphic: fade it with `out("#xT", t)` before a zoom.
- Frame one already shows an object. No empty stage for longer than a few frames.
- Only words, numbers and claims from the footage. Official logos and real outputs. Nothing private on screen: no client names, private links, keys or inboxes.
- Everything that matters stays inside x 100-980 and y 270-1590; below y 1150 keep it left of x 890.

Say plainly what you did not check. The sound is measured, not listened to, so ask the user to play it once with sound.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** the object or scene a card on the stage shows.
- **Look:** "studio photo of one object, near-black background, soft light from above, one warm orange highlight".
- **Options:** `--cutout` for an object that floats on the stage, `--shape 16:9` for a card.

## Files

```
tools/stage          every step (stage help); tools/stage.py is the code
tools/texture.py     makes the stage background again, stronger or softer: python3 tools/texture.py 1.3
engine/              stage.css, stage.js (motion helpers), parts.py (titles, tiles, phones, a chat box, tickets, web pages, steps, a seat map)
starter/             the plain scene a new project begins with
docs/style.md        the look, the helpers, what breaks
assets/              fonts, logos, sounds, the stage texture
examples/bakery-shorts/   reel.json, captions, scenes and sounds of a made-up reel
```

The accent is orange. Change it in `reel.json`: `"accent": {"line": "#e8501f", "bar": "#cf420f"}`.
The sounds, music and texture were made in code for this repo and are free to use. To use your own licensed track, set `music` in `reel.json`:
`{"file": "/path/track.wav", "bar": seconds per bar, "from": where to start, "lufs": -32}`.
Logos belong to their owners; use them only to name the product.
