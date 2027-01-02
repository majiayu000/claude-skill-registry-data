---
name: big-word-app-cards
description: Turn a short talking clip (10 to 30 seconds, already cut, 16:9) into a 9:16 reel with one huge white word at a time above the head. The real room stays full frame. A cream tile drops onto the chest and becomes each next object, first an app card, then a hub with a constellation, then a 16:9 player with an orange scrub bar. Dark glass tiles with real app logos pop in beside the head, and one serif lead-in sits over the promise word. Use when someone asks for one big word at a time, app cards, or logos popping in beside me. No cutout is needed. Not for glass scenes with a cutout (glass-ui-graphics), captioned or board reels (long-video-to-reels, demo-board-shorts, paper-pop-out) or faceless explainers (clean-grey-explainer).
---

# Big word and app cards

A dense 9:16 edit of a short talking clip, in code (HyperFrames: HTML + GSAP, rendered frame by frame). The worked
example is `examples/pottery-lesson/index.html` (17 s, four scenes). The look, part by part, is in `docs/style.md`; read it
before writing a scene. Load the `hyperframes` skill for the render contract.

## Rules that shape it

- Only words that are said go on screen. The face is real footage, never an AI version, and never cut out.
- No hard cuts, at most 3-4 film burns.
- Words above the head, never on the face or chest. App tiles sit beside the head.
- Phone safe area: x 100-980, y 270-1590, x < 890 below y 1150.
- Nothing private on screen: the room is full frame here, so look at what is behind the speaker.

## Needs

- The `glass-ui-graphics` skill from this repo beside this one (its scaffold and render tools are used here).
- `ffmpeg`, Node (`npx hyperframes`, 0.10.41 was used) and the Python made by this repo's `install.sh`. Made and tested
  on macOS.

## Steps

```bash
PY=~/.cache/reels-edit/venv/bin/python
S=~/.claude/skills/big-word-app-cards
G=~/.claude/skills/glass-ui-graphics
```

Projects go in `$REELS_HOME` (default `~/reels`).

1. **A cut clip.** 16:9, retakes and pauses already out, no word clipped. The film is exactly the clip; `--hold 0.7`
   freezes the last frame if the clip stops right on the last word. Word timings:
   `$PY ~/.claude/skills/reels-shared/tools/transcribe.py cut.mp4 -o words.json`. Check the spelling.
2. **Scaffold.** `$PY $S/tools/new_preview.py ~/reels/<project> --clip cut.mp4 --words words.json
   [--voice voice.wav] [--from S --dur D] [--hold 0.7] [--crop-x 0.5]`. Look at `qa/crop.jpg`: the face in the middle third,
   nothing important cut at the sides; move `--crop-x` and run again in a fresh folder if not. (The shared
   scaffold prints "next: prep.py, cutout.py"; this style does not use them.)
3. **Plan from the words** (`words.txt`). Four or five scenes for 15-20 s: open on the speaker with the hook words and the
   tile dropping; the navy world for what the thing is (card, hub, constellation); back to the speaker for the promise with
   the serif lead-in and brackets; then the result (the player for a video, app tiles for the platforms named),
   ending on the speaker. New ideas get new cream objects in the same look; the example's objects are the grammar, not a
   script. Put scene changes where the clip has a jump cut if one falls in a room scene. Pick the serif word and
   the one or two burns.
4. **Write it** in `index.html` (it starts as the 17 s example, with the example's words and times): set the root and every
   `data-duration` to the film length, rewrite the words (`seq([["#id", t], ...], end)` with each word's start from
   `words.txt`), the objects, the scene windows and the sounds (`<audio>` tags at each move's peak). Room scenes use
   `<video class="clip full" src="assets/v/full.mp4" data-start="T" data-media-start="T">` plus `.shade`.
5. **Check as you go.** In the project: `npx --yes hyperframes@0.10.41 check --json` (zero errors), then
   `npx --yes hyperframes@0.10.41 snapshot --at t1,t2,... --no-end -o qa/snap`, one frame mid-scene and one
   mid-change for every scene. Show two or three stills before the slow render if the clip or the objects are new.
6. **Render.** `$G/tools/finish.sh ~/reels/<project> [gain_dB]` (240 fps, blend to 29.97, loudness report,
   `qa/final/sheet.jpg`). Aim for about -14 LUFS, peak under -1 dBFS.
7. **Look.** A strip across every scene change (`$G/tools/strips.sh renders/final.mp4 <change - 0.5> 1.0 29.97 15 200
   qa/final/cut_N.jpg`): no frame jumps. Phone view:
   `$PY ~/.claude/skills/reels-shared/tools/phoneview.py renders/final.mp4 --n 8 -o qa/final/phone.jpg`.
8. **Deliver.** Copy `renders/final.mp4` to `~/reels/<project>/final/`, and delete `renders/master_240.mp4` once the film is
   approved. The tools measure the mix; listen to it before posting.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** the picture on a floating card.
- **Look:** "clean lifestyle photo, soft daylight, muted colours".
- **Options:** `--shape 4:3`.

## Files

```
tools/new_preview.py         scaffold (calls glass-ui-graphics new_reel.py, then full/wide/grain, logos, example)
docs/style.md                the look, part by part, and what breaks
examples/pottery-lesson/     the example film (index.html), also the starting page of every project; the words are invented
assets/logos/                nine real logos as SVG (white glyphs via CSS); trademarks of their owners
```

Fonts, sounds, music and film burns come from `glass-ui-graphics` and `reels-shared`: open-licence fonts, and sounds and burns
made in code, free to use. Swap in your own licensed files if you like.
