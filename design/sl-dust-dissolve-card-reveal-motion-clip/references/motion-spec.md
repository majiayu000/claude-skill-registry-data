# Motion spec: Dust dissolve card reveal

Every time is in clip seconds at 30 fps with the default timing (`timing` moves them, see SKILL.md). The beats are apart by
stillness (0.20 s before the second line and before the chip, `pause` = 0.30 s before the gust) and a reviewer's still sits in
the middle of each pause, so a still never catches a move. Curves: `out` is `cubic-bezier(0.33, 1, 0.68, 1)`, `inOut` is
`cubic-bezier(0.65, 0, 0.35, 1)`, `in` is `cubic-bezier(0.32, 0, 0.67, 0)`, `backOut` is `cubic-bezier(0.34, 1.56, 0.64, 1)`. A
cut is a hard switch keyed half a frame early, so it lands on a frame. Every movement lasts 0.3 s or more; the only instant
things are two cuts that nobody can see (the closing line is switched on at 2.50 s with its mask hiding all of it, and the
wrapped picture is switched off at 3.60 s, after the mask has hidden every pixel of it).

## The underline and the second line (0.05 to 0.95 s)

| When | What | Curve |
|---|---|---|
| 0.05 to 0.35 | the stroke under the second half of the opening line is drawn from its left end (scale x 0 to 1) | inOut |
| 0.55 to 0.95 | the second line comes up: opacity 0 to 1, 20 units of rise, blur 8 px to 0 | out |

Frame 0 is already the whole picture; the stroke is the first thing that moves, 0.05 s in, so the shot never sits still at the
start, and the scan begins at 0.60 s.

## The scan (0.60 to 2.20 s)

The band (150 units tall, a soft wash of the accent with a thin line on its lower edge) lies on the card's face, under every
word, clipped to the card. It moves down at a steady pace (one row between two marks), its opacity comes up over 0.3 s and goes
down over the last 0.3 s. Its centre reaches the four rows at 30, 47, 64 and 81 % of `scan`: 1.08, 1.35, 1.62 and 1.90 s. A row is
marked from the moment the centre reaches it, the cause before the effect:

| When (row n) | What | Curve |
|---|---|---|
| mark n to mark n + 0.3 | the price pill grows from its left end (scale x 0 to 1), the price turns to the ink-on-accent colour, the tile turns to the accent and its letter to the ink-on-accent colour; the tile pops (scale 1.1 at +0.12) | out, inOut |

Nothing glows when the band has gone: the card keeps only its four marks.

## The gust (2.50 to 4.20 s)

`#wrap` (the opening line, the stroke, the second line and the card) is masked by 23 (16:9) or 40 (9:16) horizontal stripes of 48
units, each a gradient whose position is the edge `--er` plus its own offset (up to 100 units, 70 in 9:16, from a seeded
sine and noise) and whose soft width is 92 units (80). `--er` runs linearly from left of the picture to right of it over `dust`
(2.50 to 3.50 s): a gust has no slow end. Left of the edge the picture is gone.

The closing line (and its stroke) lies in the title layer under the card, switched on at 2.50 s and drawn at blur 5 px, scale
0.965; both settle (`out`) while the edge crosses. Its stack (with the chip below it) is centred on the canvas, which puts the
first line of the 16:9 clip above the card's top, so the card alone cannot hide it: the closing line has a mask of its own, the
same stripes the other way round, driven by its own `--er` with the same values. It is shown only where the edge has passed,
so the words come up as the dust clears and nothing is typed, and it is shown BEHIND the card's last visible pixel, never
ahead of it: the picture's mask is clear left of `--er` + its stripe's offset - 46 units (40 in 9:16), and the closing line is
fully there only left of that point less 28 units (20 of lag, 8 of soft edge). Per stripe the offset is the lowest of the
stripe's own and its two neighbours' (the stripes overlap by 1.5 units, so a seam row belongs to both), and 20 units of lag
are more than the 13 or so by which the closing line's own scale (0.965 to 1 about the canvas middle) moves its mask over the
card. So at no moment does a letter or the closing stroke lie on card that is still there; the cost is a thin band, a frame
or two wide, in which neither is seen.

