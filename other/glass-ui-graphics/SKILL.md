---
name: glass-ui-graphics
description: Turn a cut talking clip (a 15 to 30 second hook, or a whole reel up to 90 seconds) into a 9:16 motion-graphics edit built from glass objects. Each sentence is one scene with one colour world and one glass object that pictures it, such as an orange phone or a green clock orb. The speaker appears as a cutout in a navy studio about half the time, words land one at a time, and scenes push into each other with no cuts. Use when someone asks for a glass UI reel, glass graphics, colour worlds, or a reel that is half speaker and half graphics. Not for full-frame footage with big words (big-word-app-cards), captioned or board reels (long-video-to-reels, demo-board-shorts, paper-pop-out) or faceless explainers (clean-grey-explainer, narrated-motion-graphics).
---

# Glass UI graphics

A dense 9:16 edit for a talking clip, in code (HyperFrames: HTML + GSAP, rendered frame by frame). Two worked examples:
`examples/bake-rye/index.html` (18 s, 5 scenes) and `examples/pottery-lessons/` (a whole 78 s reel in 13 scenes; its NOTE.md
shows how a long film is put together).

The look is in `docs/style.md`. Read it before writing any scene: the scene shapes, the type, where words
may sit, how scenes change, the sound table, the kit helpers and the things that break.
Also load the `hyperframes` skill for the render contract (its rules are why the kit is shaped the way it is).

## Rules that shape it

- No hard cuts. Slow, smooth pushes, and not many of them: one scene per sentence.
- The speaker is on screen about half the film, in graphic-only scenes the rest. The face is real footage, never an AI version.
- Cover the whole thought, payoff included. New sections get new objects in the same style; the examples are not a script.
- Words sit above the head, never on the face or chest. Only what is said goes on screen: no invented numbers, names or claims.
- Nothing private on screen.

## Needs

- macOS with Xcode's command line tools (`swiftc`, for the Apple Vision mattes; Apple Color Emoji), `ffmpeg`, Node
  (`npx hyperframes`, 0.10.41 was used) and the Python made by this repo's `install.sh`.
- **A 16:9 clip that is already cut**: retakes, ums and dead air removed, no word clipped. Take the whole
  thought: the hook, the answer and the sign-off. A piece that ends before the answer reads as cut off, however good
  it looks. That is usually 15 to 90 s; past about 30 s read "A whole reel" below before planning. Raw footage: cut it
  first with `long-video-to-reels`.
- **A cut clip has jump cuts in it.** The cutout plays the clip straight through, so a jump inside a studio scene
  shows. Put scene changes on the clip's own cuts where you can, and keep any other jump inside a graphic-only scene.
  To find them: `$PY $S/tools/jumps.py cut.mp4`.
- **Look at where the mic sits.** At chest height there is nothing to do. Against the jaw, the default
  cutout bites a piece out of the chin; the fix is a keep box round the mic head only (step 4).

## Steps

```bash
PY=~/.cache/reels-edit/venv/bin/python
S=~/.claude/skills/glass-ui-graphics
```

Projects go in `$REELS_HOME` (default `~/reels`). Tools print what they wrote; each has a docstring with its options.

1. **Word timings.** `$PY ~/.claude/skills/reels-shared/tools/transcribe.py cut.mp4 -o words.json`. Check the spelling.
2. **Scaffold.** `$PY $S/tools/new_reel.py ~/reels/<project> --clip cut.mp4 --words words.json` (`--voice voice.wav` for a
   cleaned voice, `--from`/`--dur` to take a piece, `--music track.wav` or `--no-music`; `--hold 0.9` if the piece stops right
   on the last word, so the last frame holds under silence, the ending is not clipped and the last scene is not
   under 2 s). You get `src/base.mp4`, the audio, `words.txt`, the assets, `cutout.json` and
   an `index.html` holding the kit and three starter scenes. The film is exactly as long as the clip.
3. **Mattes and face.** `$PY $S/tools/prep.py ~/reels/<project>` (about 10 s plus 7 s per second of 4K clip).
   The person matte comes from `cleanmatte.py` in reels-shared; look at `qa/matte.jpg`. `"mode": "person"` in `cutout.json` is the cleanest
   cutout: no mic, no chair, no rim of the wall. The default `"subject"` keeps the mic and what the speaker holds.
