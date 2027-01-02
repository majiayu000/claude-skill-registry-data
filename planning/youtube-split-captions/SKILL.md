---
name: youtube-split-captions
description: Edits long talking videos (courses, breakdowns, tutorials) in a clean course look. The speaker stays centred, the camera punches in and out on every jump cut, and the key phrase lands split on both sides of the face, each word as it is said. Screens come with one arrow and a typed label, film burns mark the big turns, and the intro ends on a roadmap and a typed chapter card. The body uses the same parts, calmer, with screen recordings, a live camera corner and progress cards. Use for "course intro", "captions on both sides of my face", "edit my course video", "chapter cards for YouTube". Not for a fast hook with words down one side (youtube-hook-intro), figures over footage (youtube-full-edit), plain cuts (youtube-simple-cuts) or vertical clips (long-video-to-reels).
---

# YouTube split captions (course style)

One look for a whole long-form video: a dense intro of 30 to 50 seconds, then a calmer body made of the same parts. `docs/style.md` holds the
measurements and the reasons. Read it before planning.

See the style before you cut anything. These build an invented coffee shop video with a stand-in for the camera:

```bash
python3 ~/.claude/skills/youtube-split-captions/examples/coffee-shop/intro.py     # ~/reels/split-intro-example/snaps/sheet.jpg
python3 ~/.claude/skills/youtube-split-captions/examples/coffee-shop/body.py      # ~/reels/split-body-example/snaps/sheet.jpg
```

## Needs

- macOS (Apple Vision finds the face, on-device speech recognition), `swiftc` from Xcode's command line tools, Node, `ffmpeg` on PATH, and this
  repo's Python environment.
- **youtube-full-edit**: the engine (`ytkit.py`), transcription, captures, grading and music. Run its `scripts/setup.sh` once.
- **youtube-hook-intro**: the cut tools in `scripts/cuts/`. **long-video-to-reels**: `render_reel` (its `scripts/setup.sh` builds it) and
  `scripts/fetch_logo.py`.
- **motion-toolkit** (loaded by the engine) and **reels-shared** (film burns, sounds, music).

The speaker should sit near the middle of the frame with some space on both sides of the head. 4K footage keeps the punch-ins sharp.

## What it looks like

- **Framing:** centred on the face, wide 1.18x or tight 1.34x, alternating on every jump cut. Static holds in between.
- **Returns:** every return from b-roll, and the cold open, settles: 1.09x (1.13x for the cold open) down to the framing in 0.45 s, power3.out, with
  two slightly blurred frames.
- **Captions:** only the key phrase, in two groups at eye level (top about y 372). A lead line in Inter Tight 500 italic at 46 px over a keyword in
  Inter Tight 800 up to 104 px, which shrinks to fit beside the face. Small "tuck" lines sit right-aligned under the keyword. Each word arrives as it
  is said (0.12 s opacity, 8 px blur, 10 px rise) and both groups clear together. Never on the face or chest, never over b-roll.
- **Numbers** count up in place in orange, or white (`{"color": "#fff"}`) where the wall behind is warm. **Logos** are real ones on white tiles.
- **B-roll:** your own screens on a dark ground: a slow push, a left-to-right wipe, one orange arrow with a typed label, or tiles cut from a capture
  that pop in one by one. One whip zoom per intro.
- **Transitions:** three or four film burns with the peak on the cut, and a soft light dip between two b-roll scenes.
- **Ending:** a card with your screens, the live camera and the promise list, then a roadmap of the chapters, the last line on camera, and a burn into
  "01 <first chapter>" typed with a cursor.

### The body (`pace="body"`)

- **On camera:** the same framing with gentler settles (1.06x over 0.5 s). About one caption group every 10 to 15 s. The build prints a note when two
  come less than 8 s apart.
- **Screens:** `screen(t0, t1, "screen.mp4", zooms=[(t, 1.5, (x, y)), (t, 1.0, None)], pip=(x, y, w, h), hide=(x0, y0, x1, y1))` puts the recording
  in a rounded window with the live camera in a corner, over the recorder's own camera bubble (`hide`, in recording pixels). Slow 0.9 s zooms go to what is
  named and back out. Every frame of a zoom is checked, and a WARNING prints if the bubble would show. `screen.mp4` is the screen recording cut with
  the same list as the base; find the offset between camera and screen from the audio. A still works too. No captions on screens.
- **B-roll:** about one per 30 to 60 s of talking.
- **Chapter cards:** `progress_card(t0, t1, parts, idx)` at each of the video's 5 to 8 parts: a rail with the current part filling orange, then the
  number and name typed. One burn out of it, the only burn in a chapter.
- **Sound:** no music, effects 4 dB quieter than the intro.

## Steps

```bash
K=~/.claude/skills/youtube-split-captions; C=~/.claude/skills/youtube-hook-intro/scripts/cuts
Y=~/.claude/skills/youtube-full-edit/scripts; T=~/reels/_tools; PY=~/.cache/reels-edit/venv/bin/python
SRC=/path/to/recording.mov; P=~/reels/my-course; W=$P/work; R=$W/intro; mkdir -p "$R" "$P/final"
export YT_WORK="$W"                                          # the cut tools read this
```

