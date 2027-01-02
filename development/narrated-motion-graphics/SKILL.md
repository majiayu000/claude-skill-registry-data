---
name: narrated-motion-graphics
description: Make a narrated motion-graphics video from a script, entirely in code (HTML and GSAP, rendered with HyperFrames), with type, diagrams, UI, music and sound timed to the spoken words. Two looks are built in. Loud is black with a neon accent, huge condensed type and a comet that draws and cuts. Soft is warm paper, words that blur in, glass cards and quiet footage. Any other look can be built from a reference or a description. Use for an animated explainer, kinetic typography, "animate this script", motion graphics about a tool, idea or offer, or "make one like this video". Not for editing filmed footage, for a clean light-grey product explainer (clean-grey-explainer), a news item about an app feature (feature-news-reel) or a software demo (saas-product-demo).
---

# Narrated motion graphics

A script goes in. A 30-90 second video comes out: a voice, music, sound, and a picture that is one HTML
page drawn from time and rendered frame by frame. Type, diagrams and UI are code. Photographs and moving
footage, when the look wants them, are supplied or generated and placed by the same code.

The skill holds a working loop, two finished styles, a blank engine and a method for building any other look.

If `profile.md` exists in this folder, read it first: it holds the user's standing choices (brand colours and
fonts, handle, voice, music, sounds, spending rules). It isn't there after installing; offer to make one from
`profile.example.md`. Without it, use the defaults below and ask only for what you can't sensibly choose.

## Before starting

| | Default |
|---|---|
| Style | ask which register if it isn't clear: **loud** (energetic, a new event every third of a second) or **soft** (calm, tasteful, footage and quiet type). A reference video or a description of another look means a new style: see "Any other style" |
| Length | about 60 s loud (130-160 words), about 45-50 s soft (90-100 words). Under 30 s: see "Short films" |
| Frame | 16:9, 1920 x 1080, 30 fps. Vertical only when asked (`--size 1080x1920`) |
| Colours and fonts | from the profile; otherwise the style's preset |
| Ending | one clear thing to do or remember on the end card. If it promises something (a reply, a file), say in the report whether that is set up |

**Needs:** macOS (what this was built and tested on), Node (for `npx`), `ffmpeg`, the reels-shared and
motion-toolkit skills from this repo, and the Python set up by the repo's installer. HyperFrames is pinned to
0.10.41; the first run fetches it and a browser to render with. The voice can be a narration file you
recorded, or any text-to-speech you have the rights to use. Sounds and music beds come with reels-shared: they
are made in code and free to use, and you can swap in your own licensed files. Ask before spending the user's
money on a voice or on pictures.

## The loop

```bash
SKILL_DIR=~/.claude/skills/narrated-motion-graphics
PY=~/.cache/reels-edit/venv/bin/python
```

Run everything after step 1 from the project folder.

### 1. Scaffold

```bash
$PY "$SKILL_DIR/scripts/new_project.py" <name> --style loud|soft|blank [--size 1080x1920] [--accent "#c8ff1f" --second "#ff2bd6"] [--handle "@name"]
```

A plain name makes `~/reels/<name>` (set `REELS_HOME` to use another folder). `blank` is the starting point for a look of your own (`reference/new-style.md`). The project builds at once
with a short example scene (`$PY tools/snap.py first 0.8,2.6,5.6`). Read `src/scenes/01_example.js`, then
delete it. To study a whole film first, scaffold one with `--style loud --example` or `--style soft --example`.

### 2. Script, then draft timings

Write `script.txt`, one sentence or clause per line.

- Open on the claim or the question in the first two seconds. No greeting.
- Short spoken sentences, one idea each. Every sentence must be drawable: if you can't say what is on
  screen for it, rewrite it.
- One turn ("here's the part people miss"), one honest limit, a last line that lands.
- Plain words, and only true claims.

```bash
$PY src/voice.py --draft && $PY src/build.py
```

Draft timings come from the text alone, so the picture can be built and judged before there is a voice.
The command prints each word with its index (`21:words.@7.39`). Those indexes are how everything is timed.

### 3. Storyboard

Read `reference/craft.md` (the rules every style obeys) and the chosen style's `styles/<style>/style.md`.
Then write `STORYBOARD.md` in the project, one row per clause: the words (with their indexes), what
appears, which pieces, how it arrives and leaves.

### 4. Build the scenes

