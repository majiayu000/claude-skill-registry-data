---
name: feature-news-reel
description: Make a 45 to 60 second vertical (9:16) explainer reel about a new tech feature, update or product launch. It researches the launch with sources, writes the script, then rebuilds the product's own screens in code on one big white canvas. A camera flies between areas, a cursor clicks through the real setup, fields type and fill in, and step rails, diagrams, counters and charts explain the rest, with real headlines as proof. No footage of a person is needed, only a narration. Use for "make a reel about this new feature", "explain this launch", "break the news about", or a how-it-works short for a software update. Not for a product you are selling (product-launch-promo, saas-product-demo), a general grey-card explainer (clean-grey-explainer) or talking-head footage.
---

# Feature news reel

You start from a launch and end with a 45 to 60 s vertical explainer. It breaks the news, shows how the feature works by
recreating and animating the product itself, and tells the viewer how to get value from it.

**The look**
- **Ground and UI:** white, with the product's own UI rebuilt in code (window, sidebar, the new feature's screens).
- **Camera:** glides inside an area and flies between areas of one 6000 × 6000 canvas.
- **Explaining:** a cursor does the setup step by step. Diagrams, counters and charts explain the rest.
- **Narration:** black type at the top, each word darkening as it is said.
- **Real material:** headline cards and help-center quotes sit on the canvas as receipts.
- **Sound:** the voice, quiet whooshes on camera moves, clicks and typing ticks. No music by default.

Read `references/lessons.md` and `references/motion.md` once before starting, and `references/engine.md` when you write scenes.

## Needs

- macOS, `ffmpeg`, Node 22 or newer and Google Chrome (set `CHROME` to its path if it lives somewhere unusual).
- The `motion-toolkit` and `reels-shared` skills next to this one in `~/.claude/skills/`. `build.py` copies
  `motion-toolkit/ae-motion.js` into each project, and the sound effects come from `reels-shared/kit/sfx`.
- The repo's `install.sh` run once. It sets up the Python in `~/.cache/reels-edit/venv` and speech recognition.
- An internet connection: HyperFrames runs through `npx`, and GSAP loads from a CDN.

```bash
SKILL_DIR=~/.claude/skills/feature-news-reel
PY=~/.cache/reels-edit/venv/bin/python
```

Projects go in `$REELS_HOME/<name>` (default `~/reels/<name>`), finished films in its `final/` folder.

## See it work first

```bash
$PY "$SKILL_DIR/scripts/new_reel.py" shop-pages-demo --example assistant-shop-pages
cd ~/reels/shop-pages-demo && $PY tools/snap.py look 3,12,24,33,45,54
```

That builds a whole film about an invented app, on saved word times, without a voice.

## Before starting

Ask once, and only what isn't clear: whose voice reads it (a recording, or a text-to-speech tool the user has the rights to
use), the comment keyword for the ending, and whether they can sign in to the product so you can see the real screens. Ask
before spending the user's money on anything.

## The loop

### 1. Research

