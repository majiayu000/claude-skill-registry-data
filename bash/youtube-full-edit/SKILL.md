---
name: youtube-full-edit
description: Edits a talking-head YouTube video end to end, 16:9, from the raw recording to an upload-ready file and .srt. The person fills the frame, cut tight with no clipped words; hard jump cuts hide inside small camera moves. Graphics appear only when a source is named or a system is explained, as recreated app windows, real page captures and diagrams that float over the footage and connect along one line. Also handles screen-recorded tutorials with fast-forwards, and 3D screenshots with zooms and marker highlights. Use for "edit my YouTube video", "turn this raw recording into a finished video", "cut this and add graphics", "edit my screen recording tutorial". Not for vertical clips (long-video-to-reels), only the opening hook (youtube-hook-intro) or a plain cut with no graphics (youtube-simple-cuts).
---

# YouTube full edit

Turns a raw recording of someone talking into a finished 16:9 video. Most of the work is cutting. Graphics explain things;
they do not decorate. This skill is also the engine that youtube-simple-cuts, youtube-broll-edit, youtube-hook-intro and
youtube-split-captions run on.

## Needs

- macOS 26 or later on Apple silicon for the on-device transcriber. On an older macOS, `setup.sh` installs a faster-whisper
  wrapper under the same name. Vision, Core Image and AVFoundation do the rest, so this does not run on Windows or Linux.
- Xcode command line tools (`swiftc`), Node 22 or later, `ffmpeg` and `ffprobe` on PATH, and the Python environment from this repo's
  `install.sh` (`~/.cache/reels-edit/venv`).
- HyperFrames (run through `npx`, pinned to 0.10.41) and its own skills, which hold the composition rules.
- From this repo: `motion-toolkit` and `reels-shared`. The flow style also uses `demo-board-shorts` (recreated app windows)
  and `long-video-to-reels` (its cutter and renderer).

Set up once. It compiles the Swift tools into `~/reels/_tools`:

```bash
bash ~/.claude/skills/youtube-full-edit/scripts/setup.sh
```

Projects live in `~/reels/<project>/`: `work/` (transcript, cut list, plans), `gfx/` (compositions, base clip) and `final/`.
Set `REELS_HOME` to keep them somewhere else, for example on a big drive.

## Pick the look

1. **Flow (the default).** One board of scenes floats over the video and the camera flies between them. Read
   `reference/flow.md`. Worked examples: `scripts/flow_template.py` (one section) and `scripts/flow_full_template.py` (a
   long video, rendered in chunks).
2. **Liquid glass figures.** Animated figures in calm glass cards beside the speaker: a chart, a map, an agent wired to its tools. Read
   `reference/style.md` and `reference/figures.md`. Worked example: `scripts/figures_template.py`.
3. **Screen-recorded tutorial.** The recording stays as it is, waits become fast-forwards, and a real page takes over the app window
   now and then. See "Screen-recorded tutorials" in `reference/pipeline.md`.

Both templates run without footage (a plain stand-in is drawn), so you can look at the style before you edit anything.

## The rules

1. **Mostly cutting.** Keep the last clean take of each line, shorten dead air, and leave the person on screen. If a sentence
   works without a graphic, it does not get one.
2. **Graphics only for a source or a system.** Someone names an article, a study, a site or a screen: show the real thing. They
   explain how something works: show one connected visual for as long as they explain it. Nothing for lists, opinions, stories or claims.
   Two or three visuals in 100 seconds is plenty.
3. **Never clip a word.** Cuts snap to the loudness envelope with room for the voice to fade. The validator must report 0
   problems, and a re-transcription must still hear every kept word.
4. **Hide hard jump cuts inside a move.** A state change or a small camera move (wide to 1.09) centred on the cut. Cuts where the head
   barely shifts stay plain.
5. **Never cover the face.** Graphics go beside the person or in the chest band under the face, and the camera slides them aside to make
   room.
