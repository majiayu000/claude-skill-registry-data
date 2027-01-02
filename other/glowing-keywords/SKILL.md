---
name: glowing-keywords
description: Turn a short talking clip (10 to 30 seconds, already cut) into a 9:16 reel that looks like one uncut shot. The words sit on the wall above the speaker's head as a small lead line over one heavy glowing keyword that forms letter by letter as it is said. Two or three times a comet of light sweeps the frame and drops cards, and a script word writes itself on the wall behind the head. Slow zooms, no hard cuts. Use when someone asks for glowing keywords, a light trail reel, words above my head with a script word behind me, or kinetic keyword captions on a single shot. Not for captioned or board reels (long-video-to-reels, demo-board-shorts, paper-pop-out), the glass look (glass-ui-graphics), 16:9 intros (flower-collage-intro) or whole videos.
---

# Glowing keywords

A dense kinetic-type edit over one uncut shot, in code (HyperFrames: HTML + GSAP, rendered frame by frame).
Worked example: `examples/bake-rye/index.html` (18.6 s; see its NOTE.md).

The look is in `docs/style.md`. Read it before writing a scene: layers, type, lockups, tableaux, camera, sound,
and the things that break. Also load the `hyperframes` skill for the render contract.

## Needs

- macOS with Xcode's command line tools (`swiftc` builds the Apple Vision matte helper once), `ffmpeg`, Node
  (`npx hyperframes`, 0.10.41 was used) and the Python made by this repo's `install.sh`.
- A clip that is **already cut** (retakes, ums and dead air out, no word clipped), 10 to 30 s, filmed wide (16:9, 4K
  is best) with plain wall above the speaker's head. Raw footage: cut it first with `long-video-to-reels`.
- Optional: a cleaned voice track of the same cut.

## Steps

```bash
PY=~/.cache/reels-edit/venv/bin/python
S=~/.claude/skills/glowing-keywords
```

Projects go in `$REELS_HOME` (default `~/reels`). Each tool has a docstring with its options.

1. **Word timings.** `$PY ~/.claude/skills/reels-shared/tools/transcribe.py clip.mp4 -o words.json`. Read the words against
   the clip: names are often misspelt.
2. **Scaffold.** `$PY $S/tools/new_film.py ~/reels/<project> --clip clip.mp4 --words words.json` (`--voice voice.wav` for a
   cleaned voice, `--music track.wav` or `--no-music`). It prints the jump cuts it found inside the clip and writes a
   starter film from the first words.
3. **Matte and face.** `$PY $S/tools/prep.py ~/reels/<project>` (about 10 s plus 7 s per second of 4K clip). Look at
   `qa/matte.jpg` (the cutout on magenta, made by `cleanmatte.py` in reels-shared), then at `qa/endframes.jpg` and pick the last frame
   with the eyes open before any shot change.
4. **Check, then bake.** `$PY $S/tools/bake.py ~/reels/<project> --at 4` and look at `qa/bake/check_4.00.jpg` (yellow
   head mask on the head, white word band clear of the hair, seam under 3). Try two or three times across the clip.
   Then `$PY $S/tools/bake.py ~/reels/<project> --freeze N`.
5. **Plan from the words.** Split the transcript into lockups: lead words, one keyword each, about one keyword
   every 2 s. Choose two or three tableaux and what each pictures. Choose the camera moves (one every 3-4 s, one on
   every source cut). Show nothing that is not said: no invented numbers or claims.
6. **Write the scenes** in `index.html`, replacing the STARTER blocks (markup and script). Copy shapes from the
   example. Photo cards: `$PY $S/tools/card.py ~/reels/<project> --grid --at T`, then
   `$PY $S/tools/card.py ~/reels/<project> c1 --at T --box X,Y,W`.
7. **Check as you go.** In the project folder: `npx --yes hyperframes@0.10.41 check --json` (zero errors), then
   `npx --yes hyperframes@0.10.41 snapshot --at t1,t2,... --no-end -o qa/snap`: one frame per lockup, three across each
   tableau, one on each source cut, one in the hold.
8. **Finish.** `$S/tools/finish.sh ~/reels/<project> [gain_dB]`, then strips across every zoom, source cut and tableau
   (the command is printed) and look at them, plus `qa/final/phone.jpg`. The 240 fps render is slow: expect many times
   the length of the film.

## What to look for

- Every word appears on the frame it is said, spelled as said. Words above the head, never on the chest.
- No frame-to-frame jump anywhere: check each zoom and source cut on a strip.
- Script words pass behind the head with no ghost edge. Eyes open on the hold frame.
- Everything that matters is inside x 100-980, y 270-1590, and under x 890 below y 1150
  (`~/.claude/skills/reels-shared/docs/safe-area.md`).
- Nothing private readable (a monitor, URLs, keys).
- About -14 LUFS, peak under -1 dBFS. The tools measure the mix; listen to it before posting.

## Deliver

Copy `renders/final.mp4` to `~/reels/<project>/final/`. Delete `renders/master_240.mp4` once the film is approved.

## Change the look

- Accent colour: `--ac` (orange) and `--ac2` at the top of the `<style>` block in `index.html`, or in `engine/kit.css` for every new
  film. The trail's glow is `#ff8a2a` in the same file.
- Script font: the `Script` `@font-face` in `engine/kit.css`. A new font needs its size checked in a snapshot halfway through the
  write-on: long swashes can be cut by the reveal.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** the 3:4 cards the light trails drop.
- **Look:** "dark cinematic photo, warm practical light, one clear subject".
- **Options:** `--shape 3:4`.

## Files

```
engine/kit.css, kit.js, template.html   the look and helpers; new_film.py inlines them into index.html
tools/new_film.py  scaffold + source-cut detection     tools/prep.py   person matte, face, end-frame strip
tools/bake.py      plate, cutout, layout, hold         tools/card.py   3:4 stills for photo cards
tools/finish.sh    lint, 240 fps render, blend, report tools/strips.sh frame strips     tools/gt.py  shared
assets/fonts       Inter Tight and Kaushan Script (both under the SIL Open Font License; the notice is inside each font file)
assets/sfx         sound effects made in code, free to use; swap in your own licensed files if you like
docs/style.md      the look, piece by piece            examples/bake-rye/   a whole film to read
```

The `video-on-top-reaction` skill uses this skill's matte and face tools, so keep the two together.
Music defaults to `reels-shared/kit/music/bed-upbeat.wav`, also made in code.