One file per scene in `src/scenes/NN.js`, inlined in name order. The pieces are listed in
`styles/<style>/engine.md`; `examples/` holds a whole film in each style to learn patterns from (write your
own pictures and wording). Loop on one scene at a time:

```bash
$PY src/build.py && $PY tools/snap.py s03 6.9,7.4,7.6,8.2 4 400      # then Read work/snap/s03.jpg
```

Take every time from the words: `W[i]` when word i starts, `WE[i]` when it ends. Things arrive on a word's
start; a scene leaves after its last word's end.

### 5. Pictures and footage (when the style uses them)

`reference/footage.md`. In short: make stills first and look at them; animate only the ones that work;
smooth the clips before slowing them; declare each use in `src/plates.json`. `$PY tools/placeholders.py`
makes stand-in clips so the scenes can be built first. Say what anything will cost before spending.

### 6. Voice

Any audio file of the narration, saved in `work/`:

```bash
$PY src/voice.py <take>.mp3 [speed]        # prints "N script words; N heard"
```

If the counts differ, a word was dropped or added: fix the line or retake. Pacing (how much quiet after
sentences) is set in `project.json` → `pace`.

### 7. Music, and timing the voice to it

Save the track as `work/music-edit.wav`, about a second longer than the film. The free beds are in
`~/.claude/skills/reels-shared/kit/music/`; they are even, so set `music_bed` in `project.json` (about 0.25) and run
`$PY src/music.py`. No music at all is fine too: skip this step.

For your own track, run `$PY src/music.py --events` first. For a track with hits and lifts, choose which words land on them
(`work/anchors.json`), rerun the voice, then the music. For an even ambient track set `music_bed` in
`project.json` instead. Details in `reference/audio.md`.

### 8. Sound effects

Fill in the plan in `src/mix_sfx.py` with the same word indexes as the picture, then run it. Every sound
belongs to something visible. Loud films use many; soft films a handful, quiet. It uses the reels-shared sounds
unless `sfx_library` in `project.json` points at your own folder.

### 9. Check it as motion, then render

```bash
$PY src/build.py
$PY tools/lastwords.py                                   # is each sentence still whole when its last word ends?
npx --yes hyperframes@0.10.41 render -q draft -o renders/draft.mp4
$PY tools/deadair.py renders/draft.mp4                   # still and empty stretches (see its header for what it can't see)
$PY tools/strips.py renders/draft.mp4 all 0 <length> 2.5 8 300    # the whole film on one sheet: layout, holds, empty frames
$PY tools/strips.py renders/draft.mp4 m1 0 6.4                    # then 7.5 fps, 6.4 s a sheet, start to end: m2 6.4 6.4, m3 12.8 6.4 ...
$PY tools/levels.py renders/draft.mp4                    # loudness, voice against music; prints OK or what to change
npx --yes hyperframes@0.10.41 render -q high -o renders/<name>-v1.mp4
```

The 2.5 fps sheet is an overview; arrivals and scene changes take 0.2-0.5 s and only show at 7.5 fps, so
read those sheets for the whole film, every one. Look for what stills can't show: does each row differ from
the one above, does anything collide with a moving subject, does anything sit empty. Rerun `lastwords.py`
whenever the pacing changes. To re-render only a stretch while fixing it:
`npx --yes hyperframes@0.10.41 render -q draft --start 6 --end 12 -o renders/part.mp4`.

### 10. Deliver and report

Copy the approved render to `final/` in the project (`~/reels/<name>/final/`). A film with footage or grain can pass 100 MB; make a smaller copy for
phones (`ffmpeg -i in.mp4 -c:v libx264 -b:v 4000k -maxrate 5500k -bufsize 11000k -preset slow -c:a aac -b:a 192k out.mp4`).
Fill in `LICENSES.txt`.

Say plainly what you measured (frames, strips, last-word check, loudness) and what you could not do: you
cannot watch it play or hear it, so pacing feel and the mix are the user's to judge. Give what was spent, if anything,
and anything on screen that promises something not yet set up.

## Short films (under 30 seconds)

- 45-70 words. One idea, one example, the ending. The "turn" and the "honest limit" can share a
  sentence or go; don't spend two of seven sentences on them.
