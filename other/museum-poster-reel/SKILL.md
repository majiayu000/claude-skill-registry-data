---
name: museum-poster-reel
description: Make a faceless 9:16 reel of about 15 seconds that looks like a set of museum posters coming to life. Gold objects (a magnet, a telephone, an hourglass, a framed bust), a waving dollar bill, near-black and cream paper grounds, big poster type, and a camera that moves from one poster to the next with no cuts. You bring a short narration of about 44 words in six lines, or start silent and add it later. Use for "luxury poster style reel", "gold objects on black", "vintage museum look", "faceless quote reel" or "turn this short script into a cinematic poster video". Not for how-to or list videos (dreamy-landscape-explainer, clean-grey-explainer), paper cut-out collage (paper-cutout-explainer) or a video of someone talking (podcast-clip-styles).
---

# Museum poster reel

A 14.8 second narrated reel, 1080x1920, 30 fps, no speaker on screen. It is one finished film you copy and make your
own: six lines, six posters, five changes, every word on the frame it is spoken. The script inside is an invented
example about returning phone calls.

## Needs

- macOS or Linux, `ffmpeg`, Node (for `npx`), and the Python environment from this repo's `install.sh`:
  `PY=~/.cache/reels-edit/venv/bin/python`
- The `reels-shared` skill next to this one (sounds, music beds, speech to text). `install.sh` installs it.
- A narration: a file you recorded, or any text-to-speech you have the rights to use. Optional for a first look.

## Steps

Run from this skill's folder. Projects go to `$REELS_HOME/<name>` (default `~/reels/<name>`).

```
PY=~/.cache/reels-edit/venv/bin/python
$PY tools/make.py new my-poster                              # silent, with the example's own times
$PY tools/make.py new my-poster --narration voice.wav        # or timed to your narration
cd ~/reels/my-poster
npx --yes hyperframes@0.10.41 snapshot . --at 1.7,4.1,5.8,7.1,8.9,10.1,10.8,14.0 --no-end -o qa/stills
npx --yes hyperframes@0.10.41 check
```

1. **Write the script.** Six short lines that make one thought. It fits best at 44 words, split like the table below, because
   then the timing sets itself. Every line needs one object that pictures it.
2. **Record it** (12 to 17 seconds) and run `new` with `--narration`. The word times are found and written to `times.json`.
   With a different number of words, the command prints your words with their times: type each start into `times.json`
   (one row per word on screen, `key` is the name the page uses), then `make.py build my-poster`.
3. **Change the words in `index.html`**, scene by scene. The markup is commented with the line each scene carries. The big word
   of scene 2 is in the script, in the line that builds `SL`. Only put words on screen that are spoken.
4. **Change the objects** if the example's do not fit (see below).
5. **Look at the stills.** Then render from this skill's folder and look at the sheets:

```
tools/render.sh my-poster          # a 120 fps master blended to 30 fps, -14 LUFS -> final/final.mp4
$PY tools/sheets.py my-poster      # qa/sheet_full.jpg, a strip over every change, full-size hold frames
```

The render takes one to several minutes. Music: `--music calm|steady|warm-pulse|upbeat`, a file of your own, or `none`, on both
`new` and `build`. The bed sits 12 LU under the voice.

## The six posters

| scene | words | example line | on screen |
|---|---|---|---|
| 1 | 5 | You don't need more orders. | black with red arcs, a turning gold magnet, blurred envelopes near the lens, a caps headline, a red bar that types its last words |
| 2 | 9 | You need to return the calls you already got. | gold telephone, three glass chips, red shards at both edges, one word in four slices that settle upright, a light line under it |
| 3 | 8 | Every day you wait, they find someone new. | two paper panels close on an hourglass; the camera slides from the left words to the right words |
| 4 | 7 | So be the one to ring back | a tilted gilt frame, lilies behind and in front, a red serif phrase typed letter by letter |
| 5 | 7 | and turn that ring into a sale, | black, a waving dollar bill, a cream line, then a big red line rising behind it as the first goes soft |
| 6 | 8 | because the first shop to answer usually wins. | cream end poster: quote marks, a black highlight bar, brush script, frame lines, a soft fade |

