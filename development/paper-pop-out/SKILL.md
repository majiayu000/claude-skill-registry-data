---
name: paper-pop-out
description: Make a fast 9:16 reel from talking footage where the speaker sits on warm white paper in a band at the bottom and their head breaks out over its top edge. A new picture arrives every 2 seconds or so, such as a card above the head, a full-screen b-roll card for each tool named, or a number that counts up. Captions switch between black grotesk on the paper, a small serif line over a big keyword on the full shot, and italic serif caps over b-roll. Use for "paper style reel", "head pops out of the frame", "cut-out reel", "fast b-roll reel", or a talk that names many tools or products. Works on the long-video-to-reels engine. For calmer captioned reels use long-video-to-reels, and for scripted app demos use demo-board-shorts.
---

# Paper pop-out

The speaker on warm paper, head breaking out of the band, and a new picture every couple of seconds. The reel follows what the speaker says, in their order. The counter, the chapter cards and the logo grid are optional tools for lines that count or list things.

The **long-video-to-reels** engine does everything else: ingest, picking moments, cutting, the audio mix, the check and the final file. Read `~/.claude/skills/long-video-to-reels/SKILL.md` and its `reference/pipeline.md` first. This skill replaces step 5 (Design) with `scripts/paperkit.py`.

## Needs

- **macOS** (the cut-out uses Apple Vision), Node 22+, ffmpeg, and the Xcode command line tools.
- From this repo: `long-video-to-reels` (run its `scripts/setup.sh` once), `motion-toolkit` and `reels-shared`.
- The repo's Python: `PY=~/.cache/reels-edit/venv/bin/python` (made by `install.sh`).
- HyperFrames (`npx --yes hyperframes@0.10.41`) and its own skills.
- Footage with a clear head and shoulders, and some room above the head. 4K is best because the band is a close-up; 1080p works with a lower zoom.

## The style

1. **Pace.** A new picture every 1.8-2.5 s on average, never one shot past about 3.5 s. `build()` prints the pacing and flags long holds.
2. **Three looks for the words.** There is only ever one set of words on screen.
   - **Paper split:** black Inter Tight 700 at the seam (y 878), 1-2 words at a time.
   - **Full shot:** white Inter Tight on the chest. A keyword ends its line, and the one or two words before it ride above it in small DM Serif Display italic ("fresh" over **BREAD**).
   - **Over b-roll and cards:** DM Serif Display italic caps, white over dark footage and black on light, with the keyword in the accent colour.
