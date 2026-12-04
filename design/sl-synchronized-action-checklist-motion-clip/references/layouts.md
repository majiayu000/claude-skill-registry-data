# Layouts, type and palettes

All positions are design units of the canvas: 1 unit is 1 output pixel at the default size. The marketplace preview is the
16:9 canvas recorded at 1280 x 720, so there 1.5 units are one pixel. Every box edge, border and hairline of the 16:9
phone is a multiple of 1.5 units and lands on whole pixels in the preview. Numbers marked "example" are what the
bundled copy measures at.

## Canvases

| aspect | canvas | output | list | phone |
|---|---|---|---|---|
| 16:9 | 1920 x 1080 | `clip-16x9.mp4` | left, vertically centred on the phone | right, 486 x 918 |
| 9:16 | 1080 x 1920 | `clip-9x16.mp4` | on top, its left edge on the phone's left edge | below, centred, 4/3 as wide and with 4/3 the type of the 16:9 phone: 648 x 984 |

The 9:16 phone is 4/3 of the 16:9 one in width and type (1.33 times, the brief asks for at least 1.15). With 4/3 every
multiple of 1.5 units in the 16:9 phone becomes a whole number of pixels at 1080 x 1920 (1.5 becomes 2, 4.5 becomes 6,
13.5 becomes 18), so hairlines and edges stay crisp there too. It is 984 high, not 1224, because of the safe area below.

In 16:9 the outer 96 units on each side stay free (a card thumbnail crops 5 % per side): the list starts at x 216 and
the phone ends at x 1684.5.

### 9:16 safe area

The Reels and TikTok interfaces cover the top 200 px and the bottom 340 px of a 1080 x 1920 picture, so everything that
must be seen (the heading, the three rows, every control of the phone that changes, the button in its scheduled state) lies
between y 200 and y 1580. Measured on the default clip: the heading's box starts at y 204 (its letters at about y 213); the
rows start at y 380, 464 and 548 and the last ends at 608; the phone's top is at y 668 and its Post button spans y 1490 to
1570 (2 px more while it swells); the phone's shell ends at y 1652, and below the button it holds only the home bar. Two
things buy the room, in this order: tighter spacing (heading to rows 48 instead of 72, row pitch 84 instead of 96; in the
phone the gaps between groups, see the 9:16 rows below) and a shallower cover box (141 units instead of 288, a 411 x 141
strip). The phone is not scaled down: its text sizes are the same as before. A heading folded onto two lines is limited to
the band y 204 to 636, so it shrinks to 73 and the phone still starts at y 668.

## The list

