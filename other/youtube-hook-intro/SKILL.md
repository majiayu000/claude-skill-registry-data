---
name: youtube-hook-intro
description: Edits the first 15 to 40 seconds of a talking YouTube video into a fast opening hook. The speaker stays on camera, pushed in and slid to one side, and their own words land beside them (never on the face) at the moment they are said, one word per phrase in a tilted white bar. Spoken numbers count up, and two or three quick cards show real screens. Every cut sits in a real pause and inside a smooth camera move. Give it the recording; it picks the strongest lines. Use for "make an intro", "hook for my YouTube video", "cold open", "edit the first 30 seconds". Not for whole videos (youtube-full-edit, youtube-broll-edit, youtube-simple-cuts), captions split around the face (youtube-split-captions) or vertical clips (long-video-to-reels).
---

# YouTube hook intro

The first seconds decide whether the rest gets watched. This intro is the speaker talking, cut tight, with their own words landing beside
them, the numbers they say counting up next to them, and a few quick cards of real screens.

See the style before you cut anything. This builds 30 seconds of invented lines with a stand-in for the footage, into `~/reels/hook-example`:

```bash
python3 ~/.claude/skills/youtube-hook-intro/scripts/hook_template.py --snap 1.5,5.4,11,15,19,23,25
```

## Needs

- macOS (on-device speech recognition, AVFoundation rendering), Node, `ffmpeg` on PATH, and this repo's Python environment.
- **youtube-full-edit**: the engine (`ytkit.py`, `flowkit.py`), screen captures, grading and music. Run its `scripts/setup.sh` once.
- **long-video-to-reels**: `render_reel` (built by its `scripts/setup.sh` into `~/reels/_tools`) and the word re-timing.
- **demo-board-shorts** and **motion-toolkit** (motion code the engine loads) and **reels-shared** (sounds and music).

Works best with a 4K recording that has clear, darker space on one side of the speaker. The template puts words on the right; for the other
side, mirror the slides in `FRAMES` and move `.hk` and `.hkshade` to the left.

## The look

- **The speaker is on camera the whole time**, pushed in (1.10 to 1.20) and slid 5 to 10 % of the frame away from the words. People sit
  differently in each take, so give each shot its own framing in `FRAMES` and look at a still of each.
- **Nothing on the face, ever.** Words go in the column beside the speaker. No captions on the chest.
- **Type:** Inter Tight, light words at 500 and bold words at 800, tracking -0.045em, 88 px. One word per block sits in a tilted white bar.
  One word only: a two-word bar looks half empty until the second word is said. No serif, no all-caps headlines, no labels above lines.
- **One accent colour**, orange `#F26B1D`, once per view: the rule beside a number's label, or the trace round a card. Change `OR` in the template.
- **Words arrive as they are said:** each rises 16 px out of an 8 px blur over 0.3 s. A block holds two or three short lines and leaves at the next
  block, the next hard cut, or 1.4 s after its last word.
- **Spoken numbers count up in the same column:** a small lead-in line, the number at 170 to 250 px, then a small label. The count lands 0.2 to
  0.8 s after the number starts. Never a number or claim that was not said.
- **Two or three b-roll cards of real screens**, 1.8 to 2.4 s each, on a dark studio ground, with an orange trace drawing round the card and the line
  under it. Cards slide in over 0.5 s, and cards that touch push as one strip.
- **A new visual every 1 to 3 seconds, but calm motion:** no springs, bounces, flashes or shakes. Every hard cut sits inside a 0.5 s camera move or
  under a card.
- **Length:** under 40 s. 15 to 20 s is often better. Cut the weakest line before speeding anything up.

`reference/style.md` has the measurements and the rules on choosing lines, pace and sound.

## Steps

```bash
S=~/.claude/skills/youtube-hook-intro/scripts; Y=~/.claude/skills/youtube-full-edit/scripts; T=~/reels/_tools
PY=~/.cache/reels-edit/venv/bin/python
SRC=/path/to/recording.mov; P=~/reels/my-video; W=$P/work; H=$W/hook; mkdir -p "$H/gfx" "$H/screens" "$P/final"
export YT_WORK="$W"                                 # the cut tools read this
```

