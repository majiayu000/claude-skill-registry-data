---
name: charles-print-japanese-swiss
description: "Makes Japanese Swiss print pieces: bone paper, black ink and one red sun behind a real monochrome photograph or ink painting, with true vertical Japanese and a few checked facts, as a poster, a tutorial poster in steps or a stamp pair. Use for Japanese, Japan, sun, kanji, Kamekura or ink-landscape posters and stamps. Stamp sets and foil are charles-print-stamps; charles-print-design routes."
compatibility: "Node 18+, Google Chrome, and the npm package playwright-core (npm install in kit/, or run from a project that has it). python3 with Pillow and NumPy for style/tools. Pictures, fonts and study references are fetched from the network."
---

# Goal

A piece that looks like a 1960s Japanese poster printed today: one red disc, a real photograph or ink painting in
black, bone paper, Japanese set top to bottom, and a few true facts in small type. The sun is the one idea, so it
must mean something about the subject: the hour it rises there, the season the work is shown, the place it reaches
first. Every word is a fact a stranger can check, and every line of Japanese is checked for meaning, reading and
setting before it goes on.

The kit is in `kit/` (`<kit>` below; `kit/README.md` has every command). Use this kit's commands even when
`charles-print-stamps` is installed: its copy of the kit may be a different version, so read its stamp.md for what
a stamp must carry, not for commands. This style's parts are in `style/`:
`japanese-swiss.js` and `.css` (the sun, the sky cut, the colour filter, the tone curve, the inks, `data-until` for
steps) and `tools/*.py` (tones, skyline, seams, strokes). For a stamp, the object's numbers are in
[references/stamp.md](references/stamp.md). Finding and preparing pictures is in
[references/pictures.md](references/pictures.md).

Start every piece the same way:

```bash
node <kit>/print.mjs new <dir> --format poster|poster-step|stamp|pair
cp <skill>/style/japanese-swiss.css <dir>/style.css; cp <skill>/style/japanese-swiss.js <dir>/style.js
```

In the page, load `style.css` after the kit's print.css and `style.js` after print.js, and add `noto-sans-jp` (a
poster) or `shippori-mincho` (a stamp over an ink painting) to `data-fonts`. Run every command with `PRINT_PORT` set,
from a folder where playwright-core resolves.

# Steps

## 1. Find what the sun stands for

Spend five minutes on facts before pictures. Write three idea lines, each *a fact* + *how the sun and the crop show
it*, from these questions:

- When does the sun rise or set over this subject, and where does it reach first (a summit, a cape, a solstice)?
- What happens here at dawn, at New Year, at an equinox? When is the work shown, the shrine opened, the pass closed?
- Which true numbers belong to it: a time, a height, a date, coordinates, a size in centimetres?

When the subject has no hour or season of its own (a painting shown at no fixed time), the sun stands for the
season it depicts (a winter landscape: the winter solstice, or 立冬 when winter begins), and the words say so.

Keep the line whose facts you can source twice, from the subject's own records (an observatory, a museum record, a
national news page). Why: a red disc with no reason is the flag on a postcard. Two blind judges called a red disc
behind Fuji "the most worn image of Japan there is", and both still ranked it first, because the timeline under it
proved the year's first light reaches the summit at 06:42, four minutes before the coast.

## 2. Find the picture

Follow [references/pictures.md](references/pictures.md). Choose with this test, in order:

1. **A shape the sun can sit behind:** a summit, a ridge, a pine crown, a roof, a tower, with sky, mist or bare
   paper above it. Without one the disc floats over the picture like a sticker.
2. **Darks that reach near-black and lights that can become paper:** snow, cloud, mist, a white wall. A hazy
   picture with neither prints grey all over.
3. **Sharp at the size it will print:** twice the shown width in source pixels, counted on the part you crop. If
   it cannot fill 40% of a 1214 x 2048 sheet's height that sharply (a small old print), use the 1080 x 1440 sheet
   or choose another picture: a band of empty paper above a small picture was the price of keeping it sharp.
4. **A clean record:** public domain or CC0, maker and date named. Never generate the picture: this style's value is
   that the mountain, the pines or the street are real.

## 3. Prepare it

