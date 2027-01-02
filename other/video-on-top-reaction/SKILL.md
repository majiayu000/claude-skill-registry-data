---
name: video-on-top-reaction
description: Turns 30 to 60 seconds of someone talking to camera into a vertical reel explained with real video clips. The speaker is full frame about half the time in a locked crop. When they name something, a split opens with a clip on top and the speaker below, or the clip fills the screen. Includes a big headline word with a comet of light, a fast product montage, a wall of playing reels, running captions, film burns and quiet music. You supply the clips, and need the right to use them. Use for "clips on top and me below", "reaction split reel", "show examples while I talk". Not for whiteboard drawings (split-screen-whiteboard), paper cutouts (paper-pop-out), one uncut shot with words (glowing-keywords) or drawn glass graphics (glass-ui-graphics).
---

# Video on top, you below

One talking moment, 30 to 60 s, explained with real clips. Built in code: `pic.py` bakes the picture to one file, `words.py` writes
the type, HyperFrames renders it at 240 fps and the frames are blended down for real motion blur.

Read `docs/style.md` before choosing anything, `docs/plan.md` while writing the plan, `docs/references.md` when gathering clips.
A full plan to copy from: `examples/bakery-page/plan.py`. Two other openings for the same reel: `examples/hook-spoken` (said) and
`examples/hook-onscreen` (on screen only). The examples have no footage with them, so read them for the shape.

## Needs

- macOS (Apple Vision finds the face and cuts the speaker out; `swiftc` comes with the Xcode command line tools), `ffmpeg`, `npx`.
- The shared Python from this repo's `install.sh` (`~/.cache/reels-edit/venv`), and the `reels-shared` and `glowing-keywords` skills.
- 16:9 footage of one person talking. 4K is best: punch-ins use the spare pixels. 1080p works but looks softer.
- **Your own clips for the top half**, in a folder. Only use footage you filmed, licensed, have written permission for, or that is
  free to reuse. A clip found on social media is somebody's work: ask first, or leave it out. The tools never download anything.

## The rules that matter most

1. **If the user gives a list of moments, build that list and add nothing.** Guessed extras are what gets a reel rejected.
2. **Real clips, chosen by eye from contact sheets.** No mock-ups or placeholders in the finished reel, and not the speaker's own reel as
   the example unless they ask for it.
3. **One plain visual per line.** Show the thing being named. Don't act out a joke about it.
4. **Three layouts only:** speaker full frame, the split, a full-screen clip. Nothing floats over a blurred background. About half the
   reel is just the speaker.
5. **The camera is locked.** No head tracking. Moves are planned punches and slides of 0.62 s, with nothing between them.
6. **No visible jump cut.** Every head jump in the footage is listed in the plan with what hides it.
7. **Film burns are raw.** Screen-blended, brightest frame on the cut. Never tinted, blurred or softened. Three or four.
8. **Words are mostly small captions.** Four big lines at most. None before it is said, none on the face.
9. **Grade lightly.** Skin stays natural.
10. **Music very quiet and calm**, or none.

## Steps

```bash
S=~/.claude/skills/video-on-top-reaction
PY=~/.cache/reels-edit/venv/bin/python
mkdir -p ~/reels/my-reel && cd ~/reels/my-reel      # $REELS_HOME if you set one
```

Run long steps in the background.

1. **Choose the moment.** One idea that stands alone, 30 to 60 s. Transcribe the recording with
   `$PY ~/.claude/skills/reels-shared/tools/transcribe.py talk.mp4 -o words.json`. Write down the lines and, for each, the plain visual.
   Show the user the lines and visuals before building, unless they already gave the list.
2. **Cut.** Write a spec (format in `tools/cutreel.py`) and run `$PY $S/tools/cutreel.py spec.json cut/`. It snaps to real pauses, evens
   the voice and prints what is heard either side of every join. Read that print: a clipped ending or a leaked word shows there.
   `no pause near ...` means the words run together there: choose another point.
3. **Start the project.** `$PY $S/tools/new_reel.py reel/ cut/` measures the face, finds every jump (also ones already in the footage),
   checks whether the camera was nudged between recordings, and writes `build/plan.py` with captions for the whole reel. Look at
   `reel/qa/faces.jpg`, read `reel/words.txt`, and fix misheard words with `FIX`. Then `cd reel`.
