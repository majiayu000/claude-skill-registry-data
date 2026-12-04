# Layouts: Dot lattice parameter showcase

Design units of the canvas: 16:9 is 1920 x 1080, 9:16 is 1080 x 1920. The lattice is drawn on an 840-unit square (its width once the
gap setting has opened it) and scaled to the aspect (9:16: 724 units, 0.862; with a brand 684, 0.814). Lines are multiples of 1.5 units (a whole pixel in the
720p preview). There is no card under the lattice: the dots lie on the ground and its faint grid.

## The boxes

| Part | 16:9 | 9:16 |
|---|---|---|
| opening line | one row at x 194, y 192, room 640 (60 units) | one row, centred, y 218 (y 263 with a brand), room 888 (62 units) |
| accent bar under its first half | 10 units thick, 2 units under the line box | the same |
| panel | 194, 300, 640 x 600, radius 36 | 96, 1152, 888 x 428 |
| rows | six rows from y 96, pitch 80 (panel-local) | from y 72, pitch 54 |
| row columns | name at x 44 (room 188), track at x 256 (220 wide), number right-aligned 40 from the edge | name at x 44 (room 232), track at x 300 (400 wide), number 44 from the edge |
| lattice at its place | centre 1346, 540; 650 units across at rest, 840 after the gap setting | centre 540, 725; 724 after the gap setting (with a brand: centre 540, 748; 684) |
| lattice at the end | centre 960, 466, grown by 6 % (a disc about 735 units across) | centre 540, 752 (39 % of the height), grown by 19 % (26 % with a brand): the same finished size |
| closing line | one row centred on x 960, from y 860, room 1500 (88 units) | two lines centred on x 540, from y 1196, room 888 (88 units) |
| accent bar under its first half | 11 units thick | 12 units thick, with 14 units of air before the second line |
| brand (optional) | one line, 44 units (never smaller), the headline's typeface, at x 194, y 100 above the opening line, room 500 | the same, centred, y 200, room 888 |

16:9: the title and the panel form a column 640 wide (194 to 834), the lattice lies on the right (926 to 1766 at its widest; the stagger's waves and the dots' own size take it to about x 900 to 1790 and y 90 to 985); text stays
out of the outer 96 units (card thumbnails crop 5 % per side). The lattice is a drawing and may come closer to the edge than the
text does. 9:16: the title, the lattice and the panel lie between y 218 (a brand: y 200) and y 1580, so nothing to be read lies in the top 200 px or
the bottom 340 px; everything is centred sideways (the panel 96 px from each edge). Only the top and the bottom are kept clear of the
platforms' buttons; the column along the right-hand edge can cover the right end of the panel. In 9:16 the stagger's waves take the lattice to about y 340 to 1107 at its widest: 44 units under the title's bar and 45 above the panel (with a brand y 384 to 1109, 44 and 43); it is never closer than 40 units to either, at any frame. The brand is on the picture from the first frame to the last, has no track, and every dot stays 16 units or more away from the room it may use.

## The lattice (lattice-local, 840 units)

29 x 29 = 841 dots, the middle dot at the centre. Pitch 23.2 units at rest, 30 after the gap setting (about 30 % more). A dot is 9 units across at
rest. Per dot, worked out in `latticeDots()` and written into its markup: the grid position (u, v), the row's parity (s), the diameter
after the size setting (sz, 4.5 to 21.5), the stagger's lift (wy) and the slide of its row (rs), the distance from the middle (r, which the density setting's circle and
the closing wave use), the stroke's angle (th) and how much of a stroke it may become (tl), the distance from the vortex's centre (q2,
where the tilt ripple starts), the outward unit vector (ux, uy) and the tone (a colour from the palette). A low-discrepancy sequence
(`frac(0.5 + 0.7548776662 (i + 1) + 0.5698402910 (j + 1))`) shakes the borders between the tones. Nothing is drawn from a random number.

## The panel (panel-local)

Heading at x 44, y 30 (26 in 9:16); hairlines between the rows; the highlight (14 units in from each side, 14 less than the row
pitch high, radius 22, the accent at 14 %, a 5-unit accent bar at its left) under every row's words; per row the name, a 10-unit
track with its filled part and a 36-unit thumb (a grey disc with a hole at rest, the accent after it has been moved) and the number.

## Type (design units; floors in brackets)

| Where | Size |
|---|---|
| opening line | 60 (40) in 16:9, 62 (40) in 9:16, shrinks to fit |
| closing line | 88 (52) in both, shrinks to fit |
| brand (optional) | 44, never smaller; warns when the name does not fit its room |
| row names | 40 (28) in 16:9, 34 (28) in 9:16, one size for the six |
| numbers | 36 in 16:9, 32 in 9:16 |
| panel heading | 30 (28) |

Nothing is below 28 units (18.7 px in the 720p preview). A line that cannot fit at its floor is a warning that names its field. The
space between the two halves of a line is the headline font's own word space.

## Palettes

The same ground, grid, ink and accent as the series (paper `#F2EFE7` / `#FF5B3A`, clay `#A9533B` / `#FFD166`, night `#0D0F13` /
`#C6F432`). `screen...` draws the panel; `edge` and `shadow` its outline and drop shadow; `toneA` and `toneC` the light and the deep
end of the accent family the tint setting uses (both read at least 2:1 on the ground). Ink on the accent is at least 4.5:1 in all three.
