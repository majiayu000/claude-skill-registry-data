# Layouts: Cross-device sync reveal

Design units of the canvas: 16:9 is 1920 x 1080, 9:16 is 1080 x 1920. Every screen is drawn at one size in both aspects.
Lines are multiples of 1.5 units (a whole pixel in the 720p preview).

## The screens (final framing, top left)

| Screen | Size | 16:9 | 9:16 |
|---|---|---|---|
| phone | 360 x 640, radius 54, bezel 10.5 | 96, 130 | 37, 230 |
| laptop | screen 560 x 350 plus a base 600 x 18 | 690, 110 | 463, 230 |
| watch | case 168 x 200, bands above and below (30 each) | 886, 602 | 683, 690 |
| release log | 500 x 240, radius 27 | 1290, 140 | 37, 990 |
| message thread | 450 x 270, radius 27 | 1330, 450 | 583, 990 |
| line | one row at y 892 (16:9), two rows from y 1370 (9:16) | centred | left at x 79 |
| brand (optional) | one line, 44 units (floor 28), the line's typeface, its box ends 4 units above the line's | above the line, from the line's left edge | above the line, from x 79 |

16:9 keeps the outer 96 units free (card thumbnails crop 5 % per side). In 9:16 every screen lies between y 230 and 1260 and the
line between 1370 and 1560, so nothing to be read lies in the top 200 px or the bottom 340 px. In 9:16 the group is centred sideways: the phone and the
log are 37 units from the left edge, the laptop's base 37 from the right edge and the thread 47. Only the top and the bottom
are kept clear of the platforms' buttons; the column along the right-hand edge can cover the cards on the right.

## The camera's first frame

`LAYOUT[aspect].cam`: the world is `s` times the final size (16:9: 2.45, 9:16: 2.7) with the point `focus` at `at` (the
middle of the frame). In 16:9 the frame shows the phone from its status bar to the end of the third row (the other screens
start more than 20 units outside it); in 9:16 it shows the whole phone (the focus 50 px below the middle of the frame, so the clock
starts at y 209), with the title bar at y 320 and the three rows between y 630 and 1330.

## The phone (screen-local, 339 x 619)

Status bar at y 13; title bar at 54 (back arrow, task, the share button on the right); counter at 108; the progress track at
144 (9 high); three rows of 78 at y 170, 260 and 350 (card, box 36, label, strike); the note label at 449 and its card at
478; the home bar at the bottom.

## Type (design units; floors in brackets)

| Where | Size |
|---|---|
| line (tagline) | 96 (64) in 16:9, shrinks to fit; 96 (56) in 9:16 |
| brand (optional) | 44 (28), shrinks to fit the line's width, then warns |
| phone: title, counter, rows, clock, note label | 30 (24), 24 (21), 27 (21), 21, 21 |
| laptop: title, badge, counter, rows | 27 (21), 21, 24 (21), 27 (21) |
| log: title, rows, values | 21, 24 (21), 24 (21) |
| thread: sender, time, bubbles | 27 (21), 21, 24 (21) |
| watch: number, label | 36, 21 |

Nothing is below 21 units (14 px in the 720p preview). A line that cannot fit at its floor is a warning that names its field.

## Palettes

The same ground, grid, ink and accent as the series (paper `#F2EFE7` / `#FF5B3A`, clay `#A9533B` / `#FFD166`, night `#0D0F13` /
`#C6F432`). `device`, `rim` and `shadow` draw the bodies; `screen...` the apps; `panel...` the dark log and the watch face.
Ink on the accent is at least 4.5:1 in all three (ticks, the marker's words, the stamp).
