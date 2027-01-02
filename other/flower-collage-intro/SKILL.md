---
name: flower-collage-intro
description: Turns a short cut of someone talking to camera (10 to 30 seconds, a hook or opening lines) into a dense 16:9 paper collage intro. Three looks rotate every two seconds - the real footage with the room graded navy and big words beside the head, a cream paper collage with orange flower stickers and a black-and-white sticker cutout moving in stop motion, and a dark navy graphic scene with an orange glow. Each line has one huge italic keyword, and cuts are blurred pushes or film burns. Also builds a 9:16 before/after reel. Use for a flower, collage, paper cutout, stop-motion or film-burn intro, or a before and after reel. Not for whole videos (youtube-full-edit, youtube-simple-cuts, youtube-split-captions), a plain hook (youtube-hook-intro) or captioned reels (long-video-to-reels, demo-board-shorts).
---

# Flower collage intro

A dense collage edit for a short talking clip, made in code (HyperFrames: HTML + GSAP, rendered frame by frame), and a
9:16 before/after reel that shows it off. Worked example: `examples/bike-shop/index.html` (18.6 s, 9 scenes) and
`examples/bike-shop/reel.html`.

The look itself is in `docs/style.md`. Read it before writing any scene: the three worlds, the type, the props,
the transition and sound rules, the kit helpers and the things that break.

Also load the `hyperframes` skill for the render contract (its rules are why the kit is shaped the way it is).

## Needs

- macOS with Xcode's command line tools (`swiftc`). The cutouts use Apple Vision, and `prep.py` builds its helpers once into
  `~/.cache/flower-collage-intro`.
- `ffmpeg` and `ffprobe`, Node (for `npx --yes hyperframes@0.10.41`).
- The Python made by this repo's `install.sh`, with numpy and OpenCV: `~/.cache/reels-edit/venv/bin/python`.
- The `reels-shared` skill at `~/.claude/skills/reels-shared` (music bed, transcription, phone view).

## Before you start

**You need a clip that is already cut**: retakes, ums and dead air removed, no word clipped, about 10 to 30 s. The
look is too dense to hold longer than that. For a longer piece, do the hook in this style and the rest in another.
- Raw footage: cut it first with the `long-video-to-reels` skill's cutting steps (every cut in a real pause, both sides
  transcribed), then come back with the cut, the voice and the word timings.
- No word timings: `$PY ~/.claude/skills/reels-shared/tools/transcribe.py base.mp4 -o words.json` writes
  `[{"w","s","e"}, ...]`. Fix misheard words by hand.

**Pick footage where the microphone is not across the face.** At chest height it is fine. Against the jaw, the cutout
needs a keep box or `"mode": "person"` (step 3).

Projects go in `~/reels/<project>` (or under `$REELS_HOME` if you set it).

## Steps

```bash
S=~/.claude/skills/flower-collage-intro
PY=~/.cache/reels-edit/venv/bin/python
```

Tools print what they wrote; each has a docstring with its options.

1. **Scaffold.** `$PY $S/tools/new_intro.py <project> --clip base.mp4 --voice voice.wav --words words.json`
   (`--from`/`--dur` to take a piece). You get `src/base.mp4`, the audio, `words.txt`, the assets, `bake.json`, a music
   bed and an `index.html` holding the kit and three starter scenes that already render. The film is the clip plus 0.6 s,
   which is the air the closing burn needs.
2. **Mattes and face.** `$PY $S/tools/prep.py <project>` (about 10 s plus 7 s per second of 4K clip). Writes the subject
   and person mattes, the eye line into `index.html` (`const FACE`), and a cutout limit just under the chin.
   The person matte comes from `cleanmatte.py` in reels-shared; look at `qa/matte.jpg`. `"mode": "person"` in `bake.json` is the cleanest
   cutout: no mic, no chair, no rim of the wall. The default `"subject"` keeps the mic and what the speaker holds.
3. **Cutout check, then bake.** `$PY $S/tools/bake.py <project> --at 1` and look at `qa/bake/sheet_1.00.jpg`;
   try two or three times across the clip, including a moment with the hands up.
   - Black chair headrest beside the neck: `$PY $S/tools/chairkill.py <project>` (look at `qa/chairkill.jpg`,
     move `--zone` if it misses, and give `--wall` a hue range if
     the wall behind is coloured), then check again.
   - Mic cut off, or desk included: edit `bake.json` (`keep_boxes`, `limit_above_y`, or `"mode": "person"`).
   When it is clean: `$PY $S/tools/bake.py <project>` writes `assets/v/foot.mp4`, `cut_bw.webm`, `cut.json`.
4. **Plan the scenes from the words.** Split the transcript into scenes of about two seconds at phrase ends. For
   each: which world (never the same twice in a row, footage every third scene, open on footage, end on a graphic
   scene), the plain words, the one serif keyword, and the one picture of what is named. Mark two or three turns
   in the story for burn cuts; everything else is a push. Show nothing that is not said: no invented numbers,
   offers or claims.
5. **Write the scenes** in `index.html`, replacing the starter: scene markup in the body, then `win`/`push`/
   `burnCut` lines, then each scene's animation. Copy shapes from the example rather than inventing new parts.
   Burn tags and their `tail()` lines come from `$PY $S/tools/burn.py`. Place each sound effect by its peak
   (table in `docs/style.md`).
