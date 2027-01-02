---
name: faceless-broll-reel
description: Make a short faceless 9:16 reel over quiet b-roll, in one of two layouts. "Listicle" is a hook, then numbered items on a steady beat, each with a title, one plain line and a card that scrolls a real web page and pushes sideways into the next, ending on a glass panel. "Desk" is a monitor and a laptop drawn in code over blurred footage, with three vertical clips playing on the monitor while a terminal types. You bring one b-roll clip and the words; narration is optional. Use for "5 free tools reel", "listicle over b-roll", "GitHub repos reel", "screens on a desk reel" or "show my clips on a monitor". Not for a person talking to camera (numbered-list-overlay), narrated explainers (clean-grey-explainer) or product launches (product-launch-promo).
---

# Faceless b-roll reel

Two starting points, 1080x1920, 30 fps. Both run as they are, with made-up content and a drawn stand-in for the footage, so
you can see the result before you change anything.

| | Listicle | Desk |
|---|---|---|
| Length | 13 s with three items | 14 s |
| You edit | `spec.json` | `index.html`, `loops/` |
| Moves | hook, page card rises, sideways pushes with motion blur, glass panel | one slow settle; the clips and the terminal do the rest |
| Good for | tools, sites, repos, books, recipes | showing three pieces of work at once |

## Needs

- macOS or Linux, `ffmpeg`, Node (for `npx`), and the Python environment from this repo's `install.sh`:
  `PY=~/.cache/reels-edit/venv/bin/python`
- The `reels-shared` skill next to this one (music, speech to text). `install.sh` installs it.
- One b-roll clip you filmed or have the rights to use. Locked off and calm works best: a desk, a window, hands at work.
- Optional: a narration you recorded, or any text-to-speech you have the rights to use.

## Steps: listicle

Run from this skill's folder. Projects go to `$REELS_HOME/<name>` (default `~/reels/<name>`).

```
PY=~/.cache/reels-edit/venv/bin/python
$PY tools/make.py new my-list --broll desk.mp4
$PY tools/make.py build my-list          # about half a minute -> final/final.mp4
$PY tools/make.py sheet my-list          # qa/sheet.jpg and qa/cuts.jpg: look at both
```

1. **Write `spec.json`.** Every key is explained at the top of `tools/listicle.py`. Three to five items. Titles of two or three
   words, one plain line under each. In the hook, put one word in `<span class=bar>`.
2. **Give each item a page.** Replace `"page"` with `"url": "https://..."` and the site's phone layout is captured in dark mode
   (`"scheme": "light"` for the light one). Or put your own picture, taken at phone width, where `"shot"` points. The phone
   layout matters: a desktop page is unreadable in the card. After changing a page run `make.py shots my-list --again`.
3. **Set the view.** `from` and `to` are `[x, y, width]` in page pixels at the start and end of the item. Start on the page's
   name, end on the part that proves the line under the title.
4. **Set the times.** `cuts` holds the end of the hook, the start of every next item and the start of the closing line. The
   starter's 2.5 s steps are four beats of the `upbeat` bed (96 bpm). With other music use its own beat.
5. **Narration (optional).** Write what you say first for each part in `say` and `cta_say`, then
   `$PY tools/make.py narration my-list voice.wav`. It finds those words, moves the cuts there and sets the length. If a line is
   not heard word for word it prints every word with its time and leaves the cuts alone, so you can set them by hand.

**Sound**: `music` is `upbeat`, `calm`, `steady`, `warm-pulse`, a file of your own, or `""` for none. It plays 12 dB under a voice.
With no music and no voice the file has a silent track, ready for a sound added in the app you post from. The bundled beds were
made in code and are free to use.

**Something in front of the card** (macOS): add `cutout` to lift an object or person out of the b-roll and lay it over the card.
It hides what is behind it, so move the card and the words clear of it.

## Steps: desk

```
$PY tools/make.py new my-desk --kind desk --broll desk.mp4
$PY tools/make.py build my-desk          # renders the three clips, then the scene: half a minute to a few minutes
$PY tools/make.py sheet my-desk
```

1. **The three clips.** Put your own 9:16 clips at `assets/media/panel_kinetic.mp4`, `panel_app.mp4` and `panel_tiles.mp4`, or
   edit the three scenes in `loops/`. A clip that is already there is used as it is. Short ones loop. After editing a loop run
   `make.py loops my-desk --again`. To rename a panel, change its file name and label in `index.html`.
2. **The words** are in `index.html`: the headline, the small line under it, the labels, and the terminal lines (`t1` to `t14`,
   with their times in `const at`). Only show commands and results that are true for what you made.
3. **Check before the render**, inside the project, after a first `build`:
   `npx --yes hyperframes@0.10.41 check` and `npx --yes hyperframes@0.10.41 snapshot . --at 0.5,6,12 --no-end -o qa/stills`
4. **Sound**: `make.py narration my-desk voice.wav` lays a voice under it and makes the scene as long as the voice. For music add
   a `sound.json` in the project: `{"music": "steady"}`.

The three loops also work alone. Each is an 8 second 720x1280 scene that loops: `kinetic` (big type, a bouncing ball, a counter,
a 3D flip), `app` (a phone in 3D whose calendar fills), `tiles` (glass tiles with logos, joined by wires). For a full-size file,
run `npx --yes hyperframes@0.10.41 render . --resolution portrait` inside the loop's folder.

## The look

- Inter Tight for headlines: a light line (500) against a heavy one (800), tracking -0.045em, one word in a white bar tilted
  2 degrees. Inter for small text, DM Mono in the terminal.
- One accent colour, orange `#ff6a1f`: `accent` in `spec.json`, or search for it in the HTML files.
- White text on footage has a soft dark shadow. The closing line sits on blurred dark glass, never straight on a busy picture.
- Nothing cuts hard. Words leave just before each change and the next ones arrive just after it. Pushes take 0.36 s.
- Keep words inside x 100 to 980, y 270 to 1590, where phone apps do not cover them (`reels-shared/docs/safe-area.md`).

## Check

- `qa/sheet.jpg`: every title fits on one line, the page text can be read, nothing important sits behind an object.
- `qa/cuts.jpg`: in each row the old page leaves as the new one arrives, with no empty frame.
- The first frame already says what the reel is about. It is what people see in the feed.
- The `app` loop reports three `content_overlap` errors in `hyperframes check`: two chips float over the phone's list on purpose.
- Pages you capture belong to someone else. Show them to talk about them, and keep private addresses, keys and customer names
  out of the picture.
- Logos in `assets/logos` are product marks of their owners, for naming the tools you really use. Swap the list in
  `loops/tiles/index.html` (`RING`) for yours. `app.svg` in the middle is a drawn placeholder.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** a b-roll still, when there is no footage.
- **Look:** "moody natural photo, low light, shallow depth of field".
- **Options:** `--shape 9:16`.

## Files

`tools/make.py` every command. `tools/listicle.py` draws the listicle. `tools/capture.mjs`, `shots.mjs`, `chrome.mjs` take page
pictures with the Chrome that HyperFrames installs (or set `CHROME`). `starters/` the two starters and the three loops. `assets/`
fonts, logos, the glass tile and `ae-motion.js` (the motion helper, also in the `motion-toolkit` skill with its docs).
`licences/` for the fonts and the motion helper.