The changes are tied to the words, so they move with your timing (`T12` to `T56` near the top of the script in `index.html`):

1. A push through the magnet's arch into the dark. The telephone comes up small and soft, then sharp.
2. A warm bloom grows from the telephone and clears onto the paper.
3. A slide along the paper, then one slide and a 9 degree turn along the same sheet to the frame.
4. A push into the painting's crimson, which goes to black.
5. A bloom from the red words that clears onto the end poster.

## The look

- **Colours**: near-black `#0b0908`, cream `#f3e7cf`, deep red `#b3121f` (lit red `#cf1b2e` on black), shards `#e8325a`, quote marks
  `#10272e`. The main ones are variables at the top of the page.
- **Type**: League Gothic caps, Inter Tight, Tinos bold and italic, Kaushan Script for the last words. All open fonts (`licences/`).
- **One gold object per line**, centred and whole, with a slow 3D sway, a bloom and one pass of light. Nothing holds still.
- **Paper** is one seamless tile, film grain is six tiles swapped every frame. Nothing runs a live filter on a big layer except the short
  focus pulls, so it renders quickly.
- **Motion blur**: 120 fps master, three of every four frames averaged, plus a smear on the paper camera.
- Words stay inside x 100 to 980 and y 270 to 1590. The flowers and envelopes run under the phone app's buttons on purpose.

## Your own objects

The gold objects, flowers and envelopes were made with an image generator. The bust is not anyone. The dollar is a scan of a US
one-dollar note, a public-domain government work. If your country restricts pictures of banknotes, swap it.

To replace one, make it with an image model (see "Making pictures"), or free stock you have the rights to. Ask before spending the person's money. Ask for "one
ornate antique gold object, studio light, centred, whole, transparent background", at 2000 px or more. Save the PNG under the name of
the slot it fills (`magnet`, `telephone`, `hourglass`, `framed-bust`, `lilies`, `envelopes`), then:

```
$PY tools/prep_images.py <folder with your PNGs> ~/reels/my-poster/assets/img     # cleans, crops, sizes
$PY tools/bake.py ~/reels/my-poster/assets/img                                    # bloom maps and blurred copies
```

If the new object has another shape, change its `width` and `height` in the page (`#mag`, `#tel`, `#hg`, `#fb`) and the `data-w` /
`data-h` of its bloom image to the new pixel size.

## Before you deliver

- Every word is spoken, spelled as said, and lands on its frame.
- Look at every strip: no cut, no flash other than the two blooms, no half letters at the frame edge.
- Objects are whole and centred, and words are clear of them.
- `hyperframes check` passes with 0 errors. Its layout warnings here are masked words mid-reveal and small poster marks.
- Check the phone view: `$PY ~/.claude/skills/reels-shared/tools/phoneview.py ~/reels/my-poster/final/final.mp4 -o ~/reels/my-poster/qa/phone.jpg`
- The sound is measured, not heard. Say so, and ask the person to listen once.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** the gold objects, flowers and envelopes.
- **Look:** "ornate antique gold object, studio light, fine engraving".
- **Options:** `--cutout --size 4K`.

## Files

```
template/index.html      the film: markup, look and motion         tools/make.py          start a project, set the times and the sound
template/times.json      one row per spoken word                   tools/render.sh        final render
template/assets/         pictures, paper, grain, fonts             tools/sheets.py        contact sheet, strips, hold frames
licences/                the fonts' licences                       tools/prep_images.py, tools/bake.py    your own objects
```

The sounds and music beds in `reels-shared` were made in code and are free to use. Swap in your own licensed files if you like.
