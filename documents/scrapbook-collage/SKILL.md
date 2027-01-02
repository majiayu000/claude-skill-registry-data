---
name: scrapbook-collage
description: Turn a short talking clip (12 to 30 seconds, already cut) into a 9:16 caption reel whose picture changes every few seconds. It rotates between a close-up, a wide shot with the words on the wall, a paper collage of duotone tiles with the real cutout in the middle, and one long scrapbook board with a polaroid, notebook page, stopwatch and alert cards. Small lines sit over one huge word, and scenes change only by swipe right or film burn. Use when someone asks for a scrapbook reel, a paper collage reel, the polaroid and notebook look, or big-word captions with collage scenes. Not for a 16:9 flower intro (flower-collage-intro), a dark room (dark-spotlight-text), glass graphics (glass-ui-graphics) or a head popping out of paper (paper-pop-out).
---

# Scrapbook collage

A dense 9:16 caption edit for a short talking clip, in code (HyperFrames: HTML + GSAP, rendered frame by frame).
Worked example: `examples/bake-rye/index.html` (18 s, 7 scenes).

The look is in `docs/style.md`. Read it before writing any scene: the four scene kinds, the two scene
changes, the type, where the rows go, the sound table, the kit helpers and the things that break.
Also load the `hyperframes` skill for the render contract (its rules are why the kit is shaped the way it is).

## Rules that shape it

- Real footage and a real cutout only, never an AI version of the face.
- Words sit above the head, never on the face or chest. Only words that are said go on screen, on props too.
- Every change is a swipe right or a film burn, in turn. Nothing changes size on a cut, and each shot has one slow push.
- Not too many changes: a scene every 3 to 4 s on average.
- A collage or board without the speaker is fine when the line is about a thing.
- Nothing private readable on screen (a desk monitor, in a plate or a tile).

## Needs

- macOS (SignPainter is a system font; Caveat is the fallback) with Xcode's command line tools (`swiftc`, for the Apple
  Vision mattes), `ffmpeg`, Node (`npx hyperframes`, 0.10.41 was used) and the Python made by this repo's `install.sh`.
- **A 16:9 clip that is already cut**: retakes, ums and dead air removed, no word clipped, about 12 to 30 s
  (the starter needs at least 12 s). The look is too dense to hold much longer. Raw footage: cut it first with
  `long-video-to-reels`.
- **Footage where the speaker sits square to the camera with wall above the head.** The wide plate stretches the top
  rows of the wall upward; that works on a plain or slatted wall, not on shelves or a window.

## Steps

```bash
PY=~/.cache/reels-edit/venv/bin/python
S=~/.claude/skills/scrapbook-collage
```

Projects go in `$REELS_HOME` (default `~/reels`). Tools print what they wrote; each has a docstring with its options.

1. **Word timings.** `$PY ~/.claude/skills/reels-shared/tools/transcribe.py cut.mp4 -o words.json`. Check the spelling.
2. **Scaffold.** `$PY $S/tools/new_collage.py ~/reels/<project> --clip cut.mp4 --words words.json`
   (`--voice voice.wav` for a cleaned voice, `--from`/`--dur` to take a piece, `--no-music` or `--music track.wav`). You get
   `src/base.mp4`, the audio, `words.txt`, `jumps.txt` (where the clip itself jump-cuts), the assets, `bake.json` and an
   `index.html` holding the kit and five starter scenes (close, wide, collage, board, close) with placeholder words,
   joined by two swipes and two burns.
3. **Mattes and face.** `$PY $S/tools/prep.py ~/reels/<project>` (about 10 s plus 7 s per second of 4K clip).
   The person matte comes from `cleanmatte.py` in reels-shared; look at `qa/matte.jpg`. `"mode": "person"` in `bake.json` is the cleanest
   cutout: no mic, no chair, no rim of the wall. The default `"subject"` keeps the mic and what the speaker holds.
4. **Framing check, then bake.** `$PY $S/tools/bake.py ~/reels/<project> --at 3` and look at `qa/bake/sheet_3.00.jpg`
   (close, wide, and the cutout on magenta). Try two or three times across the clip, including a moment with the
   hands up. The speaker should be centred, the stretched wall clean, the cutout whole.
   - Black chair headrest beside the neck: `$PY $S/tools/chairkill.py ~/reels/<project>` (look at `qa/chairkill.jpg`,
     move `--zone` if it misses), then check again. It tells chair from hair by a warm wood-coloured wall; for another
     wall change the hue test in the file or use `"mode": "person"`.
   - Mic cut off, or desk included: edit `bake.json` (`keep_boxes`, `limit_above_y`, or `"mode": "person"`).
   When it is clean: `$PY $S/tools/bake.py ~/reels/<project>` (about a minute) writes `assets/v/close.mp4`, `wide.mp4`,
   `cut_col.webm`, the six tiles and the polaroid in `assets/img`, and the `/* BAKE */` block in `index.html`.
   Look at `qa/bake/stills.jpg`: no tile shows the face or anything readable, and the polaroid holds the whole
   face. The default tile boxes are only a guess at a desk framing: move them for your footage in `bake.json` ("tiles")
   and run `bake.py <project> --stills`.