Find the official name and launch date, what it does, the setup steps and fields in order (they become the cursor's path), who
can use it, what it costs and the honest limits. Use the company's announcement, product page and help article first, then press
for what the company doesn't say. Write `RESEARCH.md` in the project with each fact, whether it is company or press, and its
URL. Claim nothing in the script that isn't in that file.

### 2. Hook and script

Every sentence should be something you can *show happening*: a click, a field filling, a number running up, an arrow drawing.
Lead with what the feature does for the viewer, not with "there's a cool new tool".

- **Line 1** says the news plainly and teases the value: "Your notes app can join meetings now, and it can do the follow-ups
  while you're still on the call."
- **What it is and how it works:** two to four sentences, with the name, how you turn it on and what it does.
- **The turn:** the obvious use is fine, but here is where the value is.
- **The value play,** step by step: the setup, the exact things to say, type or click, and what each one gets done.
- **The payoff:** what you have at the end that you wouldn't have otherwise. Label any time or money figure as an example.
- **One honest limit** that matters, plus who can use it (plan, region, beta).
- **The ending:** a comment keyword or a next step.

About 140 to 165 words makes 55 s (around 3 words a second). Put one sentence or clause per line in `script.txt`. Write numbers
as words ("one point two million") and fix how they show on screen with `SHOW`.

### 3. Collect UI references and receipts

Follow `references/assets.md`. You need references to rebuild the UI from (colours, radii, spacing, type, the exact wording of
buttons and fields), and 2 or 3 receipts to show (headline crops, the help-center line that states the limit, real logos).

### 4. Scaffold and voice

```bash
$PY "$SKILL_DIR/scripts/new_reel.py" <name> --handle "@yourhandle"
cd ~/reels/<name>                                    # write script.txt, then:
$PY src/voice.py --draft && $PY src/build.py         # block the picture on estimated times
```

Read the script a little quicker than normal speech, or use any text-to-speech you have the rights to. Save the file in
`work/`, run `$PY src/voice.py <file>` and check the word counts match. A recogniser joining "one point two" into "1.2" is
harmless. For a free test voice on a Mac: `say -f script.txt -o work/test.aiff`.

Music is optional. Save a track as `work/music-edit.wav` (the free beds in `~/.claude/skills/reels-shared/kit/music/` work),
keep `music_bed` at 0.25 and run `$PY src/music.py`.

### 5. Plan the canvas

Before writing any scene, make a table with one row per sentence: the area it lives in, what animates on which words, and the
camera move that gets there (`camTo` within an area, `camFly` between areas).

- Put the product window at (0, 0) and spread the other areas over the 6000 × 6000 world.
- At scale `s` the visible world is X ± 540/s wide and Y − 500/s to Y + 820/s tall. Space areas so neighbours don't peek in.
- Come back to the window for every in-product beat, so the viewer stays oriented.

`examples/assistant-shop-pages/README.md` has a whole film's canvas map.

### 6. The product's UI kit

`src/scenes/00_ui.js` holds a neutral assistant app called "Marlo" (invented):

| Helper | What it does |
|---|---|
| `appWindow` | window, sidebar, pages, `item()` for the new feature |
| `composer` + `askFlow` | type a question, send it, show the user bubble |
| `answer` | the answer text |
| `bizCard` | a result card |

Rebuild these from the real product's references, in the same shape. Set `PRODUCT` there, set `BRAND` in `00_setup.js` to its
accent colour and put its logo in `assets/` (the mark there now is a placeholder). Build the new feature's own screens in the
scenes from `cardEl`, `fld`, `lbl`, `btn`, `tag`, `modal`, `rail` and the icons.

### 7. Build the scenes

Write one block per sentence in `src/scenes/01.js`, `02.js` and so on. Decide what each element's move *is* first (table in
`references/motion.md`). Time everything from `W[i]` / `WE[i]`, so a new take re-times the picture. Never write a GSAP preset
ease or an even `k * 0.07` stagger. Beat shapes that work:

| Beat | What animates |
|---|---|
| Hook | the app window, the camera zooming to where the new thing appears, the item arriving with a "New" tag; then a fly out to the stakes |
| Name, date, cost | logo + name lockup, a date tile, a price tile, headline cards underneath with source lines |
| Reach | a counter running up on the number, a dots grid filling; then back into the product, a question typed and answered |
| Setup steps | a step rail kept at the top; the cursor does each step on its word (sidebar item, search, claim, a modal whose options light up as each is said, fields typing, a file chip, table rows); `rail.done(k)` after each |
| Payoff | the badge or result pops on its word with a ring, the camera pushed in |
| Results | a dashboard: tiles counting, a line drawing, a donut filling, captioned as example numbers |
| How it works | a node diagram (who asks, what answers, what it reads) with arrows drawn on their words, then the chat on a phone |
| You vs them | side-by-side cards: yours complete, theirs thin, with dashed lines to scattered pages. Invented names only |
| Honest limit | a ranking where yours tries to jump and bounces back, beside the company's own help-center line |
| Ending | logo + name, a comment field typing the keyword, the handle |

