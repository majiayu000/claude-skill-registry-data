---
name: reels-shared
description: Shared helpers for the reels-edit video styles, installed with every style. Word timings from a clip (transcribe.py), a phone safe-area check for vertical video (phoneview.py), a person cutout so words can sit behind the speaker (cutout.py), pictures from an image model with your own Gemini or OpenAI key (picture.py), and a free kit of sound effects, music beds and film burns made in code. Use directly when someone only wants word timestamps for a clip, a check of what a phone hides on a Reel, a transparent cutout of a speaker, a picture made with an image model, or the kit files. For a finished edit, use one of the style skills.
---

# Shared helpers

```bash
PY=~/.cache/reels-edit/venv/bin/python        # made by install.sh
S=~/.claude/skills/reels-shared
```

| Need | Command |
|---|---|
| Word timings `[{"w","s","e"}]` | `$PY $S/tools/transcribe.py clip.mp4 -o words.json` |
| What the phone hides on a 9:16 video | `$PY $S/tools/phoneview.py reel.mp4 --n 8 -o phone.jpg` (rule: `docs/safe-area.md`) |
| A clean matte of the speaker, plus the clip with no rim of the wall on their edge | `$PY $S/tools/cleanmatte.py clip.mp4 matte.mp4 --fg clean.mp4 --sheet look.jpg` |
| The speaker as a transparent webm | `$PY $S/tools/cutout.py clip.mp4 T0 T1 out.webm --kind person` |
| A picture from an image model, cutouts included | `$PY $S/tools/picture.py make "a brass bell" bell.webp --cutout` (read `docs/pictures.md` first) |
| Make the sound and music files again | `python3 $S/tools/make_sounds.py` |
| Make the burns again | `$PY $S/tools/make_burns.py` |

Read the words after transcribing: names and numbers are where it slips, and every style lands each word on the frame it is spoken.

## The cutout

`cleanmatte.py` is the one cutout tool. Apple Vision finds the person; the rest is what makes it clean: it lines the edge up with the real edge in the picture, holds it
still where the picture is still, takes the wall colour off it, and on a tripod shot learns the empty room so the mic goes too. Merge the matte with the `--fg` file, not
with the original clip, and add no blur or contrast. Give it the whole camera frame and crop afterwards. It takes about 7 s per second of 4K clip.

What it cannot do: a very fast hand can lose a bit of sleeve for a frame, dark clothes on a dark chair have no edge to find, a chair or a lit thing right beside the head can leave a sliver, and someone bent over with no face showing is
missed by Vision itself. Always look at the sheet.

## The kit

`kit/sfx/` (26 sounds), `kit/music/` (four beds: upbeat, calm, steady, warm pulse) and `kit/burns/v` and `kit/burns/h` (seven light
leaks, vertical and wide) were all made by the two scripts above. Nobody else's recordings are in them, so they are free
to use in your videos. They are plain on purpose. Your own licensed music, sounds and real burn footage will sound and look
richer: drop them in with the same file names, keep each sound's peak and each burn's brightest frame in the same place, and nothing else changes.

A burn is screen blended over the scene change with its brightest frame (`peak_frame` in `burns.json`) on the cut.

Needs macOS (the cutout uses Apple Vision and builds with `swiftc`), `ffmpeg`, and the Python environment from `install.sh`.
