# Layouts: Dust dissolve card reveal

Design units of the canvas: 16:9 is 1920 x 1080, 9:16 is 1080 x 1920. The group (opening line, second line, card, and the
brand above them when there is one) is centred: in 16:9 on the canvas, in 9:16 on the middle of the safe area (y 890, between
200 and 1580). Every line, the card, the closing line, the chip and the brand are centred sideways.

## The pieces (final positions, top left, with the default copy)

| Piece | 16:9 | 9:16 |
|---|---|---|
| opening line | one row at y 141, 92 units (floor 64): halves at x 538 and 992.5, one space of the face (17.5 units at 92) apart | two rows at y 420 and 525, 100 units (floor 56) |
| stroke under the second half | 7 units thick, y 248 | 8 units thick, y 641 |
| second line | 44 units (floor 30), y 277, centred | 40 units (floor 28), y 671, centred |
| card | 1080 x 566 at 420, 374; radius 40; header 92, four rows of 112, foot 26 | 940 x 598 at 70, 763; rows of 120 |
| closing line | two lines at 116 units (floor 60), y 347 and 470; its stroke at y 605 | two lines at 108 (floor 56), y 778 and 892; stroke at 1017 |
| chip | 493 x 84 at 713, 649; type 44 (floor 28); each digit has a window 44 units tall | 489 x 80 at 296, 1062 |
| brand (optional) | one line, 48 units (floor 44), the line's typeface, centred above the opening line, from the first frame to the last: at y 100, and the opening line, second line and card are then 41 units lower (opening line y 182, card y 415) | y 379, and they are 41 units lower (opening line y 461, card y 804) |

The closing line and the chip are one stack, centred on the canvas (16:9: y 540; 9:16: y 960, which is inside the safe area), a
little higher than the card, which is lower than the canvas centre because the opening lines stand above it. The closing line is
under the card's width, and a mask of its own shows it only behind the gust's edge (in 16:9 its first line starts above the
card's top, so the card alone could not hide it). 16:9 keeps the outer 96 units free (with a brand the group runs from y 100
to 981); in 9:16 everything that has to be read lies between y 420 and 1361 (the card's lower edge; with a brand, between 379
and 1402), so nothing lies in the top 200 px or the bottom 340 px (the dust leaves the card's place to the right and up and
may cross those bands, and the name above the line; it is not to be read).

The brand is a wordmark: it is not in the wrapper that the gust eats, has no animation of its own and is there in the first
frame and the last. It has the group's top to itself: its line box is 58 units tall (1.2 of its size) and 24 units clear of the
opening line's box; the group is centred with it, so it is the group that moves, never the closing line or the chip.

The number in the chip rolls in one window per digit: a window is 44 units tall (about the size of the type), as wide as the
widest figure, fixed on the chip's line, with hard edges: a figure moves up and down inside its window and is not seen outside
it. The figure at rest is centred in the window and on the baseline of the words beside it.

## The card (card-local units)

Title at the left of a 92-unit header (32 units, the three dots at the right); a hairline under the header and between rows.
A row: the tile (64 x 64, radius 18, the name's first letter) at 40 (36 in 9:16), the name (40 units, floor 24) 24 units after
it, the price pill at the right (54 high, 20 units of padding each side, price 38 units, floor 24). The band (150 units) lies
under all of it.

## Type (design units; floors in brackets)

| Where | Size |
|---|---|
| opening line | 92 (64) in 16:9, 100 (56) in 9:16, shrinks to fit |
| second line | 44 (30) / 40 (28) |
| card title, names, prices | 32 (24), 40 (24), 38 (24) |
| tile letter | 30 |
| closing line | 116 (60) / 108 (56), at most two lines, split where the longer is shortest |
| chip | 44 (28), shrinks until badge, words and number fit 1100 units (940 in 9:16) |
| brand | 48 (44), never smaller than 44 |

Nothing is below 24 units (16 px in the 720p preview). A line that cannot fit at its floor is a warning that names its field.

## Palettes

The same ground, ink and accent as the series (paper `#F2EFE7` / `#FF5B3A`, clay `#A9533B` / `#FFD166`, night `#0D0F13` /
`#C6F432`). `screen...` and `field` draw the card and the chip; `crumb` is the hairline round a grain of paper. Ink on the accent
is at least 4.5:1 in all three (the prices on the marks, the tick on the badge).