6. **Words on screen are labels.** Montserrat (or Helvetica) for the main text, one accent phrase in Helvetica Neue italic, JetBrains Mono for
   code. No all-caps slams, chrome text, stamps, sheen sweeps or glow pulses.
7. **Real logos** in full colour when a product is named. `long-video-to-reels/scripts/fetch_logo.py` gets one.
8. **Quiet sound.** Pops, ticks and dings far under the voice; no music on long videos unless asked. Final mix at -14 LUFS, peaks near
   -1 dBTP, the same level on both channels.
9. **No burned-in captions on long videos.** Ship an .srt. Captions on screen are for vertical clips.
10. **Nothing private on screen**: emails, phone numbers, client names, keys. Crop, blur or recapture.
11. Every number on screen is one the person said or one that is in the source. Mock screens hold plain placeholder text.

## Steps

Commands, parameters and gotchas are in `reference/pipeline.md`. The short version:

1. **Work folder.** `W=~/reels/<project>/work; T=~/reels/_tools; S=~/.claude/skills/youtube-full-edit/scripts`.
2. **Sound and words.** `$T/audio <video> $W/audio.wav $W/env.txt`, then `$T/stt2 $W/audio.wav $W/words.jsonl`.
3. **Read the whole transcript** and choose the takes. Tell the person what you plan to cut if it changes what they say.
4. **Cut.** Flow: `long-video-to-reels/scripts/reel_cut.py`. Glass figures: write `$W/keep.json`, then `python3 $S/edl.py $W`.
   Both end with a validation line that must say 0.
5. **Beat sheet.** For each source or system: which visual, which words it lands on, where the person sits. Capture pages now
   (`reference/screens.md`).
6. **Base clip.** The cut footage with the mixed voice, then `python3 $S/grade.py base.mp4` if the picture is dark.
7. **Build.** Copy the closest template into `work/` and rewrite its scenes to the words.
8. **Look before you render.** `npx --yes hyperframes@0.10.41 check --json`, then snapshots at every beat. Look for covered
   faces, cut-off edges, small text and low contrast.
9. **Show a 1 to 2 minute sample** before a long render. A 4K minute takes about 5 minutes to render.
10. **Render, mix, check.** Length, loudness, both channels, and a re-transcription of the finished file.
11. **Deliver** into `~/reels/<project>/final/`: the mp4, the .srt (`captions.py` or `flow_srt.py`), and if asked, title options, a
    description and chapters taken from the edited times.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** a picture inside an animated figure.
- **Look:** "clean photo, soft light, neutral background".
- **Options:** `--cutout`.

## Files

| Path | What it is |
|---|---|
| `scripts/setup.sh`, `scripts/paths.py` | builds the tools; every path and its environment variable |
| `scripts/ytkit.py` | one HyperFrames composition over the footage (`Comp`), snapshots and renders |
| `scripts/flowkit.py` | the flow style: `Flow`, `Board`, `Words` |
| `scripts/fx/` | 18 effects and `lab.py` to try one (`fx/README.md`) |
| `scripts/screenkit.py`, `capture.mjs`, `ocr.swift` | screenshots and recordings in 3D with annotations |
| `scripts/inserts.py` | long videos: render each cutaway as a short clip and lay them over the base in one pass |
| `scripts/edl.py`, `cutdiff.swift`, `words_at.py`, `timeline.py` | the cut, head-jump scores, edited word times |
| `scripts/render.swift`, `grade.py`, `music.py`, `captions.py` | base clip and voice chain, grade, music bed, .srt |
| `scripts/isolate.swift`, `clean_mix.py`, `matte.swift` | noisy audio, person matte |
| `scripts/obs/` | the screen-recorded tutorial pipeline |

## Change the look

House colours are orange `#FF6A13` and `#FF8A3D` with a little blue `#4C8DFF`. Change them in `scripts/fx/_base.js` (`FX.brand`), `scripts/flowkit.py`
and at the top of the template you copied. For new motion, read the `motion-toolkit` skill: `ytkit` loads its
`ae-motion.js` into every composition as `window.AE` (keyframe tracks, springs, camera, mattes, trims).
