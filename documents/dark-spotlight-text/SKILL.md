---
name: dark-spotlight-text
description: Turn a short talking clip (10 to 30 seconds, already cut) into a 9:16 kinetic-type reel. The real room goes dark under one top light, the speaker sits small and low, and the words are set in the space above their head, with one huge bold word tucked behind the hair by a real cutout. A pointer clicks and the line swaps, black cards with one giant word sit between shots, and every change is a defocus or a film burn. Use when someone asks for a dark spotlight or black studio look, big words behind my head, or a click and swap reel. Not for glass graphics (glass-ui-graphics), glowing wall words on one shot (glowing-keywords), captioned reels (long-video-to-reels) or faceless explainers (clean-grey-explainer).
---

# Dark spotlight text

A dense 9:16 type edit for a short talking clip, in code (HyperFrames: HTML + GSAP, rendered frame by frame).
Worked example: `examples/bake-rye/index.html` (18 s, 5 scenes; its NOTE.md has the scene and cut tables).

The look is in `docs/style.md`. Read it before writing any scene: the three scene kinds, where the rows go,
the transition and sound rules, the kit helpers and the things that break.
Also load the `hyperframes` skill for the render contract (its rules are why the kit is shaped the way it is).

## Rules that shape it

- No hard cuts: every change is a defocus or a film burn. Slow, smooth moves, and few of them (5 scenes in 18 s).
- The speaker is real footage and a real cutout, never an AI version of their face.
- Words go above the head, never on the face or chest: they cover the expression. Only words that are said.
- Nothing private readable on screen (a desk monitor, for example).

## Needs

- macOS (Helvetica Neue and Snell Roundhand are system fonts) with Xcode's command line tools (`swiftc`, for the Apple
  Vision mattes), `ffmpeg`, Node (`npx hyperframes`, 0.10.41 was used) and the Python made by this repo's `install.sh`.
- **A 16:9 clip that is already cut**: retakes, ums and dead air removed, no word clipped, about 10 to 30 s
  (the starter needs at least 10 s). The look is too dense to hold much longer. Raw footage: cut it first with
  `long-video-to-reels`.
- **Footage with the speaker square to the camera and wall above the head.** The wide plate stretches the top
  rows of the wall upward; that works on a plain or slatted wall, not on shelves or a window.

## Steps

```bash
PY=~/.cache/reels-edit/venv/bin/python
S=~/.claude/skills/dark-spotlight-text
```

Projects go in `$REELS_HOME` (default `~/reels`). Tools print what they wrote; each has a docstring with its options.

1. **Word timings.** `$PY ~/.claude/skills/reels-shared/tools/transcribe.py clip.mp4 -o words.json`. Check the spelling.
2. **Scaffold.** `$PY $S/tools/new_spot.py ~/reels/<project> --clip clip.mp4 --words words.json`
   (`--voice voice.wav` for a cleaned voice, `--from`/`--dur` to take a piece, `--no-music` or `--music track.wav`). You get
   `src/base.mp4`, the audio, `words.txt`, `jumps.txt` (where the clip itself jump-cuts), the assets, `bake.json` and an
   `index.html` holding the kit and three starter scenes (wide, black card, close) with placeholder words.
3. **Mattes and face.** `$PY $S/tools/prep.py ~/reels/<project>` (about 10 s plus 7 s per second of 4K clip).
   The person matte comes from `cleanmatte.py` in reels-shared; look at `qa/matte.jpg`. `"mode": "person"` in `bake.json` is the cleanest
   cutout: no mic, no chair, no rim of the wall. The default `"subject"` keeps the mic and what the speaker holds.
4. **Framing check, then bake.** `$PY $S/tools/bake.py ~/reels/<project> --at 1` and look at `qa/bake/sheet_1.00.jpg`
   (wide, close, and the cutout on magenta). Try two or three times across the clip, including a moment with the
   hands up. The speaker should be centred, the stretched wall clean, the cutout whole.
   - A black chair headrest can stick to the cutout beside the neck: `$PY $S/tools/chairkill.py ~/reels/<project>`
     (look at `qa/chairkill.jpg`, move `--zone` if it misses), then check again. It tells chair from hair by a warm
     wood-coloured wall; for another wall change the hue test in the file or use `"mode": "person"`.
   - Mic cut off, or desk included: edit `bake.json` (`keep_boxes`, `limit_above_y`, or `"mode": "person"`).
   When it is clean: `$PY $S/tools/bake.py ~/reels/<project>` (about a minute) writes `assets/v/wide.mp4`, `close.mp4`,
   `cut_col.webm` and the `/* BAKE */` block in `index.html` that places the cutout.