5. **Plan the scenes from the words.** Split the transcript at sentence ends: close-ups and wide shots of 1.5 to
   3 s for the lines that make a point, the collage for the line that names the subject, one board of 5
   to 7 s for the stretch that explains or quotes a source. Open and end on a close-up, rotate the kinds. For each block
   pick the small line, the one huge word, and at most one pill or bar; pick the single script word for the film. Decide
   the board's props from what is said there. **Put every scene cut on a frame from `jumps.txt`** where the clip has one.
   Then give each cut its change, in turn: swipe, burn, swipe, burn.
6. **Write the scenes** in `index.html`, replacing the starter's words and times: scene markup inside `#stage`
   (copy a whole scene, change its ids), the `win()` and `swipe()` lines, each video's `data-start` /
   `data-duration` / `data-media-start` (its scene's window, 9 frames wider on a side that swipes), then each
   scene's animation. Row positions and sizes are in `docs/style.md` section 5; copy shapes from the starter and
   the example rather than inventing new parts. Burn tags and their script lines come from
   `$PY $S/tools/burn.py <clip> --cut <frame> --old 2 --new 3 --id b1` (`--open` for the first frame,
   `--close <frames>` for the last). Place each sound effect on the thing it belongs to (table in `docs/style.md`).
7. **Check as you go.** In the project: `npx --yes hyperframes@0.10.41 check --json` (zero errors), then
   `$S/tools/snap.sh ~/reels/<project> a t1,t2,...` and look at `qa/snap/a.jpg`: every block at the moment it is
   complete, the board at three moments, and three frames across every cut (cut - 0.1, cut, cut + 0.15).
8. **Finish.** `$S/tools/finish.sh ~/reels/<project> [gain_dB]`: lint, 240 fps render, blend to 29.97 with motion blur,
   then it prints frame count and loudness and writes `qa/final/sheet.jpg`. The render is slow: expect many times the
   length of the film. Then a strip across every cut
   (`$S/tools/strips.sh renders/final.mp4 <cut - 0.33> 0.67 29.97 10 216 qa/final/cut_N.jpg`) and the phone view
   (below). Look at all of them.

## What to look for

- Every word on screen appears on the frame it is spoken, spelled as spoken.
- No bare jump anywhere and no zoom on a cut: every scene change is a swipe (both scenes side by side, clean seam)
  or sits under a burn's white frame, they alternate, and the clip's own jump cuts sit on scene changes or under a
  `jumpSlide`.
- No word touches the face or chest; on the board no prop covers the face.
- The cutout has no chair and no chopped edge, and its flat bottom edge is off the frame or behind tiles.
- Burns: white on the cut frame, gone within about 0.3 s, at most four on cuts plus the one in and the one out, no
  clip twice.
- Each shot has one slow push and nothing else moving the camera.
- Loudness about -14 LUFS, peak under -1 dBFS. The tools measure the mix; listen to it before posting.

## Phone safe area

Everything that matters sits inside **x 100 to 980, y 270 to 1590, and under x 890 below y 1150**; the app's header,
caption and buttons cover the rest. The starter's rows are laid out to that box. Check every reel with:

```bash
$PY ~/.claude/skills/reels-shared/tools/phoneview.py renders/final.mp4 --n 8 -o qa/phone.jpg
```

It draws every frame twice: the file with the box on it, and what the phone shows. The full rule is in
`~/.claude/skills/reels-shared/docs/safe-area.md`. Ornaments (the streak, specks, the rays) may cross the box;
words and the notebook page may not.

## Deliver

Copy `renders/final.mp4` to `~/reels/<project>/final/`. Delete `renders/master_240.mp4` once the film is approved.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** the paper cutouts.
- **Look:** "vintage printed photograph, halftone grain, slightly faded ink".
- **Options:** `--rim 12`.

## Files

```
engine/kit.css, kit.js, template.html   the look and the helpers; new_collage.py inlines them into index.html
tools/new_collage.py scaffold                 tools/prep.py      mattes + face (Apple Vision, builds Swift helpers once)
tools/bake.py        plates, cutout, tiles    tools/chairkill.py headrest fix for a black chair
tools/jumps.py       the clip's own jump cuts tools/burn.py      burn tag + script lines for a cut, the open or the close
tools/snap.sh        sheet of stills          tools/finish.sh    lint, 240 fps render, blend, report
tools/strips.sh      frame strips for cuts    tools/blend.sh     the 240 to 29.97 fps motion-blur blend
assets/fonts         Inter Tight, Bebas Neue, Caveat (open licences)
assets/sfx, burns    sound effects and film burns, made in code, free to use; swap in your own licensed files
docs/style.md        the look, piece by piece
examples/bake-rye/   a whole film to read (see its NOTE.md)
```

Music defaults to `reels-shared/kit/music/bed-upbeat.wav`, also made in code.