6. **Check as you go.** `npx --yes hyperframes@0.10.41 check --json` (zero errors), then
   `npx --yes hyperframes@0.10.41 snapshot --at t1,t2,... --no-end -o qa/snap` and look at the frames: one mid-scene and one
   mid-transition for every scene, plus the frame on each burn cut (it should be white).
7. **Finish.** `$S/tools/finish.sh <project> [gain_dB]`: lint, 240 fps render, blend to 29.97 with motion blur,
   then it prints frame count, loudness and writes `qa/final/sheet.jpg`. Then make strips across every cut
   (`tools/strips.sh renders/final.mp4 <cut - 0.2> 0.4 29.97 6 480 qa/final/cut_N.jpg`) and look at them.
8. **Before/after reel**, when asked:
   `$PY $S/tools/reel.py <project>/reel --after renders/final.mp4 --before src/base.mp4 --head "Watch|one clip|into a <em>paper</em> collage 🌼" --cta "Made with|code|and one<br><em>short recording</em>" --switch 3.45`
   then in `<project>/reel`: check, snapshot (one frame each side of the switch), and
   `npx --yes hyperframes@0.10.41 render -o renders/reel.mp4 -f 30000/1001 -q delivery --skill=hyperframes`.
   A sub line longer than about 24 characters needs a `<br>` where it should break, and the big word stays near 10
   characters, because the headline sits beside the app's buttons and can only be 700 px wide. Then run the phone view
   (below) on the render and look at every tile.
   Leave `--cta` out to keep one headline. Put `--switch` on a whoosh of the edit, after the first headline has had about
   3 s. Agree the headline with whoever is posting it, and never promise a guide, a file or a reply that does not exist.

## What to look for before delivering

- Every word on screen appears on the frame it is said, spelled as it was said.
- No text over the face in footage scenes; nothing important under the reel's After and Before labels.
- The reel passes the phone view: nothing that matters outside the green box, nothing under the app's header or buttons.
- The cutout has no chair, no chopped straight edge showing, and the mic is whole or wholly gone.
- Burns: white on the cut frame, clear within about 0.3 s, at most five, no clip used twice.
- Pushes look blurred, not doubled; stop-motion scenes hold each pose for three frames; counts change one per frame.
- Loudness about -14 LUFS, peak under -1 dBFS.
- Nothing private on screen. A desk monitor in shot also shows in the raw Before frame: check it is unreadable at that size.

Say plainly what you did not check. Frames can be checked by eye; the sound cannot be heard from here, so say the
levels were measured and the mix was not listened to.

## Phone safe area (the reel)

The file is 9:16, but a phone does not show all of it, and the app's own buttons cover part of the rest. Labels near the
top and lines near the right edge are the first to be lost.

An iPhone shows only x 52-1028 of the file, and the app covers the top 242 px, everything from y 1610 down and the
buttons at x 920+ from y 1195. So everything that matters sits inside **x 100-980, y 270-1590, and under x 890 below
y 1150**. `tools/reel.py` is laid out to that box (frames 880 wide, After label at y 276, headline 700 wide). Keep it
that way when changing the layout, and check with:

```bash
$PY ~/.claude/skills/reels-shared/tools/phoneview.py renders/reel.mp4 --n 10 -o qa/phone.jpg
```

It draws every frame twice: the file with the box on it, and what the phone shows. The full rule is in
`~/.claude/skills/reels-shared/docs/safe-area.md`. The 16:9 film is not cropped by a phone and needs none of this.

## Deliver

- Copy the final film and the reel to `~/reels/<project>/final/`, plus a small preview of each
  (`-vf scale=960:540 -crf 24`, or `540:960` for the reel).
- Delete `renders/master_240.mp4` once the final is approved. It is large and only an intermediate.
- Do not post anything unless you are asked to.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** the picture of what is named, cut out of paper.
- **Look:** "soft daylight photo, warm cream tones, printed paper feel".
- **Options:** `--rim 12`.

## Files

```
engine/kit.css, kit.js, template.html   the look and the helpers; new_intro.py inlines them into index.html
tools/new_intro.py   scaffold            tools/prep.py     mattes + face (Apple Vision, builds Swift helpers once)
tools/bake.py        footage + sticker   tools/chairkill.py  removes a dark chair headrest
tools/burn.py        burn tags by frame  tools/finish.sh   lint, 240 fps render, blend, report
tools/reel.py        before/after reel   tools/strips.sh   frame strips for checking cuts
tools/flowers.py     regenerate the flower stickers in another colour (THEME=orange|teal, or add a ramp)
tools/blend.sh       the 240 → 29.97 fps motion-blur blend (used by finish.sh)
assets/              flowers + paper (img), sound effects (sfx), film burns (burns)
docs/style.md        the look, piece by piece
examples/bike-shop/  a whole film and its reel page, as written by hand
```

The sounds, burns and music beds are made in code (`reels-shared/tools/make_sounds.py`, `make_burns.py`) and free to
use. Swap in your own licensed files if you have them: replace the wavs in `assets/sfx` under the same names, and pass
`--music file.wav` (or `--no-music`) to `new_intro.py`.

To change the colour: regenerate the flowers with
`THEME=teal OUT=<project>/assets/img $PY $S/tools/flowers.py` (without `OUT` it overwrites the skill's own set), change the gradients in
`engine/kit.css`, and set `accent` and `navy` in the project's `bake.json`.