The dust: 540 grains from a seeded generator (mulberry32, seed 147, drawn in a fixed order; nothing is random at render time).
Each starts on something that was there (letters, marks or the card's paper), at the moment the edge reaches its stripe (a
little before, up to 0.07 s after), and lives 0.62 to 0.92 s; a flight that would end later than 0.70 s after the edge has
crossed (4.20 s) is cut short there, so that the last grain is gone by then for any copy (at the default, 14 of 540 are cut, by
under 0.1 s). Its one track is a progress p from 0 to 1 (linear); its place is calc() of p and constants written on the element:
sideways `dx (2p - p^2)` (130 to 430 units in 16:9, 0.7 of that in 9:16; paper 0.8 of that), lift `dy (2p - p^2)` (30 to 220 up),
a fall `gy p^2` (10 to 120), a drift `w p (1 - p)` on both axes, a turn `rot p` (paper crumbs up to 360 degrees either way),
opacity `min(1, 30 p) min(1, 2.4 (1 - p))`: in within a thirtieth of its life, gone when p is 1. Mix: 154 ink, 74 accent, 24
muted, 288 paper (3.5 to 13 units; paper crumbs have a hairline round them so they show on a ground of their own colour). By
0.6 s after the edge has crossed fewer than 20 grains are still seen, and the chip comes up 0.9 s after it, 0.2 s after the last.

## The chip (4.40 to 5.65 s)

| When | What | Curve |
|---|---|---|
| 4.40 to 4.75 | the chip's base comes up: opacity 0 to 1, 26 units of rise, scale 0.94 to 1 | out |
| 4.50 to 4.85 | the badge on the left pops (scale 0 to 1) and its tick is drawn (from 4.55) | backOut, out |
| 4.85 to 5.65 | the number rolls: one reel per digit, each a column of cells moving up inside a window of its own; the first digit travels 0 to its value, the next one extra turn of ten, the next two, so the last digits spin fastest and all land together | out |
| 4.90 to 5.20 | only for a value of more than one integer digit: the leading places (the tens, the hundreds, a thousands separator) come in (opacity 0 to 1) and the words move apart half the room each way (the words before the number slide left, the units digit and everything after it slide right, 13 units each for one extra digit of the default type) | inOut |

The base and the badge have arrived before the number moves: until 4.85 s the chip reads the plain start value, `Saves $0 a
month` for the default `63` (`0.0 GB freed` for `13.5`: the units digit and every digit after the decimal point at 0, the point
in its place), centred as it is; nothing is seen of a leading place. The number then rolls up, and 0.05 s later the leading
places come in as the words make room for them (the places and the move share one curve and one 0.3 s span, so the words
never lie on a place that is not there yet; the leading windows themselves do not slide). The decimal point is the last `.`
or `,` followed by one or two digits; a separator before the units digit belongs to the leading places. A window is one cell
(44 units) tall and fixed on the chip's line, with hard edges: a figure is seen only inside its window, so a figure in the
middle of its roll is a figure sliding through a slot and never one standing above or below the words. At rest it is centred
in the window and on the words' baseline.

Nothing moves after 5.65 s: 2.05 s of stillness, at least 1.2 s by the rules (1.3 s with every timing value at the slowest of its
range).

## Sections and held moments

Four sections, one reviewer still each, at the section's start plus its hold offset (`max(0.68 d, d - max(0.4, 0.15 d))`); the
effect solves each section's length so that the still lands in the middle of a pause:

| Section | Still at | Shows |
|---|---|---|
| ready | 0.45 s | the line, underlined, over the card |
| marked | 2.35 s | all four charges marked, the second line up, the band gone |
| cleared | 4.30 s | the card and the first lines gone, no grain left, the closing line where the card was |
| saved | 7.25 s | the chip with its number and tick |

The marketplace poster is the frame at 3.33 s (frame 100; `meta.preview.poster` in `effect/index.mjs`): the closing line is
uncovered whole (this is the first frame in which it is, with its stroke), 500 of the 540 grains are still in the air and a strip
of the card, 40 to 190 units wide, is still at the right with the last of the price pills. An earlier frame (3.07 s, frame 92)
caught the card half there and the closing line cut in two, which shrinks to a broken picture at thumbnail size. The poster is
taken in the middle of a move on purpose, so the baking tool reports it (a poster before the last movement) and that report is
expected. The platform's own choice when a preview names no moment, the 60 % frame (4.62 s), would show the chip arriving.

## What to keep when you change the effect

- Frame 0 is a whole picture: the line and the card with all four charges.
- The cause comes first: the band reaches a row before it is marked, the edge passes before the closing line shows, the chip's
  base and badge arrive before the number rolls.
- No movement shorter than about 0.3 s, none in the last 1.2 s, and every still on a frame where nothing moves (the compile
  fails otherwise); a pause of 0.2 to 0.3 s between beats.
- The band and every other effect lie under the words; nothing keeps a glow when its move is over.
- A digit is never seen outside its window, and the number never reads a row of zeros: until it rolls it reads 0 (0.0).
- The closing line never lies on card that is still there; the brand (when set) is never part of the gust and never moves.
- The dust is computed, never drawn at random while rendering; one element, one track per grain.
