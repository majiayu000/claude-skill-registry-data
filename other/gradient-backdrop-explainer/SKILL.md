---
name: gradient-backdrop-explainer
description: Turn a 15 to 45 second talking clip into a 9:16 explainer reel with a still, dark gradient behind the speaker's head that melts into the real room at the shoulders. Big headline pairs (a heavy word with a thin serif italic lapped over it) sit above the head in an editor's selection box. The gradient turns out to be one board on a dark canvas, and the camera whips to an app screen for each part being named, then pulls back to show them all. Use for "a gradient background behind me", "an explainer with app screens", or explaining how something works part by part. Not for videos with no speaker (clean-grey-explainer), glass objects (glass-ui-graphics), a split frame (split-screen-whiteboard), one uncut shot (glowing-keywords) or 16:9.
---

# Gradient backdrop explainer

Someone explains one thing. Their head stays in front of a dark, still, two-tone gradient; the parts of the thing are screens on
the same canvas, and the camera whips to each one as it is said. The real room comes back for the hook, the question and
the end. The numbers behind every choice are in [docs/style.md](docs/style.md); read it before writing a film.

**How it differs from `clean-grey-explainer`:** that one has no speaker, a light grey ground and a voiceover. This one shows someone
talking, on dark, flat graphics built from type and app screens.

## Needs

- macOS (the head cutout uses Apple Vision through `swiftc`), ffmpeg, Node 22 or newer and Google Chrome (`CHROME` points to another Chrome).
- `install.sh` from this repo makes the Python environment (`~/.cache/reels-edit/venv`); `REELS_PYTHON` points the tool at another one.
- HyperFrames 0.10.41, fetched with npx on the first build, and an internet connection at build time (the animation library loads from a CDN).
- One talking clip, 4K landscape for the sharpest picture. A cool backdrop needs a warm room, or the reverse.
- Optional: a Python with `torchaudio` gives tighter word times. Without it the transcriber's own times are used, so check them against the sound.

## Make one

`B=~/.claude/skills/gradient-backdrop-explainer/tools/backdrop`. A bare project name goes in `~/reels/<name>` (`REELS_HOME` changes the folder); the clip is only read.

1. `$B new my-explainer CLIP [--audio FILE]` (a clip straight from the camera, or a cut one)
2. `$B listen my-explainer`: word times in `transcript.txt`. Choose 15-45 s that explains **one** thing with **parts that
   are named**, and write `"takes": [[from, to], ...]` in `film.json`. Start and end takes in silence.
3. `$B cut my-explainer`: prints every word with its time in the film. Look at one frame of `assets/v/me.mp4`: if a mic or
   lamp stands beside the face above the shoulders, outline it in `film.json` as `"mic": [[x, y], ...]` in plate pixels.
   Jump cuts already inside a take go in `"jumps": [film seconds]`, and scenes should change there.
4. `$B matte my-explainer`: the head and the mic, cut out for the backdrop. **Look at `qa/matte.jpg`** (magenta behind them): no
   holes in the hair or a hat, no wall left round the hair, no missing ear.
5. Write `film.py`: start from the one in the project, borrow from [examples/kitchen-binder/film.py](examples/kitchen-binder/film.py).
   `$B build my-explainer`, then `$B snap my-explainer 1.2,3.4,...` and `$B sheet my-explainer`, until every still is right.
6. `$B check my-explainer`: renderer rules, plus every word measured against the phone safe area and the top of the head.
7. `$B render my-explainer` (several minutes), `$B verify my-explainer`, look at `qa/final.jpg` and `qa/changes.jpg`,
   then `$B deliver my-explainer [folder]` (default `final/` in the project). Each render can leave about 10 GB in
   `$TMPDIR/hyperframes-extract-cache-*`: clear only the folders your own render made.

## The parts (engine/kit.py)

