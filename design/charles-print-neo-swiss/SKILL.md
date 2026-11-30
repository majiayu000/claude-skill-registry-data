---
name: charles-print-neo-swiss
description: "Makes neo-Swiss print posters and label stamps: a real monochrome photograph or a grainy gradient, a grotesk headline stating the one fact the picture proves, small type taken from the record, one hot colour, checked bilingual Japanese. Use for neo-Swiss, Swiss-style, International Style, brutalist or grainy-gradient posters. Stamp sets and foil: charles-print-stamps; charles-print-design routes."
compatibility: "Node 18+, Google Chrome, and the npm package playwright-core (npm install in kit/, or run from a project that has it). Photographs, fonts, study references and the Japanese checks are fetched from the network."
---

# Goal

A sheet that looks printed in two inks and reads as fact: one real photograph, one headline in grotesk stating the
single fact that photograph proves, a few lines of small type copied from the photograph's own record, one hot
colour. Where no photograph can exist, the subject's own numbers divide the sheet into fields of a grainy gradient.
It is judged on a phone beside the best studio posters, where a critic names three things first: ornament with no
job, copy that would fit any subject, and pieces that share one skeleton.

The kit is in `kit/` (`<kit>` below; `kit/README.md` lists every command and component). This style's own parts are
in `style/` (`<style>` below): `swiss.css`, `swiss.js`, `ja.mjs` and `template/`. Photograph sources and treatments
are in [references/pictures.md](references/pictures.md). A stamp's numbers are in
[references/stamp.md](references/stamp.md); if `charles-print-stamps` is installed, it owns sets and finishes.

# Steps

## 1. Collect the record, then find the one fact

Start the piece and a notes file before any layout:

```bash
node <kit>/print.mjs new <dir> --format poster          # or --format stamp
cp <style>/swiss.css <style>/swiss.js <dir>/
cp <style>/template/poster.html <dir>/piece.html        # or template/stamp.html
```

In `<dir>/notes.md` write ten facts about the subject or more, each with where it came from (fetch the subject's
Wikipedia article and the sources it cites, the holding museum's or archive's own record, the photograph's
caption; never from memory): names, dates, places, counts, sizes, what it was called at the time, who made
it. Then find the photograph (steps 2 and 3) and add ITS record: the caption its maker wrote, its catalogue or
negative number, its date, who and what is in it.

Write three idea lines, each *one fact* + *what on the sheet proves it*. These questions produce them:

- What does the picture show that the subject's name does not? ("Frame 3 of 12: no hoof touches the ground.")
- Which number describes the subject, and can the sheet perform it? ("Enlarged 25 times: the same shoot again at
  ×1." "Three movements: three bands in their proportions.")
- What did its maker write on it: a caption, a code name, a negative number?
- What was it called then? ("Boulder Dam in 1942. Hoover Dam since 1947.")

Keep the line that could only be this subject. The headline is that fact: its number, its one-word name, two to
four words, or a sentence quoted from the record (step 5b).

- A request for someone's own event, studio or product: the facts are theirs. Use every fact they gave (what,
  when, where, who, how many). Never invent a date, a venue, a price or a name; a slot with no fact stays empty.
- Why facts first: a blind critic ranked two fact-led posters above ten manifesto posters and said why: "its
  headline is the one fact its photo proves". "Design builds worlds" fits any sheet, so it reads as generated.

## 2. Choose what carries the sheet

```
Is there a real photograph of the subject, or of the object it is about?
├── Yes, and the subject has a clean outline on a plain ground or sky
│        (a tower, a plant, a tool, a statue, a figure)                → CUT-OUT: cut from its ground, it stands on
│                                                                         the sheet with type tucked behind it
├── Yes, and it survives as pure black and paper
│        (a silhouette, a hard-lit eye or hand, a skyline, a diagram)  → PHOTOCOPY: hard black, blown up
├── Yes, a tonal scene (a room, a machine, a wall, a landscape, a crowd) → TONAL: the photograph is the sheet
└── No photograph can exist (a piece of music, a date, a quantity, a rule) → DIAGRAM: the subject's own numbers
                                                                          divide the sheet into fields of a gradient
```

