---
name: split-screen-whiteboard
description: Turn raw talking footage into a 9:16 reel with a white grid board on top and the speaker below. On the board, simple animated graphics picture each sentence on the word it is said (app windows, file cards, logos joined by lines, orange outlines, green checks). Two or three times the board lifts away and the speaker fills the frame with big white and orange words above their head. Film burns join hook, body and call to action, and the end loops into the start. Handles cutting, captions, several hooks on one body, checks. Use for "split screen with a whiteboard", "animations on top and me on the bottom", or a step-by-step explainer reel. Not for one uncut shot (glowing-keywords), glass graphics (glass-ui-graphics), videos with no speaker (clean-grey-explainer) or 16:9.
---

# Split-screen whiteboard reel

Read `docs/style.md` before writing any scene. `examples/bakery-video-steps/` is a full 50 s example with one body and four hooks.

## Needs

- macOS with ffmpeg and Node 22 or newer. `install.sh` from this repo makes the Python environment (`~/.cache/reels-edit/venv`). `REELS_PYTHON` points the tool at another Python.
- HyperFrames 0.10.41, fetched with npx on the first build, and an internet connection at build time (the animation library loads from a CDN).
- Raw footage of someone talking, vertical or 4K landscape, with the whole thought in it: hook, steps, call to action. Retakes are fine. The clips are only read.
- Optional: DeepFilterNet at `~/.cache/deepfilternet-venv/bin/deepFilter` to remove room noise. Without it that step is skipped.

Ask what the call to action is if none was said on camera; never add one that was not said. If several hooks were filmed, make one version per hook on the same body.

`B=~/.claude/skills/split-screen-whiteboard/tools/board`. A bare project name goes in `~/reels/<name>` (`REELS_HOME` changes the folder).

## Steps

1. **Start.** `$B new my-reel CLIP [CLIP ...]`, then `$B listen my-reel`. Listen cleans the voice, transcribes with word times and writes `transcript.txt`.
2. **Pick the takes** in `reel.json`. `takes`: name -> [clip, first second, last second]. One take per sentence, the last good try of each, cut in real pauses.
   `body`: the takes every version shares, call to action last. `versions`: letter -> its hook takes. `names`: letter -> file name.
3. **Cut.** `$B cut my-reel`. It frames on the face, lifts the exposure, trims dead air, speeds up to 1.08x and prints a table. Fix every note in it: a take that
   starts or ends inside a word, or a pause inside a take (split it into two takes). It also prints when each word lands, in the seconds you write scenes with.
   The transcriber's times are good to about 0.1 s; they do not prove a word is whole. Step 7 does.
4. **Captions.** `captions.json` is filled in with 2-3 word groups. Fix spelling and awkward breaks. The number is how many spoken words the group covers.
   Use `null` for the text where the words are shown big instead.
5. **Scenes.** Plan first: one picture per sentence, what it shows, and which word each part lands on. Then write `scenes.py` (markup), `scenes.js` (motion) and
   `sfx.json`, copying shapes from the example. The starter's plain cards only prove the pipeline runs; never deliver them.
6. **Look.** `$B build my-reel`, `$B check my-reel`, then `$B snap my-reel A 3.2,3.6,4.0 --top` while you work on a scene. When all scenes are in, `$B sheet my-reel`:
   look at every still, both burns and the loop. Fix before rendering.
7. **Render and prove it.** `$B render my-reel` (several minutes for a 50 s version; run it in the background), then `$B verify my-reel`. Every version must say "every word heard",
   -14 LUFS, a peak under -1 dBFS and 0 black frames. If a word is listed as heard differently, transcribe that second alone and widen the take if it is clipped.
   Look at `qa/final_strips.jpg`.
8. **Deliver.** `$B deliver my-reel [folder]` copies the finals and small phone previews to the folder (default `final/` in the project). It never replaces a file that is already there.

## What to look for

- Every graphic lands on the word it pictures, and pictures what is being said. No text card that only repeats the caption.
- Only words, numbers and claims from the footage. Use official logos (from the company's press page) and real outputs.
- Nothing private on screen: no client names, private links, keys or inboxes. Look inside screenshots and thumbnails too.
- Frame one already has the board filled. Full-frame words sit just above the head, never on the face or chest.
- Everything that matters stays inside x 100-980 and y 270-1590; below y 1150 keep it left of x 890.
- One scene is gone before the next arrives. No ghosted double text.
- At most three times full frame, and one layout move per beat.

Say plainly what you did not check. The sound is measured, not listened to, so ask the user to play it once with sound, and twice through for the loop.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** the small object or scene a board card shows.
- **Look:** "clean marker-and-paper illustration, thin dark ink lines, one orange accent, plain white paper".
- **Options:** `--shape 4:3`.

## Files

```
tools/board          every step (board help); tools/board.py is the code
engine/              board.css, board.js (motion helpers), parts.py (nodes, logos, ticks, tiles, wires)
starter/             plain scenes a new project begins with
docs/style.md        the look, the helpers, the settings, what breaks
assets/              Geist fonts, logos, sounds, film burns, a music bed
examples/bakery-video-steps/   reel.json, captions, scenes and sounds of a made-up reel, with drawn pictures
```

The accent is orange `#e8501f`: `--orange` in `engine/board.css` sets it for the shared parts, and the example's scenes and `parts.py` use the same code directly.
The sounds, music and burns were made in code for this repo and are free to use. To use your own licensed files, keep the same names, or point `music` in `reel.json` at your track.
Logos belong to their owners; use them only to name the product.
