---
name: demo-board-shorts
description: Edit scripted to-camera takes into a 9:16 short where every "how to" line becomes a demo. Recreated app windows with a clicking cursor, phones, text threads and websites sit on one white board above the speaker, and a camera flies along lines from scene to scene. The speaker's head can break out over the board. A second look, floating mode, drops the board and floats cards on the wall above the head with film burns on the turns. Jump cuts hide inside camera moves. Use for "demo short", "show the app while I talk", "board above my head", "floating cards", "tutorial reel from my takes", or a clip that explains a tool or system. For moments from a long video use long-video-to-reels. With no speaker on camera use saas-product-demo.
---

# Demo board shorts

Scripted takes, cut tight and built as one continuous piece of motion. What the speaker explains is shown as a working demo, on the word they say it.

It runs on two other skills, so read them for the parts this one doesn't change:
- **long-video-to-reels** (`SKILL.md`, `reference/pipeline.md`): ingest, `reel_cut.py`, `render_reel`, `qa.py`, `finish.sh`, `capture.mjs`, `fetch_logo.py`.
- **paper-pop-out** (`SKILL.md`): `PaperReel`, the paper, the fonts, the caption looks and the head cut-out.

## Needs

- **macOS** (the cut-out uses Apple Vision), Node 22+, ffmpeg, and the Xcode command line tools.
- From this repo: `long-video-to-reels` (run its `scripts/setup.sh` once), `paper-pop-out`, `motion-toolkit` and `reels-shared`.
- The repo's Python: `PY=~/.cache/reels-edit/venv/bin/python` (made by `install.sh`).
- HyperFrames (`npx --yes hyperframes@0.10.41`) and its own skills.
- Footage: the speaker to camera, 16:9, retakes are fine. Leave some plain wall above the head for floating mode.

## The look

1. **One board, three states.** Scenes live on a big board (`uikit.Flow`) that sits under the speaker's camera:
   - **full**: the full shot covers the board. For claims, emotional lines, the payoff and the call to action.
   - **split**: the board above, the speaker in the band below, black grotesk captions between them.
   - **canvas**: the band slides down out of frame and the board fills it, serif caps under it. Keep it short, for tall demos like phones.
2. **Or floating mode.** No board, band or paper. The full shot runs the whole reel, and each scene is a few separate pieces (a chat bubble, a result card, a dialog, a logo tile) floating on the wall above the head, each with its own shadow. They are up about 70% of the time and gone on the claims. `scripts/floatkit.py`.
3. **Every jump cut hides inside a move.** Plan the states from the cut list first. `fl.cut(c, state)` centres a 0.5 s move on the cut. `build()` prints `board: every jump cut is inside a move`; anything else is a visible jump cut.
4. **The camera flies, nothing slides in.** `Board` places each scene beside the last, draws a line between them and flies there. `Board.zoom()` pushes in on the part being named. `Board.stack()` rides the next card up over the last one. `Board.deck()` stands cards in depth and flies a 3D camera through them. A card can sit on a moving plasma ground (`bg="plasma"`).
5. **A thread that comes back.** Give the reel one element the camera returns to with more filled in, such as a checklist or an order list, so it reads as one system.
6. **Show the real thing.** Rebuild the product's screen in code: windows, menus, a cursor that clicks on the word, typing, counters, phones, threads, sites. Use the named product's own logo, not its parent company's. For a study or news claim, show a capture of the public page.
7. **Head breakout.** The band's top edge sits at eye level and the head, cut out frame by frame, rises over it onto the board. Best with a clean head shape and even light.
8. **Film burns, sparingly.** Three to five a reel, on the turns in the story, with the white peak on the cut. Other cuts hide in a state change or an 8% motion punch.
9. **Words.** One set on screen at a time, each on its onset, never on the head.
10. **Sound.** Quiet ticks on clicks, pops when things land, a ding when a number lands. No music unless asked.

The reasons and numbers behind these are in `reference/style.md`.

## Steps

Commands and gotchas for each step are in `reference/pipeline.md`.

1. **Ingest** each clip and read the whole transcript. Keep the last clean take of each line.
2. **Cut** into `keep.json` with the fast pace. Aim for 35-60 s: one line per idea. Run `reel_cut.py`, `segcheck.py`, and `slice.py` on every flagged cut.
3. **Base and voice:** `render_reel`, then check the audio with `qa.py` on a black video and `joincheck.py`. Fix every CLIPPED or LEAK before designing.
4. **Design:** start `reel.py` from the closest example in `examples/`, or from `scripts/template.py`. States from the cuts first, then scenes in spoken order (`reference/uikit.md`).
5. **Check:** HyperFrames check, snapshots, one transition frame by frame, and the phone view.
6. **Render** with `-w 3`, `finish.sh`, then `jumpscan.py` on the final. If it shows real screens, run `leakscan.py` too.

```bash
PY=~/.cache/reels-edit/venv/bin/python; F=~/.claude/skills/demo-board-shorts/scripts
WORK=~/reels/my-video; RD=$WORK/reels/01-slug; P=$RD/video
cp ~/.claude/skills/demo-board-shorts/examples/board_order_page.py $RD/reel.py     # then rewrite every scene
PAPER_NOPOP=1 $PY $RD/reel.py $RD $P      # quick build, no cut-out: read the "board:" lines
$PY $RD/reel.py $RD $P                    # full build
```

## Make it yours

- **Accent colour and fonts:** a brand file, see `long-video-to-reels/reference/brand.md`. In your own scene code write `__ACC__` for the accent.
- **Follow and comment cards:** set `ui.IG_PROFILE = dict(ui.IG_PROFILE, user=..., name=..., bio=..., link=..., avatar="path.jpg")`.
- **Burns and sounds:** the bundled ones were made in code and are free to use. Point `REELS_BURNS` or `SFX_LIB` at your own licensed files to swap them.
- Several reels from one recording should not all look the same. The plasma, stack and deck are tools for the right line, not a signature.

## Rules for the content

- End on something: a payoff or a call to action. If the speaker didn't record one, ask, or borrow a line from another take in the same setup.
- Numbers and claims on screen match what was said and the source. Invented demo data should look like demo data (made-up names, example.com).
- Never show a private address, key, token or customer name. Mask it with dots in recreated screens, and run `leakscan.py` on real ones.
- Ask before downloading anyone else's video or paying for anything. Never post for the user.

## Phone safe area

Everything that matters stays in **x 100-980, y 270-1590, and under x 890 below y 1150** (`reels-shared/docs/safe-area.md`). `Flow` already frames scenes into that box. Floating pieces sit between y 280 and 625.

```bash
$PY ~/.claude/skills/reels-shared/tools/phoneview.py final.mp4 --n 8 -o phone.jpg      # look at every tile
```

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** a small object on the board, when it is not a tool with a real logo or screen.
- **Look:** "clean product photo, soft light".
- **Options:** `--cutout`.

## Files

- `scripts/uikit.py`: the demo pieces, `UI`, `Flow`, `Board`. `scripts/fxkit.py`: entrances and the comment CTA. `scripts/floatkit.py`: floating mode, burns, punches.
- `scripts/template.py`: a skeleton reel. `examples/board_order_page.py`: a board reel with the head breakout. `examples/floating_cards.py`: a floating reel. Both have invented content and list the lines they were written for.
- `scripts/segcheck.py`, `slice.py`, `joincheck.py`, `beat.py`: cutting checks. `sfxmix.py`: the sound mix. `jumpscan.py`, `leakscan.py`: checks on the final.
- `reference/pipeline.md`, `reference/uikit.md`, `reference/style.md`.