Work on one scene at a time: `$PY src/build.py && $PY tools/snap.py s 12.0,13.5,14.2 3 360`, then look at the sheet.
- Landed things stay still. The handheld camera (`CAM_HANDHELD`) carries the hold.
- Most text cuts on, nothing blurs in, exits are quicker than entrances, one signature moment per film.
- Every motion lands on its word, and no neighbouring area peeks in. Hide an area that is done with `cutOff`.
- Source lines are plain sentence case ("The Daily Byte · 3 March").

### 8. Sound effects

Fill in the plan in `src/mix_sfx.py`, run it with `$PY`, and confirm it printed `wrote assets/audio/sfx.wav`. The bundled
sounds were made in code and are free to use. To use your own licensed files, point `sfx_library` in `project.json` at a folder
that uses the same names. The example's `sfx_plan.py` is a whole film's plan.

| Moment | Sound |
|---|---|
| Each `camFly` | an airy whoosh (`whoosh_soft.wav`) |
| Each `camTo` | the same, 7 dB quieter |
| Clicks, typing | ticks |
| Sends, tiles, rail steps, checklist | soft pops |
| The badge | one ding |

### 9. Check, render, check again

```bash
bash "$SKILL_DIR/scripts/check.sh"                                            # syntax, headless run, motion lint
npx --yes hyperframes@0.10.41 render -q draft -o renders/draft.mp4
$PY tools/strips.py renders/draft.mp4 m0 0 6.4 5 10 150                       # then m1 6.4 ..., look at every sheet
npx --yes hyperframes@0.10.41 render -q high -o final/<name>.mp4
bash "$SKILL_DIR/scripts/check.sh" final/<name>.mp4                           # bitrate, loudness, dead air, phase, overview
$PY ~/.claude/skills/reels-shared/tools/phoneview.py final/<name>.mp4 --n 8 -o work/phone.jpg
```

- Loudness around −14 LUFS (−16 to −13 is fine), peak at or under −1 dBFS, stereo with positive phase correlation.
- Words, numbers, cards and labels stay inside x 100 to 980, y 270 to 1590, and left of x 890 below y 1150. Backgrounds and a
  window running off the edge may pass outside. See `~/.claude/skills/reels-shared/docs/safe-area.md`.
- Two camera moves that overlap stop the build with "camera moves overlap at …". Shorten or move one of them.
- All-black frames with a passing syntax check mean a runtime error. See `references/lessons.md`.

### 10. Report

Give the path in `final/`, what you measured, which facts rest on press rather than the company, and which names and numbers
are examples. Fill in `LICENSES.txt` (every URL and capture date, the voice, any music). Say that a person should still watch
and listen for pacing.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** a photo inside a rebuilt screen (an avatar, a product, a room).
- **Look:** "natural photo, soft daylight".
- **Options:** `--shape 1:1`.

## Files

- `scripts/new_reel.py` scaffold, `scripts/check.sh` checks before and after a render, `scripts/shoot.sh` page screenshots,
  `scripts/find_media.js` lists a page's videos, images and headings.
- `template/`: the project the scaffold copies. The explainer kit is `src/scenes/00_setup.js`, the product UI `00_ui.js`, a short
  demo `01.js`, and `99_end.js` builds the camera after every scene.
- `references/engine.md` every helper, `references/motion.md` the motion rules, `references/assets.md` getting real material,
  `references/lessons.md` the traps, `references/motion-kit/` curve library and rules (MIT, Hugh Phan).
- `examples/assistant-shop-pages/`: a whole film, with its canvas map and sound plan.