| Call | What it is |
|---|---|
| `Film(palette, left=, right=, knee=, fibre_amount=, angle=)` | the gradient. Palettes: navy, petrol, forest, plum, rust. See `engine/gradient.py` |
| `f.w("word", n)` / `f.e(...)` | when it is said, the nth time / when it ends. Time everything with these |
| `f.cut(t)` | the clean place near t to change scene: on a join of the footage, else a whole frame |
| `f.view(t, "room" or "stage", how, till)` | the speaker's two sizes. Leave `how` out: the backdrop slides down behind them or lifts away, and the picture whips if the footage jumps there. `reveal` = from under the paper opener. Hard cuts are refused |
| `f.card(...)`, `f.stack(...)`, `f.ink(..., where="card")` | the paper opener: jump, dive, words that pile up, marker circle round the small word |
| `f.lockup([("hv", ..), ("it", ..), ("sm", ..)], y=, size=, at=[..])` | the two-voice headline, each line on its word. `enter="drop"` to fall in, `where="world"` to sit on the canvas |
| `f.box(word, x, y, size, t)`, `f.select(...)`, `f.cursor([...])` | the editor's selection box, handles, mouse pointer |
| `f.panel(x, y, w, h, html)`, `row`, `bar`, `check`, `img` | app screens on the canvas. Official logos only (`assets/logos`) |
| `f.cam(t, x, y, zoom, d)`, `f.drift(...)` | whip the canvas to a spot; creep while they talk |
| `f.ink(x, y, w, t, color, h=)`, `f.tick(id, t)` | marker circle right round a word or row, never half of one; tick a box |
| `f.fan(cards, t0, t1)`, `f.tile(logo, t, out)` | cards round the head; app tile behind the head. Room view only |
| `f.caps(skip=, big=, heavy=)`, `f.cy` | the spoken words above the head; skip what a headline already says |

Sounds are added by the parts themselves; `f.sfx(name, t, vol)` adds one more.

## What must hold, and what must change

**Hold (this is the look):** the still, dark, two-tone gradient with its paper fibre, never animated; the long soft melt into the real
room, from the top of the head down to the desk; head in front, words above it; heavy grotesk + thin italic serif with the cut-out outline;
one blue selection line; everything on one canvas joined by whips; no hard cut between the room and the backdrop; a new picture every 0.8-2.5 s that lands fast and
then stands still; the real room at least twice; warm room against a cool backdrop (or the reverse).

**Change every time (or they all look the same):** the backdrop palette or its angle, and the opener paper with it; which of the opener, the
fan, the tile and the marker are used (**two or three of the four, not all**); what the fan cards and screens show; where the
canvas goes (row, ring, column) and how it pulls back; the headline shapes (hv/it, it/hv, hv/it/hv); the order of room and
stage. Do not reuse the example's opener words or its ring of screens.

## Rules

- No words over the face or chest: everything that is "said" on screen is above the head. Inside x 100-980, from y 270 down.
- One idea a screen, four rows at most; what is named is what is on screen, on the word.
- No music by default: the voice and the effects only.
- No private names, links or keys on screen. Use made-up businesses in sample screens.
- Never regenerate or retouch the face. The footage gets one gentle lift (`GRADE` in `tools/footage.py`), nothing more.
- Only the head and the mic are cut out. If hands come above the shoulders in a take, use the room view there.
- Add no call to action that was not said.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** one object that floats beside the speaker.
- **Look:** "matte 3D object, soft studio light, cool blue rim light".
- **Options:** `--cutout`.

## Files

```
tools/backdrop       every step (backdrop help); backdrop.py, footage.py (cut, cutout), align.py (word times), pmatte.swift
engine/              kit.py (the parts), gradient.py (backdrop and paper), backdrop.css, backdrop.js
starter/film.py      what a new project begins with
docs/style.md        the look in numbers, motion, sound
assets/              Archivo, Playfair Display, Inter Tight and Geist Mono (open licence), logos, sounds
examples/kitchen-binder/   a made-up 25 s film
```

The sounds were made in code for this repo and are free to use; swap in your own licensed files under the same names. Logos belong to their owners; use them only to name the product.