1. **Transcribe** (skip if the video's edit already did): `$T/audio "$SRC" "$W/audio.wav" "$W/env.txt"`, then
   `$T/stt2 "$W/audio.wav" "$W/words.jsonl"`.
2. **Pick the lines** from the whole transcript, not only the opening. An order that works: the stakes, what happens, the proof numbers, the promise
   ("by the end of this video you will..."), what will be shown, then the greeting. Show the person the lines and the length before cutting.
3. **Cut.** Write `$H/sel.json`, the ranges in source seconds in play order: `[[812.4, 815.9], [40.2, 44.8], ...]`. Then
   `$PY $S/cuts/safecut.py hook -v --write` moves every cut into a real pause and lists the ones that need a decision (answer them in
   `$H/sc_over.json`, for example `{"in@812.40": "retract", "out@44.80": 44.62}`), and `$PY $S/cuts/sc_words.py hook` writes the word times.
   Prefer one clean take of a line over slivers stitched together.
4. **Check every cut by ear, in text.** `$PY $S/cuts/cutread2.py hook` writes `$H/cutread2.txt`: for each cut, what is kept and what was dropped on
   both sides. Fix any cut that keeps the start or end of a dropped word, and drop one side of a word repeated across a cut.
   `$PY $S/cuts/pausecheck.py hook 1.2` must report 0.
5. **Base and grade.** `$T/render_reel "$SRC" "$H/edl.json" "$H/gfx/base.mp4" "$H"`, then `python3 $Y/grade.py "$H/gfx/base.mp4"` (optional).
   Check that the base is as long as `total` in `$H/cuts.json` before building on it.
6. **Build.** `cp $S/hook_template.py "$H/hook.py"` and rewrite the block marked YOUR HOOK: `FRAMES`, `BROLL`, `HOOK`, plus `FIX` for spellings.
   Put the captures in `$H/screens/` (`node $Y/capture.mjs "<url>" "$H/screens/name.png"`, 16:9). The template stops with a message when a word in
   `HOOK` is not in the transcript at that point.
7. **Put each word on its onset.** `python3 "$H/hook.py" --dump-onsets`, then correct early stamps with `$PY $S/wordcheck.py` (its header explains how).
   Only ever move a word later.
8. **Look before rendering.** `python3 "$H/hook.py" --snap t,t,...` with one moment per block and per shot. Check: nothing on the face, the bar holds one
   finished word, no number before it is said, no empty card, nothing clipped at the frame edge.
9. **Sound, then picture.**
   ```bash
   $T/render_reel "$SRC" "$H/edl.json" /dev/null "$H" audio           # voice + the sounds in plan.json -> edit_audio.wav
   python3 "$H/hook.py" --render                                      # gfx/video.mp4, 4K; about 10 s of work per second of video
   ffmpeg -y -i "$H/gfx/video.mp4" -i "$H/edit_audio.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart "$H/hook-nomusic.mp4"
   python3 $Y/music.py "$H/hook-nomusic.mp4" --music ~/.claude/skills/reels-shared/kit/music/bed-steady.wav --bed -29 --out "$P/final/hook.mp4"
   ```
   Don't run two video encodes at once: they stall each other.
10. **Check the finished file, not the plan.** `$PY $S/cuts/mksrt.py "$P/final/hook.mp4" "$H/heard.srt"` transcribes it: compare with the lines you chose.
    `$PY $S/cuts/syncspikes.py "$P/final/hook.mp4" "$H/edl.json" 0` checks picture against the cut list (cuts hidden under a card or a move give weak or no
    spikes). Look at a contact sheet of real frames, and listen once.
11. **Show the hook alone first.** Then join it to the body: `python3 -c "import sys; sys.path.insert(0, '$Y'); import inserts; inserts.join(['hook.mp4', 'body.mp4'], 'out.mp4')"`
    with full paths. Both files need the same size and frame rate.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** a b-roll card, when there is no real screen to show.
- **Look:** "natural documentary photo, available light".
- **Options:** `--shape 16:9`.

## Files

| File | What it is |
|---|---|
| `scripts/hook_template.py` | the hook: your lines at the top, the engine below. Runs as it is with `scripts/example/` |
| `scripts/example/` | invented bakery lines with word times and cuts, and three sample screens |
| `scripts/wordcheck.py` | moves words onto the moment they are said |
| `scripts/cuts/safecut.py`, `sc_words.py` | cuts inside real pauses; word times for the result |
| `scripts/cuts/cutread2.py`, `hear.py` | transcribe both sides of every cut, or any slice of the source |
| `scripts/cuts/pausecheck.py` | silences left in the edit |
| `scripts/cuts/mksrt.py`, `syncspikes.py` | check the finished file: words and picture sync |
| `scripts/cuts/sc_lib.py` | what counts as quiet. In a noisy room set `YT_QUIET` (dB) if cuts land badly |
| `reference/style.md` | choosing lines, measurements, sound |

## Rules

- Every word on screen is something the speaker says, or a fact visible in a capture.
- No emails, phone numbers, customer names, revenue, private addresses or keys in a capture.
- Real logos when a product is named, and only ones you may use.
- Music and sounds default to the free kit in `reels-shared`, made in code. Swap in your own licensed files if you have them.