3. **The paper split.** Near-white paper (#F2F1ED) with fine grain and a soft palm shadow at the top left. The speaker sits in a full-width band from y 1092 down, with rounded top corners and no border, in a close-up. The head breaks out over the band's top edge. Above it, a rounded 16:9 card (864x486 at y 298) shows the thing being talked about: a capture, a clip, a number or an engine figure.
4. **B-roll cards.** Full screen. The capture or clip sits in the card up top and an accent-coloured trace draws around it. Use one for every tool, site or product that is named, as it is named. The stage behind the card:
   - `blur`: a blurred blow-up of the same thing (dark or colourful pages);
   - `light`: a plain light page (white pages);
   - `dark`: black (code editors);
   - `auto`, the default, picks light for bright pages and blur for the rest.
5. **Type.** Inter Tight, DM Serif Display italic, JetBrains Mono for labels and counters. The accent is the brand's (orange #FF6A1F by default). Change it in a brand file: `long-video-to-reels/reference/brand.md`.
6. **Sound.** A quiet tick when a b-roll card arrives, pops and ticks as figures build, a ding when a number lands. No whoosh on cuts, and no music unless asked.

## Motion

Every shot change is a move that carries the eye, on the curves in `motion-toolkit` (`window.AE`):

| What | Move |
|---|---|
| speaker to full-screen card | slides in from the right over 0.5 s, S-curve [.42,0,.2,1], at most ~130 px a frame, with a smear from its real speed |
| card to card | both travel as one strip over 0.56 s on [.62,0,.32,1] |
| card to speaker | slides off to the left over 0.46 s and reveals the shot |
| the card inside a b-roll frame | lags its frame by 70 px and settles last |
| full to split and back | a 0.5 s camera move (`morph=`); the head pop rides it |
| cards on the paper | travel in on `kit.land`, duration from distance, opacity on in about 4 frames |
| exits | about 0.65x the entrance, speeding up on `kit.leave` |
| captions | cut on at the onset with a 10 px settle; lines cut off |
| holds | the capture inside a card pushes 1.05x |

Rules:
- Never a whip that covers the frame in one frame. Over a still shot it looks like a rendering error.
- No preset eases, no blur-ins on everything, no even staggers. Use `react(i)` from `paperkit` (or `AE.react(i)` in JS) for things that arrive together.
- Pieces on the paper wait for the camera move. One that starts with a move enters once the band has mostly moved, and one whose shot ends in a move is gone before it starts. Otherwise it sits on the face for a few frames.
- One standout moment per reel at most.

## Steps

1. **Ingest, pick the moment and cut** with long-video-to-reels (steps 1-4), up to `validation problems: 0`.
2. **Write a shot list from the spoken lines**, one picture per line or clause:
   - the full shot for claims and emotional lines;
   - the paper split with a card for the thing described;
   - a b-roll card for every tool, site or product named;
   - a number card for every number.
3. **Collect media.** One capture per named site, made with `long-video-to-reels/scripts/capture.mjs` (public pages only; hide pop-ups with `--hide` or `--click`), plus the user's own screen recordings and clips. Get logos with `fetch_logo.py`. Ask before downloading anyone else's video.
4. **Write `reel.py`.** Copy `scripts/template.py` and declare the shots with `r.layout` first, then the cards. Anchor every time with `r.at("spoken words")`.
   ```bash
   PY=~/.cache/reels-edit/venv/bin/python
   RD=~/reels/my-video/reels/01-slug; P=$RD/video; T=~/reels/_tools
   PAPER_NOPOP=1 $PY $RD/reel.py $RD $P                       # quick build without the cut-out; read the pacing line
   $T/render_reel "<source video>" $RD/edl.json $P/base.mp4 $RD
   $PY $RD/reel.py $RD $P                                     # full build: cuts the head out of base.mp4
   ```
5. **Check, render and finish** as in long-video-to-reels. Give the render a bigger heap:
   ```bash
   cd $P && NODE_OPTIONS=--max-old-space-size=8192 npx --yes hyperframes@0.10.41 render . --format mp4 --quality delivery --fps 30000/1001 -o video.mp4
   bash ~/.claude/skills/long-video-to-reels/scripts/finish.sh $P $RD ~/reels/my-video/final/my-reel.mp4
   ```

```python
sys.path.insert(0, os.path.expanduser("~/.claude/skills/paper-pop-out/scripts"))
from paperkit import PaperReel
r = PaperReel(RD, P, keywords=["bread", "orders", "tools"], face=(0.51, 0.40))
at = r.at
r.layout(0, "split"); r.layout(at("and with that"), "full")   # declare the whole shot list first
r.card("screens/x.png", t0, t1)                              # card on the paper (png, jpg, mp4); inner= for html
r.number(t0, t1, 90, frm=20, label="ORDERS A WEEK", land=t)  # a spoken number, counting on the word
r.panel(t0, t1); r.notifs(..., zone="card", scale=.78)       # an engine figure on a dark card
r.broll("screens/site.png", t0, t1)                          # full-screen b-roll card
r.serif(t0, t1)                                              # the words in serif caps for a stretch (a hook line)
r.chapter(t0, t1, "FIRST", logo="zoom", name="Zoom")         # only when the speaker counts items
r.lockup(t0, t1, logo="google", count=(1, 15, "TOOLS"), grid=15)   # only when the speaker names a count
r.build()
```

The full list is in `reference/components.md`. The rules are in `reference/style.md`.

## Framing the head

- **Measure the face first.** Look at one frame of the source and pass the face centre as `face=(x, y)` fractions. If the head doesn't rise over the band, this is usually wrong.
- `face_y_band=0.20, band_zoom=2.30` are the defaults. The head should break out by about 100 px and never reach the caption at the seam (y 878, give or take 40). Lower `band_zoom` to about 1.8-2.1 for 1080p footage.
- The cut-out is made only where the pop can be seen, one `fg_<start>_<end>.webm` per paper shot. It is rebuilt when `base.mp4` or the shot list changes. Don't cut out a whole reel: a full-length 4K cut-out can time out the render.
- `pop=False` turns it off. `PAPER_NOPOP=1` skips it for one build.
- **Judge the head pop on a render, not a snapshot.** A snapshot can pull the wrong frame from the transparent clip and show a ghost beside the speaker.
- A chair headrest behind the head can stick to the cut-out. `pop_kind = "lift"` with `pop_crop` (the head area in source pixels) gives crisper hair and hat edges.

## Check

- Text contrast on every b-roll stage. A white page on the `blur` stage washes out white caps; use `light`.
- The seam caption is clear of the head and the card.
- Serif caps lines fit, and logos are right.
- Every word, logo and card edge is inside x 100-980 and y 270-1590, and under x 890 below y 1150 (`reels-shared/docs/safe-area.md`). A row of cards is at most 880 wide. Look at the phone view: `$PY ~/.claude/skills/reels-shared/tools/phoneview.py final.mp4 --n 8 -o phone.jpg`.
- Look at a new transition frame by frame before the full render.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** the card above the speaker, when there is no real screen or clip to show.
- **Look:** "warm editorial photo, soft window light, cream and orange tones".
- **Options:** `--shape 4:3`.

## Files

- `scripts/paperkit.py`: the kit (`PaperReel`, `react`).
- `scripts/paper.py`: draws the paper background, cached in `~/.cache/paper-pop-out`.
- `scripts/template.py`: a full example reel script to copy.
- `reference/components.md`, `reference/style.md`.