- An idea has an object. A talk on type has a type case; a club night has its sound system; a law has the paper
  it was printed on. Search for the object before choosing DIAGRAM.
- Never a gradient with a slogan on it. Why: the critic called those "a grainy-gradient preset with a headline"
  and ranked all three of them in the bottom four of eleven.
- Never generate a photograph when a real one exists (pictures.md, "When nothing real exists", is the fallback).

## 3. Find the photograph and prepare it

Follow [references/pictures.md](references/pictures.md): search two sources, look at the contact sheets, download
three candidates, keep one. It must pass, in order:

1. **It reads at thumbnail size.** On the contact sheet you can name the subject and see one big shape.
2. **It has a true black and a paper white** somewhere, or can be graded to them. Flat grey prints stay flat.
3. **It is big enough:** the part you will show is at least 900 px wide for a band or a cut-out, 2,000 px for a
   full sheet. (PHOTOCOPY forgives a 2.5 times enlargement; the others do not.)
4. **Its record is clean:** public domain or CC0, with a maker, a date and a number you can print.

Then prepare it by route (pictures.md has the settings and how to tell each has worked): CUT-OUT with
`print.mjs plate --mode cut --mono`, PHOTOCOPY and TONAL with a crop (`plate --mode keep --box`) and `<print-photo>`.

## 4. Sheet, ink and the one colour

One colour besides black and paper. It comes from this tree, top to bottom:

```
Does the subject own a colour (a line's livery, a book's cloth, a lamp's light, a team's shirt, a word in its name)?
├── Yes, with a published value → that value. Write the source in notes.md.
├── Yes, but no value is published (an album called Blue) → the table's nearest colour
└── No → a colour from the table that no other piece in this job uses
```

Where a gradient sits comes from the picture: it starts where the photograph's light is (the bright side of a
sky, the lit face of a wall) or, with no picture, where the subject's own numbers put it.

| Colour | Value | Laid over paper it reads | Type that sits on it |
| --- | --- | --- | --- |
| Signal yellow | `#FFDD12` oklch(0.90 0.18 100) | warm yellow | black |
| Vermilion | `#F0431F` oklch(0.63 0.22 33) | red-orange | black |
| Magenta | `#FF3F86` oklch(0.66 0.24 2) | hot pink | black |
| Teal | `#39AC9E` oklch(0.67 0.10 185) | sea green | black |
| Cobalt | `#2A49C9` oklch(0.44 0.20 266) | ultramarine | bone |

- Black type needs a field of lightness 0.62 or more, bone type 0.45 or less. Between the two, no type.
- Ink is `oklch(0.17 to 0.19, 0.006 to 0.012, <the colour's hue>)`, paper `#E8E5DC`, bone `#EDE9DF`. Never `#000`
  or `#fff`. Why: printed black is warm and a little grey, and white paper reads as a screen.

The colour is used at one to three sizes: a field or a giant numeral, then a block or a ring that has a job, then
nothing else. Once is enough when no second use has a job.

**Gradients.** The ramp is smooth and the grain is fine. The settings that match printed spray:

| Use | Element |
| --- | --- |
| Colour over a paper sheet (the paper's texture stays) | `<print-gradient class="field overprint" stops="0:#FFDD12, 0.60:#FFE136, 0.745:#FFFFFF, 1:#FFFFFF" angle="90" warp="0.1" grain="0.1" coarse="1.8">` |
| A sheet that is all colour | `<print-gradient class="field" stops="0:#DFE5D4, 0.30:#39AC9E, 0.72:#0E4447, 1:#06181A" angle="84" warp="0.09" grain="0.09" coarse="1.6">` |
| A burned sky, so bone type reads over a photograph's top | `<print-gradient class="overprint" stops="0:#1a1917, 0.5:#55524c, 1:#FFFFFF" angle="90" warp="0.05" grain="0.09" coarse="1.6">` over the top 30% |
| Texture, once, over everything | `<print-grain amount="0.1" size="1.3">` (0.13 and 1.4 on a sheet that is all colour) |

- `grain` stays between 0.08 and 0.1 and `coarse` under 2. Why: at 0.2 and 3 the two inks break into television
  static at feed size; measured against printed posters, their ramps are continuous with grain on top.
- `warp` stays at 0.1 or under. Why: above it the ramp grows dark blotches, and a critic read one as dirt.
- A fade ends on a line of the picture: the ground under a figure, a horizon, the top of a wall. Why: a colour
  that fades to paper in an empty third was called "a digital fade" that left the sheet soft.

## 5. Compose from the picture

Sizes are in the template and follow the sheet's width (`--w`: 1214 for the tall sheet 1214 x 2048, 1080 for 3:4 at
1080 x 1440). Positions are decided here, in this order.