```
What is the picture?
├── a colour photograph → <print-photo mode="mono" filter="…" curve="…" grain="0.3"> (pictures.md, "Photographs")
│     filter: red when snow, cloud or a pale building must stand out of sky or haze; orange for the same, gentler;
│             none or yellow for a dark mountain against a blue sky (red darkens the sky to the rock's tone);
│             green for foliage; blue to thicken haze so far ridges fade the way ink wash holds distance.
│             The skyline may be traced with one filter and printed with another: trace with the one tones.py
│             shows separating sky from land best, print with the one that gives the subject its drawing
│     curve:  measure each region with style/tools/tones.py, then: the nearest dark ridge 0.02 to 0.10 (solid with
│             a hint of texture), each farther ridge a step paler, snow, cloud, haze and sky 0.96 to 1 (bare paper)
│     sky:    sky="cut" knock=".sun" land="…", the points from style/tools/skyline.py; open its overlay and walk
│             the whole line before you use it
├── an ink painting or a woodblock print (screen, scroll, album leaf)
│     → node <kit>/print.mjs plate <scan> --out pic/x.png --mode lift --white 0.955 --density 1.15 (paper)
│       on brown or darkened silk: --mono --black 0.3 --density 1.25 --white 0.92 (the lift alone leaves it pale
│       and blue)
│       a folding screen: crop ONE whole panel (its edges are the painter's), or paint the joins out first with
│       style/tools/seams.py
└── a black-and-white photograph → <print-photo mode="mono"> with a curve, no filter
```

- Never `mode="grain"` on a photograph in this style. Why: it broke snow into sugar and a forest into television
  static, and a blind judge went straight to both. `mono` keeps the photograph a photograph, and its film grain
  still reads as print.
- The photograph's own haze, cloud and sky go to bare paper, never to a pale grey. Why: a judge called a grey haze
  beside the mountain "airbrushed fog... murky grey, not clean paper". (A designed sky tone, below, is a different
  thing: smooth, faint and placed.)
- After rendering, read `N% of the photograph was cut as sky`, then look at the cut's edge at full size. A step in
  haze or a grey patch beside a cloud means the traced line is wrong there: add `--hand` points and trace again.
- **A sun on a sea horizon:** no `knock`. Clip the sun's box at the horizon (`clip-path: inset(0 0 Npx 0)`) and
  whiten the sky above the horizon in a prepared copy of the photo; rocks, boats or a rope standing above the
  horizon are cut out by hand (`print.mjs erase` on the copy) or left over the sun, multiplied.
- Where the sun's rim runs over a part of the subject that prints as bare paper (lit snow, a white wall), the red
  ends on a line with nothing under it: a judge read it as "a straight cut over nothing". Give the sky a faint tone
  that deepens toward the horizon, knocked out by the land like the sun, so the white edge stands against it:
  `<print-gradient class="skytone" stops="0:#ffffff, 0.35:#ffffff, 1:oklch(0.875 0.01 80)" angle="90"
  grain="0.05" coarse="1.2" warp="0.05">` over the sky's box with `mix-blend-mode: multiply`, under the sun, and
  `knock=".sun, .skytone"` on the photo. Keep its darkest at 12% grey: darker reads as murky haze.

## 4. Place the sun, then the type

The picture decides where everything goes. Render after each move.

**Poster** (1214 x 2048, 3:4, or the tutorial 642 x 856):

1. The picture runs edge to edge (its subject 1.1 to 1.7 times the sheet's width, so it leaves both sides) across
   the lower 40 to 60% of the sheet, and its high point (summit, crown, roof) sits between 30% and 45% of the width
   from one side, never at 50%. Why: sun and summit both centred was "a static bullseye" to a blind judge. Two
   summits close together: centre the sun on the one the facts name, which is also where the crosshair goes. Why: a
   sun centred between two summits with the crosshair on one was "the sun doesn't rise where the poster says".
2. The sun is centred on that high point and behind it (`knock` cuts the land out of it), 65 to 75% of the width
   across, its centre 0 to 3% of the sheet's height above the high point, so the land covers its lower third to
   half.
3. Its rim leaves the sheet decisively (cut by 7% of its diameter or more) or clears the edge by 5% of the width or
   more. Never closer than that: a near miss reads as a mistake.
4. The Japanese title runs top to bottom from the top RIGHT corner (vertical columns start at the right), glyphs 15
   to 17% of the sheet's width (`.tate.jp-display`, Noto Sans JP 900). A small column of facts (`.tate.jp-text`,
   2.5% of the width) stands to its left, so the title is read first. If the high point and the sun need the right
   side, put them on the right and the Japanese still top right, above the sun.
5. Type and sun either clear each other by 5% of the width or one crosses the other by a third of a glyph or more.
   Why: 出 over the sun's rim by 30 px was "a collision, not a planned overlap".
6. The English title hangs from the opposite top corner, as big as the Japanese is heavy: 8 to 9% of the width,
   Archivo 700, tracking -0.03em, broken onto two lines. Under it, the date and the coordinates in mono at 2.5%.
   Why: at 6% it was "timid beside 初日の出".