5. **Plan the scenes from the words.** Split the transcript at sentence ends into scenes of 2 to 6 s: wide scenes
   for the lines that make a point (each can hold two lockups with a click between them), black cards
   for a claim or a source, a close scene for the line with the key phrase. Alternate speaker and cards, open and end
   on the speaker, about one scene every 3.5 s (5 in 18 s, never more than 7). For each lockup pick the thin words, the
   one or two script words and the one big word. **Put every scene cut on a frame from `jumps.txt`** where the
   clip has one, so its own jump cuts hide inside the buffered changes.
6. **Write the scenes** in `index.html`, replacing the starter's words and times: scene markup in the body (copy a
   whole scene, change its ids), then the `win()` line, then each scene's animation. Row positions and sizes are
   in `docs/style.md` section 5; copy shapes from the example rather than inventing new parts. Burn tags come from
   `$PY $S/tools/burn.py <clip> --cut <frame> --id b1` (only on the bigger turns: the cuts from a card back to
   the speaker). Place each sound effect on the thing it belongs to (table in `docs/style.md`).
7. **Check as you go.** In the project: `npx --yes hyperframes@0.10.41 check --json` (zero errors), then
   `$S/tools/snap.sh ~/reels/<project> a t1,t2,...` and look at `qa/snap/a.jpg`: every lockup at the moment it is
   complete, one frame mid-move, and three frames across every cut (cut - 0.1, cut, cut + 0.15).
8. **Finish.** `$S/tools/finish.sh ~/reels/<project> [gain_dB]`: lint, 240 fps render, blend to 29.97 with motion blur,
   then it prints frame count and loudness and writes `qa/final/sheet.jpg`. The render is slow: expect many times the
   length of the film. Then a strip across every cut and
   every click (`$S/tools/strips.sh renders/final.mp4 <cut - 0.27> 0.67 29.97 10 216 qa/final/cut_N.jpg`) and the
   phone view (below). Look at all of them.

## What to look for

- Every word on screen appears on the frame it is said, spelled as said. Nothing that is not said.
- No bare jump anywhere: every scene change shows blur or burn on both sides in its strip, and the clip's own jump
  cuts sit on scene changes.
- The big word's lower edge is behind the hair, and no word touches the face or chest.
- The speaker is brighter than the room; the cutout has no chair and no chopped edge; the mic is whole or wholly gone.
- Burns: bright on the cut frame, gone within about 0.3 s, at most four, no clip twice.
- Moves feel slow and smooth: nothing camera-sized under 0.3 s out or 0.6 s in.
- The phone view passes: words inside the box, nothing under the app's header or buttons.
- Loudness about -14 LUFS, peak under -1 dBFS. The tools measure the mix; listen to it before posting.

## Phone safe area

Everything that matters sits inside **x 100 to 980, y 270 to 1590, and under x 890 below y 1150**: Instagram's own text
and buttons cover the rest. The starter's rows are laid out to that box. Check every reel with:

```bash
$PY ~/.claude/skills/reels-shared/tools/phoneview.py renders/final.mp4 --n 8 -o qa/phone.jpg
```

It draws every frame twice: the file with the box on it, and what the phone shows. The full rule is in
`~/.claude/skills/reels-shared/docs/safe-area.md`. Ornaments (the streak, a plus mark, the top light) may
cross the box; words and the phone outline may not.

## Deliver

Copy `renders/final.mp4` to `~/reels/<project>/final/`. Delete `renders/master_240.mp4` once the film is approved.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** one object that stands in the dark beside the words.
- **Look:** "single object lit by one soft spotlight from above, deep black surroundings".
- **Options:** `--cutout`.

## Files

```
engine/kit.css, kit.js, template.html   the look and the helpers; new_spot.py inlines them into index.html
tools/new_spot.py   scaffold                 tools/prep.py      mattes + face (Apple Vision, builds Swift helpers once)
tools/bake.py       plates + colour cutout   tools/chairkill.py headrest fix for a black chair
tools/jumps.py      the clip's own jump cuts tools/burn.py      burn tag for a cut frame
tools/snap.sh       sheet of stills          tools/finish.sh    lint, 240 fps render, blend, report
tools/strips.sh     frame strips for cuts    tools/blend.sh     the 240 to 29.97 fps motion-blur blend
assets/burns, sfx   film burns and sound effects, made in code, free to use; swap in your own licensed files
assets/fonts        Inter Tight, the fallback (open licence)
docs/style.md       the look, piece by piece examples/bake-rye/ a whole film to read
```

Music defaults to `reels-shared/kit/music/bed-steady.wav`, also made in code.