**a. Place the picture first, by its shape:**

```
What shape does the picture make?
├── wider than tall (a strip, a frieze, a row, a horizon) → BAND: full bleed, edge to edge, 36 to 42% of the sheet's
│        height, across the middle. No box: crop inside the print's own border so its ground runs into the sheet.
├── a tall cut-out                                        → COLUMN: it stands on the bottom edge and runs off it,
│        50 to 58% of the sheet's width, on one side, rising past the headline. Type takes the other column.
├── a scene that fills                                    → FIELD: the whole sheet is the photograph. Type goes on
│        its plainest area: black or the hot colour on a light wall or sky, bone on a dark or burned one.
└── no picture (DIAGRAM)                                  → divide the sheet into bands or columns in the
         proportions of the subject's own numbers; each is a field of the colour falling to near-black
```

A DIAGRAM's fields must be countable on the phone copy, or the sheet reads as one gradient with labels. Neighbouring
fields never share a ramp: alternate where each one's light sits (top, then bottom), or step the colour's
lightness by 0.12 or more from field to field, or let each field's colour rise to a height set by its own number.
Open `out/piece-phone.png` and count the fields. Why: five columns with one shared ramp showed as faint banding
that "vanishes at phone size", and the critic called the whole sheet "too faint to wow".

**The peak.** Name the one thing that proves the fact (the photograph's main shape, the numeral, the diagram's
divisions, a comparison drawn to scale). It is the largest thing on the sheet after the headline, or larger than
the headline, and it reads on the phone copy from arm's length. Nothing else gets more than half its area. Why: a
poster whose to-scale comparison was "the smallest thing on the sheet" was called "an editorial page, not a
poster", though it held the best idea in the round.

A plain band taller than 20% of the sheet's height that holds no picture, no field and no peak is dead: move the
peak into it or crop the sheet's parts closer. Why: judges marked every such band by its pixel range ("200 px of
empty yellow", "a dead middle").

The subject is the first thing a phone shows: 50% of the sheet's width or more, cut by an edge of the sheet or
standing on one. Why: a whole object floating mid-sheet is a catalogue picture, and "small, static, safe" is what
blind judges call it.

**b. Then the headline's form, from the fact in step 1** (never from the last piece you made):

```
What is the fact?
├── a number: a count, a size, a time, a magnification          → NUMERAL: .numeral.grot-x, 38 to 43% of the width,
│                                                                  what it counts in small type beside its top
├── the subject's own name, one word, and the name is the news  → ONE WORD: .oneword.grot-x wall to wall with
│        (a code name, a model, a machine, a ship)                 data-fit (across the free column when a cut-out
│                                                                  takes one side); Anton (.word, add "anton" to
│                                                                  data-fonts) when the name has under six letters
├── a claim of two to four words, or the work's own title of    → WORDS: .words.grot-x capitals, 19.6% of the width
│        up to four words (an album, a book), nine letters a line   (smaller only to keep a word whole on one line)
└── a sentence from the record, five to twelve words            → STATEMENT: .statement, bold grotesk in sentence
         (a caption its maker wrote, a telegram, a first line)     case, 8.2% of the width, flush left, ragged right
```

- Display type takes `.ink-solid`, never `.ink-press`. Why: the letterpress filter turns a 200 px letter to cloud
  and lets a colour field show through it.