4. **Clips.** `$PY $S/tools/refs.py look ~/my-clips` makes a contact sheet of every file. Choose by eye, then
   `refs.py keep <name> <file> --credit "..." --from S --dur S` puts the part you want in the library. See `docs/references.md`.
5. **Write the plan.** Hide the jumps first (`CAM`, `BURNS`, `REFS`, `MORPH`), then the visuals, the headline, the captions.
   `$PY build/check.py` until it says `plan: ok`. For an app screen where a file is dropped and a prompt typed:
   `$PY build/ui/build_ui.py --text "..." --file name.mp4`.
6. **Look at stills.** `$PY build/pic.py --at 0,33,138 qa/a.jpg 6` takes frame numbers and shows the picture alone, in seconds.
   For the words too: `$PY build/words.py; $PY build/pic.py; $PY build/mix.py; bash build/snap.sh t 0.5,1.2,3.4 8 260`.
7. **Sound.** `$PY build/mix.py`. The track is fitted to a whole number of bars so the reel loops. If it reports more than 2.5 % off
   speed, change `NF` by up to a second of real footage, or use another track (`assets/audio/music.wav`, and its bar length in `MUSIC`).
8. **Watch it move.** `zsh build/preview.sh`, then `$PY build/strips.py preview_1080.mp4`. Open `qa/jumps.jpg`, `burns.jpg`, `slide.jpg`,
   `loop.jpg`, `first7s.jpg` and `phone.jpg`. Stills hide a glitchy cut; the strips don't. Never skip this step.
9. **Finish.** `zsh build/finish.sh` (240 fps, blended; several minutes), then `zsh build/qa.sh`. `qa/_w/qa.txt` must show: the transcript
   matching both channels, -14 LUFS, peak at or under -1.5, no black or frozen frames, no early word, last frame against first under 3.
   `lock: ok` means the room never moved between the planned moves.
10. **Deliver** in `~/reels/<project>/final/`: `renders/final.mp4`, `qa/cover.jpg`, and `CREDITS.txt` naming each clip, its maker and why it may be
    used (copy the lines from the library's `SOURCES.txt`). Tell the user which clips are in the reel. Never post it for them.

## More hooks for a finished reel

`examples/shift.py` puts another opening on a finished plan and moves the rest along. `examples/hook-spoken` takes the line from another
take; `examples/hook-onscreen` puts the gist over the first clip, never said. Copy the finished plan to `build/v9.py`, `shift.py` beside it,
and start from one of those plans. The new cut needs its own `cut_4k.mp4`, `voice.wav` and words; words the new cut no longer says are
marked `"gone": true` in `words_aligned.json`, so the numbering holds.

## Standing rules

- Nothing private on screen: no emails, phone numbers, client names, revenue, keys, sidebars. `codewall.py` filters the code it shows for
  paths and links; look at it anyway.
- No invented numbers or claims. Only words that are said, except an on-screen hook the user asked for.
- Ask before anything that costs money.
- Phone safe area: x 100 to 980, y 270 to 1590, and x under 890 below y 1150 (`reels-shared/docs/safe-area.md`).

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** a still for the top half, only when no real clip or screenshot exists.
- **Look:** "natural documentary photo, available light".
- **Options:** `--shape 4:3`.

## Files

- `engine/`: copied into each project's `build/`. `base.py` (defaults), `pic.py`, `light.py`, `wall.py`, `codewall.py`, `words.py`, `mix.py`,
  `check.py`, `capcheck.py`, `scan.py`, `strips.py`, `lock.py`, `grid.py`, `ui/` (the app screen) and the `.sh` steps.
- `tools/`: `cutreel.py`, `new_reel.py`, `refs.py`, `plan_template.txt`.
- `assets/`: fonts, two whooshes and a calm music bed. The sounds and the music were made in code for this repo and are free to use.
  Swap in your own licensed files if you like.
- Film burns come from `reels-shared/kit/burns/v` (`FILM_BURNS` points somewhere else).