4. **Cutout check, then bake.** `$PY $S/tools/cutout.py ~/reels/<project> --at 1` and look at
   `qa/cutout/sheet_1.00.jpg`: the head centred with the hair top near y 910, clean edges, the mic whole or wholly
   gone. Try two or three moments, including one with the hands up.
   - A bite out of the chin, or the mic chopped flat: the mic is by the jaw. Add a keep box in `cutout.json`
     round the mic head only, in 2560x1440 px (for example `"keep_boxes": [[1020, 795, 260, 100]]`). A bigger box brings
     a chair headrest in with it.
   - Small bits floating beside the head (a corner of the headrest, flickering): `$PY $S/tools/onepiece.py
     ~/reels/<project>` keeps only the biggest shape on every frame. Run it after the keep box is right. Its `THIN` line
     lists bits hanging on by a thread, which `--open A-B` removes in the frames you name.
   - A dark fleck or a patch of mesh left of the ear or jaw that comes and goes as the speaker leans: the
     person matte has taken a mesh headrest for part of the head. `$PY $S/tools/onepiece.py
     ~/reels/<project> --chair` drops dark pixels just outside the face there (it finds the face by skin colour, so check it
     on every speaker). Look at a frame-by-frame strip afterwards; it can nibble a tuft of hair at the temple.
   - A black headrest touching the neck: `$PY $S/tools/chairkill.py ~/reels/<project>` (look at
     `qa/chairkill.jpg`, move `--zone` so it ends above the mic). It needs a chair that stays still and a warm
     wood-coloured wall; otherwise leave it and make sure those frames fall in a graphic-only scene.
   - Desk included: `limit_above_y`, or `"mode": "person"`. Too big or too small in frame: `"zoom"`.
   When it is clean: `$PY $S/tools/cutout.py ~/reels/<project>` writes `assets/v/cut.webm`. The starter renders now.
   Then look at the whole clip once, not three moments (islands come and go):
   `ffmpeg -c:v libvpx-vp9 -i assets/v/cut.webm -filter_complex "color=0x0c2c5f:s=1370x1318:r=30000/1001[bg];[bg][0:v]overlay=shortest=1,crop=700:560:150:200,select='not(mod(n\,9))',scale=280:-1,tile=13x6" -frames:v 1 -update 1 qa/cut_contact.jpg`
   (one tile every 0.3 s). Only the studio scenes have to be clean.
5. **Plan the scenes from the words.** One scene per sentence, 2 to 5 s each, 4 to 6 scenes for a short piece (a
   whole reel: see below). For each: which shape (hook, glass tile, studio word, colour world; open and end on the
   speaker, alternate speaker and graphics), the light words, the one or two heavy words, the object and what it does on
   which word. Pick the one serif word of the film. Mark each scene change as an object match or a defocus push, and the
   one or two defocus pushes that get a burn. Write scene changes as frame numbers.
6. **Write the scenes** in `index.html`, replacing the starter: scene markup in the body, then the `win`/`xfade`
   lines, then each scene's animation. Copy shapes from the examples rather than inventing new parts. Each studio
   scene has its own cutout `<video>` whose `data-start` and `data-media-start` are the scene's start. Burn tags
   and their `tail()` lines come from `$PY $S/tools/burn.py <clip> --cut <frame>`. Place each sound by its peak
   (table in `docs/style.md`).
7. **Check as you go.** In the project: `npx --yes hyperframes@0.10.41 check --json` (zero errors), then
   `npx --yes hyperframes@0.10.41 snapshot --at t1,t2,... --no-end -o qa/snap` and look at the frames: one mid-scene and one
   mid-change for every scene.
8. **Finish.** `$S/tools/finish.sh ~/reels/<project> [gain_dB]`: lint, 240 fps render, blend to 29.97 with motion blur,
   then it prints frame count and loudness and writes `qa/final/sheet.jpg`. The render is slow: expect many times the
   length of the film. Then make a strip across every scene
   change (`$S/tools/strips.sh renders/final.mp4 <change - 0.5> 1.0 29.97 15 200 qa/final/cut_N.jpg`) and look at
   each: no frame should jump.
9. **Phone view.** `$PY ~/.claude/skills/reels-shared/tools/phoneview.py renders/final.mp4 --n 12 -o qa/phone.jpg` and look at
   every tile: the face, the words and every object that matters inside the green box, nothing under the app's
   header or buttons.

## A whole reel (30 to 90 s)

`examples/pottery-lessons` is the worked example. What changes from a short piece:

- **Scenes follow the clip's own jump cuts.** List every jump and make most of them scene changes. Alternate speaker and
  graphic-only scenes all the way down, so no stretch is all graphics and the face keeps coming back. Scenes run 3 to 10 s
  here; a long one stays alive because its object changes two or three times (a word swapped for the next, a chip
  dropping in, a pile spreading into a row).
- **A jump that lands inside a studio scene gets a punch**, not a scene change: `punch("#sNpz", t, 1, 1.08)` puts
  half a second of slow push on the speaker with the cut in its middle, and the words on screen swap on the same beat
  (`gone()` the old ones). Alternate in and out down the film. A jump inside a graphic-only scene needs nothing.
- **Every section gets its own object, drawn from what is said** in that sentence: a bookmark that fills on
  "save", a phone that stands up on a tripod, a checklist that ticks, a chat bar that takes a file and a skill,
  a timeline being cut, clips fanning out, a waveform, slides dealt into a carousel, a Follow button being
  pressed. Same glass, same type, same moves; no object used twice.
- **Real logos** for every tool or site that is named (`docs/style.md`, app tiles).
- **Scene changes**: object matches between a studio scene and the graphic that follows (push into the small thing
  just named), defocus pushes back to the speaker. At most 4 burns in the whole film, on the turns of the story
  (problem to answer, answer to result, into the sign-off), none twice.
- **One serif word** still, on the line that carries the promise.
- **Music.** The beds in `reels-shared/kit/music` run about a minute. For a longer film join a bed to itself on a bar line
  with a 30 ms crossfade and land its last hit on the last scene change. Under a full voice it sits lower than in a
  hook: about -30 LUFS against a -14.5 LUFS voice.
- **Build it in parts.** One file gets unwieldy past six scenes: keep scene markup, each scene's animation and the
  extra CSS in separate files and join them into the scaffold with a short script that also places burns and sounds by
  frame number.
- **Check more.** A snapshot mid-scene and mid-change for all scenes, a strip across every scene change and every
  punch, the single frames either side of each punch at full size (a matte that is a frame off shows there and
  nowhere else), and the cutout contact sheet for every studio scene, not only the first.

## What to look for

- Every word on screen appears on the frame it is spoken, spelled as spoken, and nothing is shown that is not said.
- No text over the face or chest. Words clear the hair (remember heavy rows overflow their box).
- No scene change is a cut: every strip shows a push, a dissolve and a settle, both in the same direction.
- Moves are eased (about 0.4 s out, 0.85 s in). Nothing snaps, nothing bounces back.
- Burns: at most 3 or 4, none twice, never milky over the face for more than a few frames.
- The cutout has no chair, no chopped straight edge, and no jump cut showing inside a studio scene.
- Loudness about -14 LUFS, peak under -1 dBFS. The tools measure the mix; listen to it before posting.

## Deliver

Copy `renders/final.mp4` to `~/reels/<project>/final/`. Delete `renders/master_240.mp4` once the film is approved.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** the thing inside a glass tile or a phone screen.
- **Look:** "glossy 3D object, frosted glass and soft studio light, one accent colour".
- **Options:** `--cutout`.

## Files

```
engine/kit.css, kit.js, template.html   the look and the helpers; new_reel.py inlines them into index.html
tools/new_reel.py    scaffold            tools/prep.py      mattes + face (Apple Vision, builds Swift helpers once)
tools/cutout.py      the colour cutout   tools/chairkill.py headrest fix for a black chair (still chair only)
tools/onepiece.py    drops floating islands from the cutout (--open thin bits, --chair mesh headrest by the ear)
tools/burn.py        burn tags by frame  tools/finish.sh    lint, 240 fps render, blend, report
tools/jumps.py       the clip's own jump cuts
tools/strips.sh      frame strips        tools/blend.sh     the 240 to 29.97 fps motion-blur blend (used by finish.sh)
assets/fonts         Inter Tight (open licence)
assets/sfx, burns    sound effects and film burns, made in code, free to use; swap in your own licensed files
docs/style.md        the look, piece by piece
examples/bake-rye/   a short film to read, with a note on how it differs from a scaffold
examples/pottery-lessons/   a whole 78 s reel: 13 scenes, punches, five worlds
```

`big-word-app-cards` uses this skill's scaffold and finishing tools, so keep the two together. Music defaults to
`reels-shared/kit/music/bed-upbeat.wav`, also made in code.
