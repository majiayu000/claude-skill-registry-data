---
name: giant-text-behind-head
description: Turn a 12 to 30 second talking clip into a fast 9:16 reel with one huge, tall white headline stacked twice behind the speaker's head, edge to edge, and a small line above it whose words drop in as they are said. Every headline arrives a different way (sliding from both sides, a cyan glow, a red wipe, square blocks, liquid blobs). Every 2 to 3 seconds the scene swaps with a full-screen graphic (an orbit page, a phone, three cards, a video call), with a sound on each change. Use for "giant words behind my head", "big text behind me" or a hard-hitting short reel. Not for one uncut shot (glowing-keywords), a calm look (dark-spotlight-text), graphics above the speaker (split-screen-whiteboard), glass graphics (glass-ui-graphics) or 16:9.
---

# Giant text behind the head

Worked example: `examples/cold-oven/` (18.8 s, nine scenes). Read `docs/style.md` before writing any scene.

## Needs

- macOS: Apple Vision makes the cutout, so Xcode's command line tools (`swiftc`) are needed, plus ffmpeg and Node 22 or newer.
- `install.sh` from this repo makes the Python environment (`~/.cache/reels-edit/venv`); `REELS_PYTHON` points the tool at another one.
- HyperFrames 0.10.41, fetched with npx on the first build, and an internet connection at build time (the animation library loads from a CDN).
- A cut or raw 16:9 clip of someone talking (4K is best, it is cropped to 9:16) with empty wall above the head. Pick 12 to 30 s that starts on a full thought and has
  4 to 6 punchy phrases of 1 to 4 words, since those become the headlines.

## What makes it this style, and what changes

Keep these or it stops being the look:
- The headline is behind the head and in front of the room, tall and tight, x 113 to 968, said twice (or as 2-3 lines). One small wide line sits above it.
- White type. Cyan only while a headline arrives, on one hook line and on labels. Red only for the line that hurts.
- A new scene every 1.4 to 3.5 s, the speaker and graphics taking turns. A different entrance for each headline. A sound on every arrival and change.
- The footage is not graded.

Change these every time: the words, the subject, the order of the scenes, what the graphics show, which entrances and stickers are used.
Do not copy the example's nine scenes in order.

`R=~/.claude/skills/giant-text-behind-head/tools/reel`. A bare project name goes in `~/reels/<name>` (`REELS_HOME` changes the folder). The clip is only read. Heavy steps take turns, so two never run at once.

## Steps

1. **Start.** `$R new my-reel CLIP`, then `$R listen my-reel` for every word with its time.
2. **Takes** in `reel.json`: `[name, first second, last second]`, one per sentence, cut in real pauses. Each take gets its own crop on the face, so split a long take where the speaker leans.
3. **Cut.** `$R cut my-reel`. Crop, voice, word times, the cutout. It prints where the picture jumps inside a take (a cut already in the clip): split the take there.
   Look at `qa/cutsheet.jpg` for holes in the cutout. A tripod shot gives the cleanest one: the tool learns the empty room from your takes and drops the mic.
4. **Plan.** One line per scene: what is said, speaker or graphic, which entrance, which change into it. A graphic pictures what is being said; it never repeats the headline.
5. **Scenes.** Write `scenes.py`. `f.at("word", n)` is when a word is said the n-th time: contractions are their own word, punctuation is ignored, so check `n` against the printed list.
6. **Look.** `$R build my-reel`, `$R check my-reel`, `$R sheet my-reel`, then `$R snap my-reel 1.3,4.6` for full stills and `$R strip my-reel 4.0` for every frame round a change. Look at each one.
7. **Render and prove it.** `$R render my-reel` in the background (several minutes for 19 s), then `$R verify my-reel`: every word heard, -14 LUFS, peak under -1 dBFS, no black frames.
   A 19 s render can leave about 9.5 GB in `$TMPDIR/hyperframes-extract-cache-*`. Look at a frame inside to be sure it is from this render, then clear it.
8. **Deliver.** `$R deliver my-reel [folder]` copies the final and a small preview to the folder (default `final/` in the project). It never replaces a file.

## What to look for

- Can you read each headline? The head hides the middle of the lower rows, so the top row has to be readable above the hair. If it is not, use a lower zoom, start higher, or fewer words.
  Two different lines behind the head only work when the second survives losing its middle. Saying the same words twice is the safe choice.
- No type on the face or chest. Chips and stickers sit beside the head. `check` measures it against the cutout.
- Stickers do not cover a letter that is needed to read the word. One sticker per scene.
- Inside x 100-980 and y 270-1590.
- Only words, numbers and claims from the clip. Names on cards and phones are made up. Official logos for named tools (from the company's press page).
- Nothing private on screen, no AI version of the face, and no call to action that was not said.
- One negative flash per reel at most. It is three hard frames.

Say plainly what you did not check. The sound is measured, not listened to, so say so.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** a full-screen picture for a cutaway.
- **Look:** "high-contrast editorial photo, hard light, deep blacks, one subject".
- **Options:** `--shape 9:16`.

## Files

```
tools/reel       every step (`reel` alone prints help); tools/reel.py is the code, pmatte.swift the fallback cutout (the usual one is cleanmatte.py in reels-shared), make_assets.py the headline fonts and four extra sounds
engine/          kit.css, kit.js (motion), parts.py (scene parts), tall.py (the tall letters)
starter/         the plain scene a new project begins with; it only proves the pipeline runs
docs/style.md    the look in numbers, every part, the sound plan, what breaks
assets/          fonts (open licence), sounds, the music bed
examples/        cold-oven: a made-up reel with reel.json, scenes.py, word times, notes
```

The sounds and the music were made in code for this repo and are free to use. To use your own licensed files, keep the same names, or point `music.file` in `reel.json` at your track.
The type is part of the look: do not swap the drawn tall letters for Anton or another stock font.