7. The facts with numbers become a graphic on the picture's darkest band, in paper-coloured type: a timeline, a
   scale, a height bar, drawn to the data at one scale chosen so the span fills the measure between the margins
   (12 minutes across 578 px gave 44 px a minute), with the one red repeated as a dot on the subject's own value.
   Labels 2.6% of the width, lines 1.5 px, the dot 2.2% (17 px, 1.5 px and 14 px on a 642 px sheet); every tick
   label centred on its tick (inset the axis so the first and last stay inside the margins); the graphic's lowest
   line as far from the bottom edge as the side margins. If that band is not dark (a white wake, a beach), darken
   it with a multiplied gradient (the sky tone recipe in step 3, its stops reversed) until the type reads on it.
   Why: plotted on their true positions, the sunrise times were the first thing four judges praised; as a three-row
   table they read as a train timetable; at 15 px the labels and the dot "nearly vanish" on a phone; a left-aligned
   first label and a 28 px foot against 57 px sides were named as slips.
8. At most one mark: a thin crosshair (`<print-orn name="fix" size="40">`) on the exact point the coordinates
   name, only when that point is bare rock, snow or water. Never on a shrine, a gate, a person or a boat: two judges
   read it there as "a gunsight". No other ornament: no seal, no rules that lead nowhere, no scale without units.
   Source lines (the photographer, the observatory) are a step smaller and lighter than the date, never the same.

**Stamp** (references/stamp.md for the object; this style changes only these):

```
How many pictures?
├── one → a single on a black ground: the sun behind the picture's high point, 45 to 60% of the stamp's width,
│         the Japanese title down the free side
└── two halves of one thing (the two screens of a pair, dawn and dusk, two sides of a valley)
          → a se-tenant pair on black (cols="2", 80% of the canvas width), each cell in its picture's own shape:
            slit cells about 0.39 wide to 1 tall for screen panels, the 904 x 670 pair (cells 0.67 to 1) for
            hanging scrolls; never cut a scroll's sides to fit a slit,
            ONE sun across the gutter so the perforations cut it, the Japanese columns on a diagonal (one stamp's
            at the top, the other's at the bottom), the English title split across the gutter so the pair reads
            as one sentence ("Pine Trees" | "at New Year")
```

- The sun of a pair and both strokes layers are children of `<print-stamp>`, after the cells, in the sheet's
  coordinates: a strokes image sits at its cell's x + the picture box's offset, and every clip is the same
  `clip-path: circle(r at cx cy)` with the sun's centre in sheet px.
- Over an ink painting, print the sun opaque (`style="mix-blend-mode:normal"`, after the pictures) and lay the
  painting's strokes back over it: `python3 -I <skill>/style/tools/strokes.py pic/x.png pic/x-strokes.png` (the
  plate without its mist), placed exactly over the plate, multiplied, clipped to the disc. Why: a sun multiplied
  under the mist turns a second, brighter red in the gutter, and the eye reads two colours.
- On a misty painting the render calls a picture under 40% ink "empty". Keep the panel when it holds one dark
  crown or figure that reads on the phone copy; otherwise take another panel.
- Walk each picture's four box edges at full size. Faint tone that stops at the box (old paper at a panel's foot,
  mist cut by the edge) reads as "the scan rectangle": raise `plate --white` to 0.96 or 0.97, or end the box on
  clean paper. Inside the sun, the strokes layer stops at each picture's edge: keep the gutter between the
  pictures 50 px or more so the break falls on the perforations, not inside a picture.
