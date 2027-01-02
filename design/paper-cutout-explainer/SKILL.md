---
name: paper-cutout-explainer
description: Make a faceless 9:16 explainer of about 24 seconds that looks like handmade paper stop-motion. Photo cutouts with a white scissor border land on torn paper, a hand with scissors cuts a figure out of its backdrop, one long camera move climbs a tower into the sky, a newspaper headline gets struck out, and an old TV closes the film. Captions are a script line over one big word, timed to the voice. You bring a narration of about 48 words, or start silent. Use for "paper cutout video", "paper collage explainer", "stop motion style reel", "torn paper animation" or "vintage documentary look". Not for gold objects on dark posters (museum-poster-reel), clean interface graphics (clean-grey-explainer) or a video of someone talking (scrapbook-collage).
---

# Paper cut-out explainer

A 23.6 second narrated reel, 1080x1920, 29.97 fps, no speaker on screen. It is one finished film you copy and make your own.
The story inside is an invented example about a town and its cinema. Every piece is a separate paper cutout with its own
sway, so nothing is a flat picture.

## Needs

- macOS (the newspaper and the yellow tag use Bodoni, which macOS has; elsewhere they fall back to Georgia), `ffmpeg`, Node (for
  `npx`), and the Python environment from this repo's `install.sh`: `PY=~/.cache/reels-edit/venv/bin/python`
- The `reels-shared` skill next to this one (sounds, music beds, speech to text). `install.sh` installs it.
- A narration: a file you recorded, or any text-to-speech you have the rights to use. Optional for a first look.

## Steps

Run from this skill's folder. Projects go to `$REELS_HOME/<name>` (default `~/reels/<name>`).

```
PY=~/.cache/reels-edit/venv/bin/python
$PY tools/make.py new my-paper                               # silent, with the example's own times
$PY tools/make.py new my-paper --narration voice.wav         # or timed to your narration
cd ~/reels/my-paper
npx --yes hyperframes@0.10.41 snapshot . --at 1.4,2.9,4.9,6.2,6.9,8.8,11.2,13.4,16.1,17.9,20.1,22.6 --no-end -o qa/stills
npx --yes hyperframes@0.10.41 check
```

1. **Write the script to the scenes** (table below), 40 to 55 words. Each line needs one thing you can cut out of paper.
2. **Put it in `film.json`.** The captions are the script: every spoken word is in them, in order. `lead` is the script line,
   `big` the one word that matters (it sizes itself, best under 10 letters), `tail` the small end of the sentence. The newspaper
   headline is spoken too. The rest of the file is the other words on screen: title, search bar, tag, notes, laptop, end card.
3. **Record it**, copy it to `~/reels/my-paper/work/narration.wav` and run `$PY tools/make.py time my-paper`. It listens to the
   recording and gives every caption its times. If the word counts differ, it prints what it heard with the times: fix
   the captions, or type the numbers into `times` in `film.json` yourself (seconds: lead, big, tail) and run `make.py build`.
4. **Swap the cutouts** that do not fit your story (see below).
5. **Look at the stills, then render** from this skill's folder:

```
tools/render.sh my-paper --fast     # 29.97 fps, no motion blur -> renders/fast.mp4
tools/render.sh my-paper            # 239.76 fps master blended down, -14 LUFS -> final/final.mp4
```

The full render has 8 times the frames, so it takes a while: approve the fast one first.
Run `$PY tools/make.py build my-paper` after any change to `film.json`, `film.css`, `film.js` or a picture. Never edit `index.html`:
it is written by `make.py`. Music: `--music warm-pulse|calm|steady|upbeat`, a file of your own, or `none`. The bed is looped to length and
ducks under the voice.

## The scenes

| scene | captions | what happens |
|---|---|---|
| 1 | `k1` `k2` | a dark sheet is already tearing open on frame one, blue sky behind it, a building rises between the two title words, trees land, a question types itself |
| 2 | `ka` `kb` `k3` | a cream sheet wipes through. A photo lands whole, scissors follow its outline, the backdrop drops away and the sticker stays. Then everything moves at once, with boxes that show each piece's live numbers |
| 3 | `k4` `k4b` | a blue sheet wipes through. One camera move from the street up a tower into the clouds, a plane crosses, a yellow tag |
| 4 | `k5` + headline | a desk with a typewriter. The headline types on the voice and gets a red strike |
| 5 | `k6` | the camera slides right to a board: four notes, string, pins, a laptop that counts to 100 and gets an orange ring |
| 6 | `k7` | torn dark paper again with an old TV that plays a small film. After the last word an end card is thrown on |