1. **Transcribe:** `$T/audio "$SRC" "$W/audio.wav" "$W/env.txt"`, then `$T/stt2 "$W/audio.wav" "$W/words.jsonl"`.
2. **Pick the lines.** A cold open that stands alone, a proof, a cost or a result, a promise ("by the end of this video..."), "I'm going to show
   you...", and a "let's get into it". 30 to 50 s. Every word on screen is something the speaker says. Show the person the lines before cutting.
3. **Cut.** Write `$R/sel.json` (`[[start, end], ...]` in source seconds, in play order). Then `$PY $C/safecut.py intro -v --write` (decisions go in
   `$R/sc_over.json`), `$PY $C/sc_words.py intro`, `$PY $C/cutread2.py intro` (both sides of every cut transcribed) and
   `$PY $C/pausecheck.py intro 1.2`. Fix any cut that clips a word or keeps an um.
4. **Base:** `$T/render_reel "$SRC" "$R/edl.json" "$R/base.mp4" "$R"`, and optionally `python3 $Y/grade.py "$R/base.mp4"`.
5. **Faces:** `$PY $K/tools/faces.py "$R/base.mp4" "$R/cuts.json" "$R/faces.json"`.
6. **Build.** Copy `examples/coffee-shop/intro.py` to `$R/intro.py`, set `P` to `$R`, load your `words.json`, `faces.json` and `cuts.json`, and rewrite the beats.
   For the `at("spoken words")` helper, copy `finder` from `demo.py`. The parts are `cam`, `split`, `scene`, `shot`, `pieces`, `arrow`, `typed`,
   `burn`, `dip`, `show_card`, `roadmap`, `chapter_card` (engine/courseintro.py explains each one).
   `python3 "$R/intro.py"` writes stills of every beat to `snaps/sheet.jpg`. Check: nothing on the face, nothing clipped, no empty tile, the arrow on its
   target. A caption word that is not in the transcript is printed: fix the line, or write it `shown|heard`.
7. **Sound, picture, finish.**
   ```bash
   $T/render_reel "$SRC" "$R/edl.json" /dev/null "$R" audio                      # voice + the sounds in plan.json -> edit_audio.wav
   python3 "$R/intro.py" render                                                  # 4K
   $PY $K/tools/finish.py "$R" "$R/intro_4k.mp4" ~/.claude/skills/reels-shared/kit/music/bed-steady.wav "$P/final/intro.mp4"
   ```
   `finish.py` adds the sounds after the last word (the chapter card runs on) and lays the music under everything.
8. **Check the finished file.** `$PY $C/mksrt.py "$P/final/intro.mp4" "$R/heard.srt"` and compare it with your lines; loudness near -14 LUFS with the voice on
   both channels; `$K/tools/strips.sh "$P/final/intro.mp4" 0 8 7.5 10 240 strip.jpg` for motion strips of each 8 seconds, and look at them.

**A body chapter** is the same with `body.py` as the start: cut one chapter, run `faces.py`, build, render, then
`$PY $K/tools/finish_body.py "$R" "$R/body_4k.mp4" out.mp4 --lead 2.6`, where 2.6 is the length of the chapter card. The build has to write `plan.json` (edit
time) and `plan_comp.json` (composition time) next to `edit_audio.wav`. Start on the chapter's first line and end on its last. Join the parts with
`inserts.join([...], out)` from youtube-full-edit.

## Rules

- Captions never cover the face or chest. No private addresses, keys, customer names or revenue on any screen.
- Three or four burns per intro. No glows, no gradients on text, no small labels above lines, no tracked capitals.
- Real logos only: `python3 ~/.claude/skills/long-video-to-reels/scripts/fetch_logo.py <name>` saves one to `~/reels/_graphics/_library/logos/`. One orange
  item per view. Change the colour with `OR` in `engine/courseintro.py`.
- The burns, sounds and music are made in code and free to use. To use your own licensed files, set `REELS_BURNS`, `SFX_LIB` or pass another track.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** a full-screen b-roll still.
- **Look:** "natural documentary photo, available light".
- **Options:** `--shape 16:9`.

## Files

| File | What it is |
|---|---|
| `engine/courseintro.py` | the builder: camera, split captions, b-roll, cards, screens, burns |
| `examples/coffee-shop/intro.py`, `body.py` | worked examples that run as they are |
| `examples/coffee-shop/demo.py`, `screens.html` | the invented lines' timing, the camera stand-in and the sample screens |
| `tools/faces.py`, `face.swift` | where the face is in each shot |
| `tools/finish.py`, `finish_body.py` | the final sound for the intro and for a body chapter |
| `tools/strips.sh` | frame strips for checking motion |
| `docs/style.md` | the look in numbers, and what it leaves out |