- A STATEMENT is quoted, never written: its words come from the record with their source in notes.md. Why: the
  sentence case reads as somebody's voice, so an invented one reads as a slogan.
- A numeral, and any display type the picture overlaps, carries its words in `data-text`
  (`<div class="numeral giant grot-x ink-solid" data-text="726"></div>`; `&#10;` breaks a line). Why: the render
  measures a line box, not the ink, and would call such type off the canvas or on the picture.
- A word that must end exactly on a margin or run wall to wall takes `data-fit="<px>"` (one line): its ink is
  set that wide, starting at the element's left edge.
- One overlap, never two: the cut-out covers up to a third of ONE letter, or the hot numeral is printed over a
  light area of the photograph (`.overprint`). Open the render and read the word aloud: a covered E that reads F
  has changed the fact. Dark type over a dark photograph disappears: never.

**c. The small type's face, from what it says.** Read your small blocks in notes.md:

- Mostly numbers and codes read off a record (a negative number, a frame count, a spec, timings) → `.small.mono`,
  capitals.
- Mostly names, places and dates in words (who made it, where, a caption, a programme) → `.small.text`, grotesk,
  sentence case.

One face for all the small type on a sheet. Why: two small faces read as two designers, and one face on every
sheet whatever it says is the first thing a judge calls a template.

**d. One margin.** `--m` is 5.3% of the width, on all four sides. Cap tops sit on it, every block's outer edge sits
on it, and no block starts nearer to the headline than one margin. Why: a critic measured a headline 15 px from
the top beside a 51 px side margin, and a word that stopped 24 px short of the right edge two other blocks kept.

**e. Where each block goes, read off this picture.** The template's blocks have no position. Render the picture
alone first (`render --step 1`) and mark on it the plain areas: sky, wall, floor, an empty field, the far side of
a cut-out.