- Set `tail` in `project.json` to 2-2.5 s (the presets' 3-3.5 s is a seventh of a 20-second film) and, in the
  soft style, `min_stop` to about 0.38.
- Five or six scenes at most; each still needs its own arrival, something alive while it holds, and a
  designed exit.

## The two built-in styles

| | loud | soft |
|---|---|---|
| Ground | pure black, dot field, corner read-outs | warm paper, slow pools of colour, fine grain |
| Type | huge condensed caps, letters stretch in, two-line slams | one sans family, words blur in, a heavier accent word |
| Words on screen | highlighter-box caption plus big words | the narration itself is the type |
| Connective tissue | a comet that draws, cuts, splatters | footage plates and carry-overs |
| Scene changes | smear, glitch, cut-and-fall, flood | blur dissolve, white bloom, a card opening to full screen |
| Pace | 2.4-2.7 words/s, a new event every 0.3-0.5 s | about 2.1 words/s, a change every 0.7-1.5 s |
| Sound | energetic track with hits; many effects | ambient bed; a handful of quiet sounds |

## Any other style

When someone shows a reference, or describes a look that is neither of these, build the style rather than
bending one of the two: `reference/new-style.md`. The short version: get a reference video if you can
(a look described in words converges slowly), cut it into motion strips
(`tools/strips.py`), write down its grammar on one page, scaffold with `--style blank`, write the engine's
ground, type, moves and surfaces to match (taking pieces from the loud or soft engine where they fit), and
prove three moments in strips before building the whole film. Follow a reference's grammar; write your own
content.

## Motion layer (motion-toolkit)

`scripts/new_project.py` copies `ae-motion.js` from the motion-toolkit skill into `assets/`; `src/build.py` fetches it if the file is
missing. The project keeps that version (delete the file to take a newer one), and it loads after GSAP, so scenes have
`window.AE`. Use it for new motion in either
look: `AE.keys` (a keyframe track per property, any curve per segment, `smear` for motion blur from real speed), `AE.spring` / `AE.settle` (overshoot and settle), `AE.camera` (depth layers, dolly, roll, handheld), `AE.textRange` (AE range selector), `AE.matte.*`, `AE.trim`, `AE.tx.*` (speed-matched seams), `AE.words(...).at()` and `AE.beats(bpm)` for timing. In the loud style it replaces hand-tweened `filter: blur` smears with `keys(..., { smear })` and
`back.out` pops with springs; in the soft style it gives the camera glide real depth. Scene code already runs inside the
engine's clock: `AE.drive` adds its own setter-driven tween and coexists with `ticks`. Read the motion-toolkit skill before writing new motion. The look rules in `styles/*/style.md` and `reference/gotchas.md` still win.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** the plates: places, objects and textures.
- **Look:** "one sentence for the whole film: subject, light, palette, film stock".
- **Options:** `--shape 16:9 --size 4K`.

## Files

- `scripts/new_project.py`: start a project.
- `template/`: what every project gets (`src/build.py`, `voice.py`, `music.py`, `mix_sfx.py`, `tools/`).
- `styles/loud/`, `styles/soft/`: each has the engine (`film.src.html`), starter scenes, `preset.json`,
  `style.md` (the look and why) and `engine.md` (the pieces). `styles/blank/`: the same files with no look,
  to build a new style on.
- `reference/craft.md`: rules for every style. `reference/new-style.md`: building a style.
  `reference/footage.md`: generated and supplied pictures and clips. `reference/audio.md`: voice, music,
  sound, levels. `reference/gotchas.md`: the traps.
- `examples/loud-film/` and `examples/soft-film/`: two whole films (script, scenes, sound plan).
- `profile.example.md`: a blank profile. Copy it to `profile.md` and fill it in to set your own defaults.

When something outside this kit breaks, `npx --yes hyperframes@0.10.41 <command> --help` and `... check`
are the first places to look (HyperFrames' own skills have the full render contract).

## Phone safe area (9:16 versions only)

Backgrounds and footage fill the 1080x1920 frame, but every word, number, logo, card edge and label stays inside
**x 100-980, y 270-1590, and left of x 890 below y 1150** (a centred line down there is at most 700 px wide).
Phones crop the sides and the app covers the top, the bottom and the lower right. The loud and blank captions move inside it on their own
and the corner read-outs switch off; the scenes are yours to place (the loud and soft starter
scenes are laid out for 16:9). Giant type may bleed off the frame
as a design choice, but any word the viewer has to read sits inside the box. The measurements are in
`~/.claude/skills/reels-shared/docs/safe-area.md`.

Check before the slow render and again on the final, and look at every tile:

```bash
$PY ~/.claude/skills/reels-shared/tools/phoneview.py renders/<name>-v1.mp4 --n 8 -o work/phone.jpg
```
