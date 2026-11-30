---
name: charles-print-botanical
description: "Makes botanical print pieces from real 16th- to 19th-century plates in open collections: a bloom or bouquet cropped hard, printed as its period would have printed it, with true words in the plate's own period face, as a stamp, a stamp set or a poster. Use for botanical, floral, herbarium, mushroom or insect posters and stamps. Sets and foil are charles-print-stamps; charles-print-design routes."
compatibility: "Node 18+, Google Chrome, and the npm package playwright-core (npm install in kit/, or run from a project that has it). Plates, fonts and study references are fetched from the network."
---

# Goal

A piece that looks like it left a print room: one real historical plate, cropped so hard it fills the sheet, on bone
paper, with a few true words set small. The picture is never generated and never floats: it is somebody's etching or
lithograph, credited in its own imprint line.

The kit is in `kit/` (`<kit>` below; `kit/README.md` has every command). For a stamp, the object's numbers are in
[references/stamp.md](references/stamp.md); if `charles-print-stamps` is installed, it owns sets and finishes, and a
finish's recipe overrules this skill's paper, ink and colour rules for whatever takes the finish (a foil engraving
sits on a dark panel; the subject, the source, the words and the typeface stay as below).
Sources and plate preparation are in [references/pictures.md](references/pictures.md).

# Steps

## 1. Learn the subject, then say one true thing about it

Spend five minutes on facts before pictures: the species' Latin and common names, when each flowers, what visits
it, what it was used for, who drew it and when. Then write three idea lines, each *a fact* + *how the crop or set
shows it*. Ideas come from these questions:

- What do these species share (a week of the year, a pollinator, a poison, a meadow)?
- What does the plate show that a photograph would not (the back of a flower, a root, a section, a seed)?
- What happens next (bud, bloom, seed head)?
- What did the engraver leave on the plate (a signature, a plate number, a mistake)?

Take the facts from the plate's own caption and its collection record first, then from what you know of the
species; a fact you cannot trace to one of the three stays off the piece. The idea is settled only after step 2:
rewrite the three lines against the plate you kept, since "how the crop shows it" depends on what that plate draws.

Why facts first: the piece's words all come from this list, and a bouquet with no claim is wallpaper.

## 2. Find the plate

Follow [references/pictures.md](references/pictures.md): search the source its table names for your subject, and
one museum by the plant's name for comparison; look at the thumbnail sheets; download up to three candidates at the
largest size offered (into `<dir>/work`, so only the plate you keep lands in `pic/` with its record); keep one.
Choose with this test, in order:

1. **Dark enough to hold the sheet.** It has darks that go nearly black, and either one colour that burns (a red,
   an orange, a deep pink) or a hard contrast of its own (a white bloom over near-black falls). Pale plates on a lot
   of paper read as clip art however large you crop them.
2. **Dense where you will crop.** Somewhere in it there is a region at least 40% of the plate wide where blooms and
   leaves overlap with no paper showing through.
3. **Sharp at 100%.** You can count etched or stippled lines. Soft scans and halftone reproductions from books are out.
4. **Clean record.** The collection marks it public domain or CC0 and names the maker and date.

## 3. Prepare it

```bash
node <kit>/print.mjs plate <scan.jpg> --out <dir>/pic/plate.png --box x,y,w,h --max 4000 --density 1.2 --chroma 1.12
node <kit>/print.mjs grid <dir>/pic/plate.png                # read focal points off the labelled grid
```

- `--box` (fractions of the scan) must sit inside the plate mark and exclude captions, so no border line survives,
  and outside every tip of the subject, so nothing is cut before the frame decides.
- The prepared picture needs `data-zoom` x the picture box's width x 2 pixels across, or the render refuses it as
  soft. A 2,300 px scan carries a 530 px frame up to a zoom of 2.1: for a closer crop, find a larger scan.
- `--density` 1.1 to 1.3 and `--chroma` 1.08 to 1.16: old colour has faded, and on our paper it needs its darks back.
  Stop before the reds clip or the greens turn blue.
- Open the result. The plate's paper must be pure white edge to edge (it will be multiplied into ours); a grey strip
  along one side means the box caught the plate mark: move it in.
- Paint out what is not the plant: the engraver's signature, a plate number, a fold line, a scrap of the next
  figure. `node <kit>/print.mjs erase <dir>/pic/plate.png --box "x,y,w,h;x,y,w,h"` (fractions read off the grid).
  Why: on the stamp these survive as ghosts and specks, and a blind judge reads them as carelessness.

## 4. Compose from the picture