| | 16:9 | 9:16 |
|---|---|---|
| left edge | x 216 | x 216 (the phone's left edge) |
| heading | Smiley Sans Oblique, 132, room 840 wide, down to 84 | same face, 128, room 792, down to 72 |
| heading line height | 1 em (1.06 em when folded onto two lines) | same |
| gap, heading to first row | 84 | 48 |
| row | box 66 (border 4.5, radius 16.5), text 33 to its right | box 60 (border 4, radius 15), text 27 to its right |
| row text | Barlow SemiBold 58, room 720, down to 42 | 54, room 705, down to 40 |
| row pitch | 114 | 84 |
| block | heading and rows, centred on y 540 (top 285 for one line) | heading and rows, pinned to the top of the band y 204 to 636 (top 204, any number of heading lines) |

Example, 16:9: the heading Before you post is 747.9 wide at 132; the rows measure 474.3, 523.7 and 566.6 at 58; row tops
501, 615 and 729. Example, 9:16: heading 725.2 wide at 128; rows 441.6, 487.6 and 527.5 at 54; row tops 380, 464 and 548;
the block ends 60 above the phone.

Fit rules (engine text measuring, `ctx.text`, from the bundled font files; kerning and ligatures are off in both
renders):

- The heading is set on one line at the largest size at which it fits, up to its full size (about 16 characters fit at
  full size). When that size would be below 80 % of the full size (16:9), or below what a folded heading would get (9:16:
  73), it is folded onto two lines instead, split at the word boundary that makes the two lines most even, and set as
  large as the room allows; the block, heading plus rows, has to stay inside its band, which is why a folded heading in 9:16
  is 73 high. Never below the floor (84 in 16:9, 72 in 9:16). A line break written into `copy.title` is kept.
- All three rows share one size: the largest whole-pixel size at which the longest row fits (about 26 characters at 58,
  36 at 42).
- A line that does not fit even at its smallest size is reported. `run.mjs --production` stops with the line and the
  size it needs.

## The phone

The device is a rounded body (radius 72 in 16:9, 96 in 9:16) with a 13.5-unit bezel (18 in 9:16), a 1.5-unit edge line
in the palette's `rim` colour (so the outline reads on a dark ground), and a soft drop shadow. There is no notch and no
brand mark. The screen is 459 x 891 units in 16:9 (612 x 948 in 9:16), with a 58.5 radius (78). The numbers below are
16:9 screen-local units; multiply by 4/3 for 9:16 (the rows from the title bar down sit higher there, see the 9:16 rows).

| part | box (x, y, width x height) | notes |
|---|---|---|
| status bar | time at x 36, centre y 33; signal 27 x 21 at x 310.5; Wi-Fi 27 x 21 at x 346.5; battery 40.5 x 18 at x 382.5 | the time is `copy.screen.time`; the icons are drawn (four signal bars; Wi-Fi as a dot and three arcs; a battery), all in the screen ink, 9 units apart, on the centre line y 33; they never change |
| title bar | back chevron at x 24; title at x 48, centre y 90; pill right-aligned at x 435 | `app`, 30 semibold; `badge` pill 36 high, 21 medium; after the closing beat `badgeDone` in the same place on the accent colour (the wider of the two decides how much room the title has) |
| cover photo | 24, 126, 411 x 288, radius 18 | `background-size: cover`, moved by `timing.coverFocus`; a 1.5-unit shade at its edge |
| selection ring | 6 outside the photo, border 6, radius 24 | accent colour; off until step 1 |
| chip | at 36, 366, 36 high, pill | `chip` white on the photo; after step 1 `chipDone` in the accent with a tick |
| Caption | label at y 438; field 24, 468, 411 x 54, radius 18, 1.5-unit border | label 21 medium; text 24 regular (fitted, 23 for the example) |
| Clip | label and length at y 546 (30 high); strip 24, 588, 411 x 66 | `clipLabel` 21 medium; the length 24 semibold, right-aligned |
| strip | six frames 66 x 66 with 3-unit gaps, radius 12 | each frame is the cover photo zoomed 2.2 to 2.6 times at its own place: for the bundled photo the tree, the sun, a wheel and chainring, the saddle and top tube, the handlebars, the other wheel and the wall |
| trim handles | 18 x 78 (6 beyond the strip above and below), radius 6, a 3 x 21 grip | at the ends until step 2; frame bars 4.5 thick join them |
| cut-off ends | the strip ends beyond the handles, under a 74 % screen-colour veil | 69 units each side for 0:42 to 0:28 (a sixth) |
| rule | 24, 666, 411 x 1.5 | hairline |
| Schedule | icon 42 x 42 at 24, 693 (radius 12); title at x 78, y 687; value below at y 717; switch 78 x 45 at 357, 691.5 | title 27 semibold, value 21 regular, switch off until step 3 |
| button | 24, 783, 411 x 60, pill | `button` 27 semibold, filled with the screen ink, text in the screen colour; after the closing beat `buttonDone` on the accent colour, text in the tick colour (both labels share one size: the largest at which the longer fits) |
| home bar | 132 x 6, centred, y 867 | |

The 9:16 rows (the same parts and sizes, screen-local units at scale 1, to be multiplied by 4/3): title bar at y 60
(not 72); cover photo 24, 114, 411 x 141 (not 126 and 288); Caption label at y 273 and field at 303; Clip label at 375 and
strip 417; rule 495; Schedule row 513 (icon at 522, title 516, value 546, switch 520.5); button 603; home bar 687; the
screen ends at 711. The status bar is unchanged. The gaps are 12 (title bar to the ring), 18 between groups instead of 24,
and 30 from the Schedule row to the button instead of 39.

Spacing runs on 6 and 12: gaps of 12 (title bar to photo, strip to rule), 24 (side margins, between groups), 6
(label to field). Corner radii come from one set: 18 for the photo and the field, 24 for the ring (the photo plus its 6
offset), 12 for the strip and the icon, 6 for handles, full pills for chips, tags, the switch and the button.

### Type in the phone

| text | face and weight | size (16:9 units) | 720p pixels | floor when fitted |
|---|---|---|---|---|
| title bar title | Barlow SemiBold | 30 | 20 | 24 |
| caption text | Barlow Regular | 24 (23 for the example) | 15 | 21 |
| length of the clip | Barlow SemiBold | 24 | 16 | 21 |
| Schedule title | Barlow SemiBold | 27 | 18 | 21 |
| Post button (and its scheduled label) | Barlow SemiBold | 27 | 18 | 21 |
| status time, tag (both words), chips, field labels, schedule value | Barlow Medium or Regular | 21 | 14 | 18 |

Body text is never below 21 units (14 px in the preview), small print never below 18. The 9:16 sizes are 4/3 of these.

## Palettes

`paper` is the default. The ground, grid and ink are shared with the other clips of this series; the accents and the
phone colours are this clip's.

| colour | `paper` | `clay` | `night` |
|---|---|---|---|
| ground | `#F2EFE7` | `#A9533B` | `#0D0F13` |
| grid line (1.5 units every 72) | `#E3DFD5` | `#B6614A` | `#1B1E24` |
| ink: heading, rows, unchecked box | `#1E1D1A` | `#FBEFE3` | `#EEF1F5` |
| accent: ticks, ring, handles, switch | `#FF5B3A` | `#FFD166` | `#C6F432` |
| tick and chip text on the accent | `#1E1D1A` | `#2B1710` | `#0D0F13` |
| phone body | `#121316` | `#1B100C` | `#0A0B0E` |
| phone edge line (1.5 units) | `#3B3E45` | `#F2CDBB` | `#6D7787` |
| screen | `#FFFFFF` | `#251610` | `#151921` |
| screen ink | `#1E1D1A` | `#FBEFE3` | `#EEF1F5` |
| screen muted ink | `#6B6E74` | `#C8A899` | `#9BA4B3` |
| screen hairline | `#E8E9EC` | `#3B2820` | `#262C37` |
| field and tag | `#F3F4F6` | `#32211A` | `#1F2530` |
| switch off | `#D5D7DC` | `#5C4338` | `#3C4452` |

Contrast (WCAG ratio): ink on the ground is 14.7 : 1 in `paper`, 4.65 : 1 in `clay` and 16.9 : 1 in `night`, so the
row text clears 4.5 : 1 in every palette. The tick on the accent is 5.5 : 1 (`paper`), 11.8 : 1 (`clay`) and 15.0 : 1
(`night`). In `clay` the accent is a light yellow so that it stands clear of the terracotta ground (3.6 : 1); because a
yellow would vanish on a white screen, `clay` and `night` use a dark screen and `paper` a light one.

A cover photo can be any picture; the chips, tag and ring carry their own backgrounds, so they read on any photo.