Scene changes and every move inside a scene hang off the spoken words, so a new narration moves the whole film. Two places need
room: about 2 seconds between `sky.` and the headline scene, so the climb can finish, and about 1.5 seconds from `CUT OUT` to
the next line, so the backdrop can drop. Leave those pauses in the recording, or spread the times in `film.json`.

## The look

- **Hand-made motion**: pieces sway and turn on 3-frame holds. The camera is smooth on every sub-frame. Holds stay crisp and camera
  moves get true motion blur.
- **Landing**: a piece comes from below with a small turn and settles with a little overshoot (`land()` in `film.js`).
- **Cutouts**: a cream border (`#f1ece2`) with a slight scissor wobble and a soft contact shadow baked in.
- **Colours**: near-black and cream paper, sky blue, mustard, one accent orange `#ff6a1f`. The accent is in `film.css`, and in `tools/make.py` for
  the star, the cut line and the search icon.
- **Type**: Kaushan Script for the lead, JetBrains Mono Bold for the big word, Inter Tight for the small line. All open fonts (`licences/`).
- Captions sit at y 1262 to 1592 on a dark foot. Words stay inside x 100 to 980.

## Your own cutouts

The pictures were made with an image generator, and the people in them are not anyone. Make your own with an image model (see "Making pictures"; no `--cutout`, because `tools/cut.py` cuts them from the flat colour), or use free stock you have
the rights to. Ask before spending the person's money. Ask for "one object, whole, photographed on a flat pure green
background, even light, no shadow", at 1500 px or more (magenta for plants, black for clouds).

1. Save it in `~/reels/my-paper/src/` under the file name from `JOBS` in `tools/cut.py` (`hall.png`, `editor.png`, `tower.png`, `props.png` and so on). The
   name is the slot in the film, whatever is on the picture. A sheet (`trees`, `props`, `birds`, `clouds`, `typewriter_laptop`) needs its
   objects in the same order, with clear space between them.
2. `$PY tools/cut.py ~/reels/my-paper editor hall` keys, trims, sizes, adds the border and shadow and updates `manifest.json`. For
   `editor` it also makes the uncut picture, the hole and the line the scissors follow.
3. `$PY tools/make.py build my-paper` and look at the stills.

The TV, laptop and newspaper have things placed on them by measured corners. If you swap those, also set the screen box
(`.scr` in `film.css`), the laptop corners (`H4` in `film.js`) and the headline position (`.hl`). `$PY tools/torn.py ~/reels/my-paper [seed]`
makes new torn sheets, and measures the TV screen's shape and box.

**The last TV** plays a scene built from the cutouts. To show a clip of your own, put it at `~/reels/my-paper/assets/v/tv.mp4` (at least
as long as the last scene, about 5 seconds) and build again.
**The small photo on the board** is `assets/img/still1.jpg`: use a frame of your own scene 1 (540x960).

## Before you deliver

- Every word is spoken, spelled as said, and lands on its frame.
- Look at the frames around each wipe: the sheet covers the whole frame when the scene changes under it.
- The cut line follows the figure, and the scissors stay on it.
- `hyperframes check` passes with 0 errors. Its layout warnings here are pieces that hang over the frame edge or overlap on purpose.
- Check the phone view: `$PY ~/.claude/skills/reels-shared/tools/phoneview.py ~/reels/my-paper/final/final.mp4 -o ~/reels/my-paper/qa/phone.jpg`
- The sound is measured, not heard. Say so, and ask the person to listen once.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** the cutouts on the paper.
- **Look:** "vintage magazine photograph, even light, slightly faded print colours".
- **Options:** see "Your own cutouts".

## Files

```
template/film.json     the words and their times          tools/make.py      start, time, build
template/film.js       the motion, one function per scene  tools/cut.py       pictures into cutouts
template/film.css      the look                            tools/torn.py      torn sheets, sky paper, sun, TV mask
template/assets/       cutouts, papers, fonts              tools/render.sh    fast and final render
licences/              the fonts' licences
```

The sounds and music beds in `reels-shared` were made in code and are free to use. Swap in your own licensed files if you like.
