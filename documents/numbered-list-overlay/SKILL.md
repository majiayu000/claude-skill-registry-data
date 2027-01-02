---
name: numbered-list-overlay
description: Turn talking footage into a 9:16 numbered list reel of 15 to 45 seconds. One locked shot. A title and a numbered list sit above the speaker's head from the first frame, with every number showing and the names missing. As each item is named, its name lights up amber and one wide example card (big words, a logo or a number) rises over the chest and holds until the next. No captions, transitions or sound effects, only a soft pulse under the voice. Use for a "5 tools", "7 ways" or "top 10" listicle, or "a numbered list above my head". The speaker must say each item on camera. Not for step-by-step explainers with a white board (split-screen-whiteboard), floating keyword cards (glowing-keywords), lists with no speaker (faceless-broll-reel) or 16:9.
---

# Numbered list overlay reel

Worked example: `examples/five-coffee-fixes/` (five items, five different cards). Read `docs/style.md` before making cards. This is a calm style: the variety is in the cards, and everything else stays put.

## Needs

- macOS with ffmpeg and Google Chrome (`CHROME` points to another Chrome). `install.sh` from this repo makes the Python environment (`~/.cache/reels-edit/venv`); `REELS_PYTHON` points the tool at another one.
- HyperFrames is not used. With one move in the whole film, stills plus a small compositor are exact and render in seconds.
- Vertical footage where the speaker says each item out loud, one clean sentence or phrase per item, with wall above their head. It can come from several clips if the camera, room and clothes did not
  change. Best with 5 to 10 items. Only list things that are said, and only use numbers and claims you can point to.
- Optional: DeepFilterNet at `~/.cache/deepfilternet-venv/bin/deepFilter` to remove room noise. Without it that step is skipped.

`L=~/.claude/skills/numbered-list-overlay/tools/list`. A bare project name goes in `~/reels/<name>` (`REELS_HOME` changes the folder). The clips are only read.

## Steps

1. **Start.** `$L new my-list CLIP [CLIP ...]`, then `$L listen my-list`. It cleans the voice, transcribes with word times and writes `transcript.txt`.
2. **Pick.** In `reel.json` write the `title` (up to about 38 characters, starts with the number) and `items`: a `label` of two to four words and a `take` [clip, first second, last second].
   One take per item, the last good try of each. Give each take a little room at both ends: `cut` finds the first and last sound itself. The label is the speaker's wording, shortened.
3. **Cut.** `$L cut my-list`. It finds the first and last sound in each take, puts the swap .12 s before the word, and frames the whole reel once. Then it reads the cut back: every sentence it prints must be whole.
   Fix every note. A pause inside a take cannot be cut out in this look: pick another take.
4. **Cards.** Write `cards.py`, one card per item, from the layouts in `engine/parts.py`. Plan first: what is one real example of this item, and which two to four words go on it? Use official logos
   (from the company's press page), real screens and real outputs. `$L cards my-list` shows them large and says if any words run over.
5. **Look.** `$L look my-list`: `qa/look.jpg` is every item, `qa/swaps.jpg` every swap frame by frame. Fix before rendering.
6. **Render and prove it.** `$L render my-list` (well under a minute), then `$L verify my-list`. It must say PASS. A word "heard differently" is either a spelling the transcriber does not know (add it to
   `names_said`) or a clipped take: transcribe that second alone to find out.
7. **Deliver.** `$L deliver my-list [folder]` copies the film and a phone preview to the folder (default `final/` in the project). It never replaces a file.

## What to look for

- Frame one: the title, every number, the first name in amber and the first card on its way in.
- Cover the cards with your hand: the list alone tells you what the reel is. Cover the list: each card alone tells you what the item is.
- No two neighbouring cards share a layout or a ground colour.
- The card sits over the lower chest. Nothing goes on the face, and nothing else goes on the chest.
- The list sits clear of the head in every take, and the card never covers the chin.
- Nothing private on a card: no client names, private links, keys or inboxes. Look inside screenshots too.
- Add no call to action that was not said.

Say plainly what you did not check. The sound is measured, not listened to, so say so.

## reel.json settings
`title` · `name` (file name) · `items` · `speed` 1.08 · `accent` #eea963 · `grade` "" · `frame` {zoom, up, x} · `card_y` · `list` {size, step, title, gap, x, col, indent} · `music` {file, from, lufs -28} or false · `names_said`

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** the example on a card when there is no real screenshot of it.
- **Look:** "bright, simple product photo, soft daylight, plain light background".
- **Options:** `--shape 4:3`.

## Files

```
tools/list            every step (list help); tools/running_list.py is the code
engine/               kit.css (list and card styles), parts.py (the card layouts)
starter/cards.py      what a new project begins with
docs/style.md         the look in numbers, what must stay, what should change, what breaks
assets/               Inter, Inter Tight, Poppins and Fraunces (all open licence), logos, the music
examples/five-coffee-fixes/   a made-up reel: reel.json, cards and drawn pictures
```

The music was made in code for this repo and is free to use. To use your own licensed track, point `music.file` at it. Logos belong to their owners; use them only to name the product.