- Every stamp carries: the title (the work's name or the fact, 1 to 4 words), the Japanese title down the free
  side, a value taken from the record (a panel's number, the year's last two digits), two or three lines of record
  (medium, size, date) in capitals of 12 px or more, and the imprint line in the bottom margin (maker · collection ·
  accession number). Why: a judge ranked a pair first and still said "no denomination... not yet a stamp", and its
  11 px capitals "vanish on a phone". The sun stays inside the picture or leaves it by 15% of its diameter or more.

## 5. Words and the Japanese

- Every English word is a fact from step 1: the title (what the sun stands for, 1 to 4 words), the date, the
  coordinates of the point the crosshair marks (decimal degrees, 4 places), the numbers on the graphic, the
  picture's maker and date. 15 to 40 words on a poster plus one line naming the source of the numbers, 20 to 45 on
  a stamp pair.
- Japanese is never a translated slogan. Use only what Japanese text really says about this subject: its name
  (初日の出, 松林図屏風), a place (富士山頂), a time (午前六時四十二分), a maker (長谷川等伯筆), a label
  (右隻　第四扇). Take it from a Japanese source: a museum record, a Japanese news page, the work's own title.
- Before rendering, write the check down, one row per string: the text, its reading in kana, its meaning, its
  source, and its setting (vertical, `text-orientation: mixed`, numbers as kanji numerals such as 四十二 and never
  42 turned on its side, an ideographic space U+3000 between items). Why: one wrong character is the fastest way to
  look generated, and the person reading it may be the one person who can tell.
- The panels of a folding screen count from the right (第一扇 is the rightmost), and the right screen of a pair is
  右隻.

## 6. Colour and ink

- Paper `oklch(0.925 0.014 85)` (style.css `--paper`), ink `oklch(0.19 0.006 80)`, one red `oklch(0.585 0.21 29)`.
  Nothing else. The red appears as the sun and once more as a small echo (a dot on the data).
- The sun: `<print-sun class="sun" smooth fade="0" mottle="0.05">`: one even red, as Kamekura printed it. At most
  `fade="0.15"`, never more mottle than 0.06, never the speckled dissolve (`grain` above 0.3 without `smooth`):
  judges read a blotchy disc with an even dark rim, a red fading to pink, and the dissolve, all as software.
- Big black type takes `filter: url(#jsw-sumi)` with `mix-blend-mode: multiply`, small type `.ink`, type reversed
  out of a dark photograph `.paper-ink`. The sheet is `<print-paper cloud="1.7" mottle="1.4">` with
  `<print-grain amount="0.075">`.
- Never a red seal (hanko) as decoration. Why: a seal with no owner is the souvenir-shop sign for "Japan". Use one
  only when it is the real seal of the work's maker, reproduced from the source.

## 7. A tutorial poster in steps (`--format poster-step`, 642 x 856)

Build the final first, then mark what arrives at each step. This order passed two blind step tests (each state
preferred to the one before, at 642 and at 300 px):

| Step | The one move | How it is marked |
| --- | --- | --- |
| 0 | The plain start: the colour photo small and centred on white, the title and facts in centred Helvetica | each plain part has `data-until` = the step its designed form arrives |
| 1 | The photo in black and white, cropped in, edge to edge, sky cut | a print-photo with `grain="0"`, `data-step="1" data-until="6"` |
| 2 | The sun behind the high point | `<print-sun flat mottle="0" data-step="2" data-until="6">` |
| 3 | The Japanese title down the side, the small column beside it | `data-step="3"` |
| 4 | The numbers become the graphic, the crosshair on the point | `data-step="4"` |
| 5 | The English to the top corner | `data-step="5"` |
| 6 | Printed: bone paper, the inked sun, sumi on the big type, grain | a second print-photo with `grain="0.3"`, the textured sun, `print-canvas.ge-6` filters, paper and grain `data-step="6"` |

Everything stays clean until step 6 (white page, flat red, plain black). Why: step 6 then reads as the moment it
becomes a print, and judges preferred it even though its red is darker.

## 8. Render and check

`node <kit>/print.mjs render <dir>` (`--steps` for a tutorial; `--scale 4` for a print, which holds a 1214 px wide
sheet sharp to about 41 cm wide at 300 dpi). Fix every `PROBLEM` except the ones this style expects on an ink
painting: a whole panel's art meets its own edge, a misty panel covers under 40%, and the strokes layer
(`*-strokes.png`) is read as a second picture. Then, at full size, walk the sky cut, the sun's rim, every frame edge and every line of type; open `out/piece-phone.png` and name
the one peak (the sun on the high point). Then the blind check:
`node <kit>/print.mjs check <dir>/out/piece.png --route japanese-swiss` (for a poster add
`--refs brutalism-03,brutalism-02,brutalism-08,brutalism-10`). A fresh agent ranks the lettered images without
knowing which is yours; fix what it names and repeat with a new agent until yours is not last and not called
generated or templated twice running.

# Never

- **Never generate the picture,** and never put words inside a picture.
- **Never invent Japanese** or set a line no native writer would write. If you cannot source the Japanese name of
  something, leave its Japanese off.
- **Never stack the clichés:** sun + Fuji + seal + cherry blossom + a brush font. One sun, one picture, plain type.
- **Never a faux-Asian display face** or a brush script; never Inter.
- **Never centre both the sun and the subject,** and never let type or an edge graze the sun.

# Deliver

The piece (`out/piece.png`, `out/piece-phone.png`; a tutorial's `out/piece-step-0.png` to `-6.png`), the idea in one
line, the Japanese check table, the credit and licence of each picture on the piece (from `pic/sources.json`), the
source of every fact, and the last blind check's ranking.
