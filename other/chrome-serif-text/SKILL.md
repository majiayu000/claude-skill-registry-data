---
name: chrome-serif-text
description: Turn a short talking clip (10 to 30 seconds, already cut, 16:9) into a 9:16 reel with huge chrome italic serif words on the wall behind the speaker's head. A real cutout puts the head in front of the words. Picture cards, frosted bars and a glowing line graph rise behind the speaker, dark glass chips sit in front, and one full-screen picture card carries the key phrase. Use when someone asks for chrome text, metallic serif words, big italic words behind my head, or a warm, elegant hook reel. Not for bold sans words in a dark room (dark-spotlight-text), one giant headline doubled behind the head (giant-text-behind-head), glass scenes (glass-ui-graphics) or faceless videos.
---

# Chrome serif text

A 9:16 edit of a short talking clip, in code (HyperFrames: one HTML page whose every frame is a function of time). You edit one
file, `plan.json`; the tools build the page, the cutout and the sound. The look and every field of the plan are in
`docs/style.md`: read it before planning. Load the `hyperframes` skill for the render contract.

## Needs

- macOS with Xcode's command line tools (`swiftc`, for the Apple Vision mattes), `ffmpeg`, Node (`npx hyperframes`, 0.10.41
  was used) and the Python made by this repo's `install.sh`.
- **A 16:9 clip that is already cut**, 10 to 30 s, no word clipped. Raw footage: cut it first with `long-video-to-reels`.
- **Wall above the head.** The words live there. A plain or dark wall with some light on it is best.
- Three or four pictures of what is being said (made with an image model, see "Making pictures", or free stock you have the rights to). Stand-ins are bundled.

## Rules that shape it

- Real footage and a real cutout only, never an AI version of the face.
- Only words that are said go on screen. No invented numbers or claims on chips, bars or the graph.
- No bare jump cuts: a burn or the full-screen card covers each one.
- Phone safe area: x 100 to 980, y 270 to 1590, and under x 890 below y 1150.

## Steps

```bash
PY=~/.cache/reels-edit/venv/bin/python
S=~/.claude/skills/chrome-serif-text
```

Projects go in `$REELS_HOME` (default `~/reels`).

1. **Word timings.** `$PY ~/.claude/skills/reels-shared/tools/transcribe.py cut.mp4 -o words.json`. Check the spelling.
2. **Scaffold.** `$PY $S/tools/new_chrome.py ~/reels/<project> --clip cut.mp4 --words words.json`
   (`--voice voice.wav` for a cleaned voice, `--from`/`--dur` to take a piece, `--no-music` or `--music track.wav`). You get
   `words.txt`, `jumps.txt` (the clip's own jump cuts), `bake.json` and a `plan.json` that is the example stretched to
   your clip, still with the example's words.
3. **Mattes and face.** `$PY $S/tools/prep.py ~/reels/<project>` (about 10 s plus 7 s per second of 4K clip).
   The person matte comes from `cleanmatte.py` in reels-shared; look at `qa/matte.jpg`. `"mode": "person"` in `bake.json` is the cleanest
   cutout: no mic, no chair, no rim of the wall. The default `"subject"` keeps the mic and what the speaker holds.
4. **Framing check, then bake.** `$PY $S/tools/bake.py ~/reels/<project> --at 1`, look at `qa/bake/sheet_1.00.jpg` (the plate,
   and the cutout on magenta: a clean hair edge matters most). Try a second time with the head turned. Framing, grade and
   cutout settings are in `bake.json`. Then `$PY $S/tools/bake.py ~/reels/<project>`.
5. **Write the plan** in `plan.json` from `words.txt`: the big word of each phrase and its lead-in, the side words, which object
   pictures which line, the key phrase for the card. Put a burn on the clip's jump cut, or let the card cover it. Put your pictures in
   `assets/img`.
6. **Build.** `$PY $S/tools/build.py ~/reels/<project>`, then `$PY $S/tools/mix.py ~/reels/<project>`, then build.py once more (it
   adds the sound). After a change to the plan run all three again.
7. **Check.** In the project: `npx --yes hyperframes@0.10.41 check --json` (zero errors), then
   `$S/tools/snap.sh ~/reels/<project> a t1,t2,...` and look at `qa/snap/a.jpg`: every big word once it has landed, every object, and
   three frames across each burn.
8. **Finish.** `$S/tools/finish.sh ~/reels/<project> [gain_dB]`: lint, 240 fps render, blend to 29.97 with real motion blur, then frame
   count, loudness and `qa/final/sheet.jpg`. The render is slow: expect many times the length of the film.
9. **Phone view.** `$PY ~/.claude/skills/reels-shared/tools/phoneview.py renders/final.mp4 --n 8 -o qa/phone.jpg`. Then copy
   `renders/final.mp4` to `~/reels/<project>/final/` and delete `renders/master_240.mp4`.

## What to look for

- Each big word reads although the head covers part of it, and lands on the frame it is spoken.
- The hair edge is clean against the chrome; no bit of wall comes along with the cutout.
- Two lockups never overlap, and nothing from the example's words is left.
- Loudness about -14 LUFS, peak under -1 dBFS. The tools measure the mix; listen to it before posting.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** the three or four tall pictures of what is said.
- **Look:** "dark, warm cinematic photo, one clear object, film grain".
- **Options:** `--shape 9:16`.

## Files

```
engine/page.html       the page: styles and render(t); build.py fills it from the plan
tools/new_chrome.py    scaffold                    tools/prep.py    mattes + face (Apple Vision, builds Swift helpers once)
tools/bake.py          the plate and the cutout    tools/jumps.py   the clip's own jump cuts
tools/build.py         index.html from plan.json   tools/burn.py    where a burn starts so its peak sits on the cut
tools/mix.py           voice, music, effects       tools/snap.sh    sheet of stills
tools/finish.sh        lint, render, blend, report tools/strips.sh, blend.sh   frame strips, the motion-blur blend
assets/fonts           Playfair Display italic, Inter Tight (open licences)
assets/sfx, burns      made in code, free to use; swap in your own licensed files
assets/img             four stand-in pictures
docs/style.md          the look and every field of plan.json
examples/bake-bread/   the 18 s example plan
```

Music defaults to `reels-shared/kit/music/bed-warm-pulse.wav`, also made in code.