1. The headline goes on the largest plain area, on its margin, in the ink that reads on that tone (black on a
   light area, bone on a dark one). It is never printed over the subject's main shape; a cut-out may stand in
   front of it (b's one overlap). Why: dark type over a dark tower disappears on a phone, and a word crossed by a
   structure reads as a different word.
2. Each small block (one size, 2.8% of the width, one to four lines, five blocks at most) hangs from a corner the
   picture leaves plain (`class="hang tl|tr|bl|br"`) or sits beside the thing it names. Bone type on a dark or
   colour field takes `class="small mono ink knock on-dark"`. Never centred, never under 2.4%: the phone copy must
   be readable.
3. A corner with nothing true to say stays empty. Why: a number in every corner is a recipe; an empty corner is
   room.

**f. The second look.** One small true device that rewards a second look and still has a shape on a phone
(8% of the width or more): the whole contact sheet with the frame you enlarged marked in the colour; the same
object again at ×1; a ring round the cars that give a dam its scale. It comes from step 1, not from the ornament
list.

**g. Marks.** At most two, and each has a job you can say in one clause ("rings the cars", "marks where the hooves
leave the ground"). Why: crosshairs, linked rings, dot rows, a scale bar on a perspective photograph and a stray
rule were each named as "ornament with no job". No barcode unless the piece is a real label for a real product.

**h. More than one piece in a job or a session.** Before placing anything, write each piece's row in notes.md:

| Piece | Route | Sheet (paper, photograph, colour, black) | Colour | Headline form | Small face | Japanese |
| --- | --- | --- | --- | --- | --- | --- |

No two rows may match in more than two columns after the first. Where they do, change the choice that the
subject decides least firmly (usually the sheet or the Japanese setting), never the fact. Why: judges looking at
several pieces side by side see the house before the layout; three pieces with one face pairing, one corner
number and one credit line were called one template even while they ranked first.

## 6. Words

Every word is checkable against notes.md. 20 to 45 words on a poster.

| Slot | What goes in it | Never |
| --- | --- | --- |
| Headline | The fact from step 1 | A manifesto ("Design builds worlds") |
| Corner number | A number from the record with its unit: "Frame 03 of 12", "Plate 1 of 120", a negative number | A serial "01" that counts nothing |
| List | Two to four measured things, one a line, with their units | Abstract nouns in a column |
| Beside the device | What it is, in two or three words | A caption that explains the layout |
| Credit | Who made the picture, where, when, and what the subject was called | An invented credit |

- A number goes on the sheet only when the primary record gives it, or two sources agree. Where they disagree,
  leave it out. Why: one wrong count taken from a single encyclopedia page was the only fault a critic called
  "fatal" on an otherwise first-ranked piece.
- Keep the record's own form: a time as 1:40, a negative number as catalogued, a name as it was then.
- Coordinates only when the place is the subject, and never a capital city's as filler.
- Nothing is printed twice. Read every block once more: a street, a date or a name that appears in two blocks is
  cut from one of them (the Japanese line's date is the one exception: it is the second edition's own line). Why:
  judges counted each repeat ("FIFTH AVE is printed twice", "17 August 1959 is printed twice") as carelessness.
- Blocks that sit in a row share one edge: every label in a row of columns starts the same distance inside its
  column, and a credit block starts on a column's edge or the margin, never between. Blocks side by side keep at
  least one margin between them, or they merge into one line on a phone. Why: one label inset 57 px where the
  others sat 15 px in was the first thing a judge measured.

## 7. Japanese, checked

A poster in this style is bilingual: when the lookup below returns the subject's own name in Japan, it goes on,
set as a second title with its own line, so the sheet reads as an edition for two readerships. That is its job,
whatever country the subject is from. A lone word that translates the headline, or a gloss in small type, reads as
decoration: never.

```
node <style>/ja.mjs wiki "<the subject's English Wikipedia title>"
├── prints a title → that is the Japanese title (.jp-title), exactly as printed. Under it one line (.jp-line): the
│                     date from `ja.mjs date YYYY-MM-DD` and the place from `ja.mjs wiki "<place>"`.
├── "none", and the subject is a common thing → its plain noun, confirmed with `ja.mjs word <word>` (the meaning
│                     must be the one you intend), with the same second line
└── "none" both ways → no Japanese on this piece
```

- Never translate a slogan, a headline or a sentence yourself, and never write Japanese that a lookup did not
  return. Why: one wrong particle is visible to every Japanese reader and cannot be checked by anyone else.
- On a stamp, Japanese only when the subject is Japanese.

How it is set comes from the room step 5e found, in Noto Sans JP:

```
Is the plain area left for it a column (taller than wide), and is the title 8 characters or fewer?
├── Yes → VERTICAL (.jp-col): the title at 7 to 9.6% of the width reads down the column, its top on the
│         headline's top or on the margin; beside it, a second column at 2.8% holds the place's name. The date
│         goes in the Latin small type, never down a column. Why: upright Latin digits stacked one a line are
│         hard to read, and a longer title runs into the picture.
└── No  → HORIZONTAL (.hang): the title at 9.6% of the width (down to 6% for a long name that must fit one
          line), and under it the line at 2.8% with the date and the place.
```

## 8. Render, read the checks, look twice

```bash
node <kit>/print.mjs render <dir>          # out/piece.png, out/piece-phone.png, check and PROBLEM lines
```

1. Fix every `PROBLEM` line. Read the `check: type` line: at most 5 sizes, 3 families.
2. Open `out/piece-phone.png`. In three seconds: name the subject, read the headline, find the colour. Then read
   every small block. If a block cannot be read, it is too small or on the wrong tone.
3. Open `out/piece.png` and walk it:
   - the four margins: every block on `--m`, cap tops on the top margin;
   - every word space in the headline is wider than its letter gaps (`.words` sets 0.12em, `.statement` 0.06em;
     "OFF THE" must not read "OFFTHE");
   - no block touches another, the picture's subject or an edge;
   - the photograph has a true black and a paper white; walk a cut-out's whole edge at 100%: no halo and no scrap
     of its old ground (a judge called one left under a violin "a masking error");
   - a subject cut by the sheet's edge loses at least 15% of its length there, and its other end keeps a margin
     of air; a sliver clipped by the edge reads as a mistake;
   - the gradient has no blotch and ends on a line of the picture;
   - read each number against notes.md once more.
4. The blind check: `node <kit>/print.mjs check <dir>/out/piece.png --route neo-swiss`, then a fresh agent ranks
   the lettered images without knowing which is yours and names the three weakest things in each. Fix what it
   names in yours and repeat with a new agent until yours is not last and is not called generated or templated,
   twice running.

## As a stamp

A single label stamp is made here, with this skill's own [references/stamp.md](references/stamp.md) for the object
(teeth, ground, type floors). Sets, finishes and other stamp looks belong to `charles-print-stamps` when it is
installed; where both are loaded, this section decides the label's picture, word and type.

**Its shape comes from the photograph's band, not the other way round:**

```
What shape is the part of the photograph that proves the fact?
├── wider than tall (a machine, a room, a row of people) → landscape label, 900 x 600 on the 1080 x 1350 ground
└── taller than wide (a tower, a figure, a rocket)       → portrait label, 600 x 900
```

- **Three bands inside a 34 px margin** (4% of a landscape label's width: a label is printed nearer its teeth than
  a picture stamp's 5 to 7%): the photograph (TONAL, `mode="mono"`), ONE word wall to wall in the colour
  (`data-fit` to the frame's width, `.grot` weight 900; `font-stretch` 62.5 for a long word, up to 100 for a
  short one), and an info band of two or three cells.
- **The photograph fills its band edge to edge.** Crop it (`plate --mode keep --box`) to the band's exact aspect
  before placing it; never a narrow strip inside a wide window. A retouched or blown sky that prints as bare paper
  takes `white="1" bright="-0.1"`, so the band still reads as a photograph. Why: a strip with flat grey either side
  was the first fault named on a first-ranked stamp.
- **Band heights:** the word takes the height `data-fit` gives it at full width, up to 40% of the label's height (a
  short word such as `X-1` is fit to a narrower measure from the left margin instead); the info band about 17%;
  the photograph the rest, and at least 30%, keeping every face, hand, wing and wheel whole. The word never
  overlaps the photograph: sliced letters read as tears in the picture on a phone.
- **Type you can read on a phone:** cells in mono capitals at 18 px, at most three short lines a cell and three
  cells; the imprint at 15 px; the value as tall as the info band. Cut words before shrinking type. Why: every
  round named the label's small type, at 11, 12 and then 14 px ("about 8 px on a phone", "the 3¢ is hard to
  find").
- **Cells:** a boxed code that is real (a project name, a model number, an address), counts from the record, the
  people who made or ran it. Nothing in two cells twice.
- **The value and the place:** the value is the letter rate of the subject's country in its year, with its source
  in notes.md (`2¢` for a US letter in 1902), never with a leading zero. The issuer line is `POSTAGE`, never a real
  postal authority's name (a design object, not a counterfeit); the subject's city and country go in the imprint,
  so the stamp still says where it is from. Why: "02¢ with a leading zero and no issuing country" was named on a
  stamp that otherwise ranked first.
- Bone paper `#E9E5D8` on a near-black ground, `shadow="none"`. No barcode, no cancellation, no Japanese unless
  the subject is Japanese. Why: a critic put a stamp first of four and still named its barcode and its Japanese
  word as having "no reason to be on an American subject".

# Never

- **Never write a line that fits another subject:** no manifesto, no stacked abstract nouns, no "studio / archive /
  vol." filler. Why: it is the first thing that makes a sheet read as generated.
- **Never add a mark without a job,** and never the stock set (crosshair, rings, globe, barcode) out of habit.
- **Never let an image model draw type, a number or a diagram.** Type is live HTML.
- **Never use a face that is not in the kit's `fonts.json`,** and never a faux-Asian display face.
- **Never copy a reference poster's words, picture or layout,** and never give a reference image to an image model.

# Deliver

`out/piece.png` and `out/piece-phone.png`, the idea in one line, the credit and licence of every picture (from
`pic/sources.json`), `notes.md` with the source of every number, and what the last blind check said.