For a set, start from ACROSS (one plate running through the gutters, the set templates' default); take DETAILS
(one subject a stamp) only when the idea needs it.

```
What does the plate give you?
├── a bouquet or a plant with stems, paper round it → VIGNETTE: the mass sits low and covers 55 to 70% of the
│         frame, stems run off the bottom, the lead bloom is 40% of the frame's width or more. If the mass cannot
│         reach 55% without an edge cutting a bloom's tip, go CLOSE: let the frame cut through the mass instead
├── one to three large blooms on a spray            → CLOSE: crop until the lead bloom is 55 to 90% of the frame's
│         width; the frame cuts through the second bloom and the leaves, never through a tip
├── one creature or one bloom drawn whole (an insect, a shell, a seed head)
│                                                   → SPECIMEN: the whole subject, clear of every edge by 5% of
│         the frame's width or more, in a stamp of its own shape (a spread moth: landscape)
├── dense edge to edge, and the idea is about parts or sides → DETAILS: a pair, strip or block, each cell ONE
│         subject at the same `data-zoom` (first: different zooms give different line weights) and the same place
│         in its box; its share of the cell then runs 45 to 80% as the subjects differ. Or run ONE crop across the
│         gutters, each stamp showing its part
├── a bouquet, and the idea is a set of its species → ACROSS: ONE crop of the bouquet across the gutters, each
│         stamp its part, so a neighbour continues into the next stamp instead of grazing an edge. Never cut one
│         bloom a cell out of a bouquet: its neighbours touch every edge, and four renders of nudging will not
│         clear them. For one species a cell, take one plate per cell from one book instead
├── dense edge to edge, and the idea is one stem or one line through it → SLIT: a window 22 to 36% of the
│         stamp's width, full height, the rest bare paper for type
├── separate figures of one subject on paper (a fruit whole and cut, a flower and its seed) → DETAILS with one
│         figure a cell, all at one `data-zoom`; when the figures differ in size, let the smaller sit lower in its
│         cell, never zoom it up (different zooms give different line weights)
├── a thin plant that covers under 40% of its frame when whole → CLOSE on its bloom, in the bloom's own shape
└── none of these → find another plate. Do not shrink a dense plate to fit: at half size it is a postage-stamp
          picture of a picture.
```

Then follow stamp.md in this order: the stamp's shape from the subject's silhouette ("Forms and sizes"), the
picture placed and every edge decided ("Edges"), and only then the type, hung in the corners the render reports as
bare paper ("Where the type goes"). Numbers that hold in every branch:

- Place by focal point: `<img class="plate" data-focus="0.47 0.50" data-zoom="1.36" data-at="48% 69%">` puts the
  plate's point (47%, 50%) at 48% across and 69% down its box, the plate 1.36 boxes wide.
- After each render read `covers N% of its frame` and every `clips the art` line, and move or zoom until none is
  left. Three or four renders is normal. Why: a spray of leaves always has a tip near some edge, and a clipped tip
  is the fault blind judges named most often.
- Nothing a neighbour left behind may show: a petal of the next figure, a dot of colour. Erase it.
- Multiply, never cut out: `class="plate"` sinks the art into the paper, so its whites become paper. Why: nothing on
  a printed sheet is whiter than the paper, and that one constraint is what makes paint and type look like one print.

## 5. Take the colours from the plate

- `node <kit>/print.mjs palette <dir>/pic/plate.png` lists the plate's colours, most chromatic first. The first one
  that belongs to the lead bloom is the burning colour. For a stamp, the ground comes from it by stamp.md's
  ground tree (deepened when it is an accent, the plate's darkest colour when it fills the stamp). Why: a ground that echoes the picture makes every part
  of the piece point at the subject.
- Paper `#F3EAD9` to `#EFE5D2`. Ink `oklch(0.21 0.025 70)`: brown-black, because the plates' own line work is brown.
- No colour enters that is not in the plate. Type is ink; rules are ink.

## 6. Set the type

A stamp takes its faces from its issue (stamp.md, "The issue"), and the issue's period face from the plate's date:
before 1720 `garamond` (EB Garamond) or `fell` (IM Fell); 1720 to 1790 `caslon`; 1790 to 1840 `bodoni`; after 1840
`oldstd` (Old Standard) or `serif` (Newsreader). GRAVURE and DIECUT bring their own (Archivo; Bodoni Moda with
Archivo), FOIL its own (Cormorant Garamond). List every face in `<html data-fonts="...">`. Why: three makers in a
row set every stamp in one serif with one italic word, and judges read the set as a template; the plate's own
decade is a reason for the face that no other stamp shares.

For a PLATE stamp on a 600 px stamp (stamp.md, "Type sizes", has the sizes for a set's cells):

| Element | Setting |
| --- | --- |
| Title | 54 to 62 px, weight 400, tracking -0.022em, line height 0.99 (Newsreader: `"opsz" 72`) |
| Value | 62 to 68 px, same cut, lining figures, the ¢ at 0.48 size raised to the cap line |
| Stacked lists, POSTAGE, captions | 12.5 to 13 px capitals, weight 500, tracking 0.24em, line height 1.6 |
| Latin binomials | 16 to 21 px italic (stamp.md's range), sentence case, genus capitalised, species not |
| Imprint line | 12 px capitals, tracking 0.2em, in the bottom margin |

The title's form follows what the title is, within what the issue allows (ENGRAVED sets every name in capitals):

```
What is the title?
├── a name (a species, a place, a month)        → sentence case, roman: "Tiger lily"
├── a claim or an instruction                    → sentence case with its one key word in italic: "Shut, then *open*"
├── the plate's own title (a motto, a name engraved on it) → as the plate spells it: "FLOS CINIS"
└── a label or a class (a family, a collection)  → tracked capitals at 0.6 of the title size with full-size
                                                    initials: "THE NIGHTSHADES"
```

The value's form is the issue's. Use one form across a set.

On a poster, scale from the sheet instead: title capitals 5 to 7% of the sheet's width, small capitals 2.2% (so they
read on a phone), margins 5 to 6%.

Words, all from step 1 and the source record:

- **Stacked list** (PLATE only): two to six things IN the crop or true of the subject, one a line: the species you
  can point at in a bouquet, or for a single species its parts, its season, what visits it. Only what you can check.
- **Imprint line:** the plate's own credit in the print trade's words: `pinx.` after the painter, `sculp.` after the
  engraver, `del.` after a draughtsman, `exc.` after a publisher who issued it, `fec.` after an artist who both
  drew and etched it, then place, year and plate number. Example: `J. L. PRÉVOST PINX.` and `PARIS, 1805 · PL. 27`.
  A plate signed by a press or a garden keeps that signature as it stands (`LITH. & PICT. IN HORTO VAN HOUTTEANO`),
  and a plate that credits its makers in its own words keeps those words (`THE FLOWER BY REINAGLE, MOONLIGHT BY
  PETHER`). A number printed on the plate is `NO.` unless the plate itself says Pl. or Tab. For a
  volume of a serial, the record's date is often the series' first year: take the year from the volume. Leave out
  a place the record does not give. Why: it is the attribution, and it is the most convincing line of type on the
  sheet.
- **Value:** a number of one or two digits from the record: the plate number, else the year's last two digits,
  the volume, a count you can make in the picture, or an hour the picture shows. Never the same value, or the same
  credit, on two pieces of one job: a judge saw "73¢" and one Van Houtte credit on two stamps and called both
  templated.
- **Title:** the idea from step 1 in one to four words.

## 7. Spot engravings, at most two

A small black line engraving in a margin (a bee, a seed head, a root) adds a second drawing style without a second
colour. Use one only when it is a real relative of the subject (its pollinator, its fruit), 7 to 12% of the stamp's
width, on bare paper. Cut it from a plate of many (pictures.md, "Line engravings"): zoom the grid round it first
(`grid --box`), then `plate --mono --black 0.08 --white 0.72 --trim`. A decorative sprig with no relation is filler:
leave it out.

## 8. Render and check

`node <kit>/print.mjs render <dir>`, fix every `PROBLEM` (clipped tips, type on the picture, a faded postmark), then
walk each frame edge of `out/piece.png` at full size for slivers and scan residue (stamp.md, "What the render must
show"), and open `out/piece-phone.png`: the lead bloom must read as that flower in one glance, and you must be able
to name the piece's one peak. Then the blind check:
`node <kit>/print.mjs check <dir>/out/piece.png --route botanical`, a fresh agent ranks the lettered images without
knowing which is yours, you fix what it names, and you repeat with a new agent until yours is not last and not
called generated or templated twice running.

# Never

- **Never generate the plant.** If no plate exists for the subject, say so and offer the nearest relative that has one.
  Why: the whole value of this style is that the picture is real.
- **Never name a species you cannot see in the crop,** and never invent an attribution. Take both from the record.
- **Never leave the plate at its natural size inside the frame.** Crop into it.
- **Never add a colour the plate does not have,** a drop shadow under the art, or a white box behind it.

# Deliver

The piece (`out/piece.png`, `out/piece-phone.png`), the idea in one line, the credit and licence of each picture
that is ON the piece (not of rejected candidates), from
`pic/sources.json`, and the last blind check's ranking.
