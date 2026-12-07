---
name: charles-create-graphics
description: "Makes posters and stamps with live type in one look: botanical, space age, Japanese Swiss, neo-Swiss, sports micrographics, hard tech, soft focus, magazine cover, American dynamism, tech spec, one-hue anime, torn portrait and editorial blocks among others, or two fused; foil on request. Use for a poster in one of these aesthetics, or a stamp. Not for a one-idea brand poster, a logo or a screen."
compatibility: "Node 18+, Google Chrome and the npm package playwright-core (npm install in kit/, or run from a project that has it). python3 with Pillow and NumPy for the looks' picture tools, and uv for the tools that need more than those two (each says so in its first lines). Pictures and fonts are fetched from the network on first use. A look that may use a generated picture needs an image model in the session, or a picture from the person."
---

# Goal

One piece, a poster or a stamp, in ONE look (or a poster of two looks fused, which has its own page), with the
format and any finish decided before a picture is chosen. The steps below only decide. Each decision names the
reference that makes the piece; read those and no others. Why: each look is one decision about picture, palette and
type that took its own study, and a maker who has read three looks averages them.

It makes posters and stamps only. For a logo, a screen or a one-idea brand poster, say in one line that it isn't one
and stop: never offer a version in one of these looks, because pressed into a look it becomes a costume of the look.

`<skill>` is this folder. `<kit>` is `<skill>/kit`, the one renderer every look and format uses
(`<kit>/README.md` lists every command and component). A look's own style files are in `<skill>/style/<look>/`.

# Steps

## 1. Format

```
What object did they ask for?
├── a stamp, postage, a pair, a strip, a block, a sheet, a collectible object  → STAMP
└── anything else                                                              → POSTER
```

- **POSTER:** the look's own reference carries its poster steps. Ask for the size only if they will print it. The
  default sheet is 1214 x 2048, and 3:4 (1080 x 1440) when they name Instagram or a feed, except:
  - A Japanese Swiss, botanical or space age poster is a cover poster: its default sheet is the cover of
    [references/poster.md](references/poster.md), 1080 x 1440, and that page holds its sheet, how large the subject
    is, where headline and picture meet, its type sizes and what its render must show. A botanical poster also has
    its own compose tree and type table at sheet size: [references/botanical-poster.md](references/botanical-poster.md).
  - A fusion is a cover poster too, 1080 x 1440 by default; its steps are in
    [references/fusion.md](references/fusion.md).
  - A sports micrographics, tech spec or bitmap editorial poster's sheet is 1080 x 1350 (4:5), and its steps are
    all in its own reference; it does not use poster.md.
  - The five looks from hard tech to soft focus in step 2's table, halftone poem, night glow, one-hue anime, torn
    portrait and editorial blocks each state their own sheet (1080 x 1440, or the A-series 1240 x 1754 or 1080 x
    1527) and carry all their steps in their own reference; they do not use poster.md.
- **STAMP:** [references/stamp-steps.md](references/stamp-steps.md) makes the object (teeth, sets, grounds), with its
  numbers in [references/stamp.md](references/stamp.md). Step 4's table says which looks make one.

## 2. Look

Match in two passes:

1. **Their words.** A look they name, or describe in the first column's words, is the look, whatever the subject: a
   supergraphics poster of a rocket is supergraphics, never space age. Why: the name is the one thing they were sure of.
2. **The subject,** only when their words named none: the second column, top to bottom. The first row that fits wins.

| They say | Or the subject is | Look | Read |
| --- | --- | --- | --- |
| "botanical", herbarium, an old plate | flowers, plants, fruit, fungi, insects, a garden | Real 16th- to 19th-century plates from open collections, cropped hard, printed as their period would have printed them, true words in the plate's own period face; a stamp, a set or a poster | [botanical.md](references/botanical.md) |
| "space age", NASA | space, the Moon, orbit, rockets, astronauts | NASA's real photographs, one frame in grain on a black sheet or bone paper, one second ink taken from the subject, the record's own numbers set as its press set them | [space-age.md](references/space-age.md) |
| "Japanese Swiss", a red sun, kanji, Kamekura, ink landscape | Japan, a Japanese place or word | Bone paper, black ink and one red sun behind a real monochrome photograph or ink painting, true vertical Japanese, a few checked facts; a poster, a tutorial poster in steps or a stamp pair | [japanese-swiss.md](references/japanese-swiss.md) |
| "micrographics", motion blur and a giant number, a sports data poster | sport, an athlete, a team, a race, match day | A sharp sports photograph on a slow shutter under the scene's one colour, one giant numeral, and small light marks in tight blocks, each drawn from a number of the sport's rules or its venue | [sports-micrographics.md](references/sports-micrographics.md) |
| "hard tech", an X-ray of a machine, a hardware spec sheet, "defence tech" | a robot, an exoskeleton, a drone, a device shown as hardware | The machine itself seen through, white shells on a black sheet with the joints that matter lit in one safety orange, its name fitted to the margins, leaders to mono data | [hard-tech.md](references/hard-tech.md) |
| "American dynamism", "new world", "neo-industrial", "machine age", a job ticket | a shipyard, a factory, a power plant, a works that builds | No picture: a printed drawing-office grid on cream, safety orange or olive-black, one giant piece of type, squared mono rows set like a works' paperwork, one drawing in bars or one line | [american-dynamism.md](references/american-dynamism.md) |
| "magazine cover", a cover, a masthead, "Vogue-style", a fan edit | one person as the star: them, a friend, a band member | A full-bleed black-and-white portrait, one hot colour, a masthead as heavy and narrow as type gets set behind the head, the star's name, cover lines, an issue line and a barcode that scans | [magazine-cover.md](references/magazine-cover.md) |
| "supergraphics", "70s stripes", retro stripes, a racing stripe, a cassette sleeve, op-art lines | none: by their words only | One stripe device (a bend, an echo, an arc) in a flat stepped warm spectrum, running off the sheet as paint runs off a wall, with the faces of 1968 to 1985 | [supergraphics.md](references/supergraphics.md) |
| "soft focus", a blurred photograph as the colour, blurred flowers, dreamy, calm and organic | none: by their words only | One real photograph thrown out of focus until it is the sheet's colour, a fine dot screen and hairline contours taken from it, one frosted glass object, a light grotesk | [soft-focus.md](references/soft-focus.md) |
| "Swiss", "International Style", "brutalist", "grotesk", grainy gradients | a studio or event poster with no other cue, a label stamp | A real monochrome photograph or a grainy gradient, a grotesk headline stating the one fact the picture proves, small type from the record, one hot colour; a poster or a label stamp | [neo-swiss.md](references/neo-swiss.md) |
| "halftone poem", "vintage print", a poem poster, "poetic vintage editorial poster", a big word behind the photo, a photo turned poster with the original in the corner | a short poem, a mood or a season, with a photograph of it in sun | A sunlit colour photograph hazing up into warm ivory paper through soft specks, one giant packed serif word in a bled dot screen of the photograph's own red or green standing behind its subject, two typed couplets, and top right the photograph it was made again from, labelled ORIGINAL | [halftone-poem.md](references/halftone-poem.md) |
| "night glow", "photo manipulation", a dark photo composite, a glowing figure in the dark | a feeling or a line someone would say at night, in the dark: love, loss, patience, keeping going | A night photograph built from several and graded to one dark hue, in which one subject gives off the only light (a figure burned white, a flower on fire, a clock in an eye), glowing past its outline onto what is nearest it, with a few white words in small Helvetica, a fast hand script or a ghost word | [night-glow.md](references/night-glow.md) |
| "tech spec", "blueprint aesthetic", "schematic", a tech poster with a codename and its serial | a piece of technology issued as a product with a code: a vehicle, an engine, a chip, an instrument, a program or protocol, made-up or real | The thing's name stacked giant in a drawn stencil or techno face and its code giant elsewhere in a heavy grotesk, flat panels of one saturated accent crossing each other and the type, dozens of tiny capitals hung on the edges of things among small dot clusters and triangles, and depth behind: a pale ghost on white, a photograph of its world faded into grey, or a glow on near-black | [tech-spec.md](references/tech-spec.md) |
| "bitmap", "1-bit", a dithered or photocopied photo, "a daily poster", a poster-a-day series | a festival, a holiday or a day of the year | One photograph of the theme's most literal sign printed as a grainy photograph in one pale tint's own dark ink, a light screen over its darks, cut by the trim, on cold white paper ruled edge to edge with pale hairlines that run across the picture and through the type, a second picture or layer, one worn headline crossing the picture, a soft light, and small worn notes in the designer's own voice | [bitmap-editorial.md](references/bitmap-editorial.md) |
| "anime poster", "manga poster", "one-hue anime", a one-colour anime or manga print, a fan poster of an anime or manga series | an anime or manga series, or one of its characters | One drawn face of an original character (a manga panel in ink or an anime still) pushed through a hard cut into one hue and a charcoal and cropped hard, its silhouette breaking into the series' name, set in condensed capitals as big as the sheet allows in a face with its own character (a stencil, squared corners, worn edges), on the hue, charcoal grit or grey stock, one grain through every ink | [one-hue-anime.md](references/one-hue-anime.md) |
| "torn portrait", torn paper, ripped, a torn or sliced portrait, a face in strips, a split face, a cut-up portrait | one person's face as the subject of a film, a book, a release or a show | One face, large and close, torn through the eyes and put back wrong (a strip of the same photograph laid back larger, torn bands, a split in two prints, a window or tiles), real torn paper at every tear (a grey core on one edge, a contact shadow under it), and the title in one deep ink laid into the damage | [torn-portrait.md](references/torn-portrait.md) |
| "editorial blocks", "editorial brutalism", a poster tiled into blocks, a photo-grid programme poster, a club or festival poster in black-and-white blocks | an event with a programme of several parts: a club night with a line-up, a film or music festival, a season or series of dates, an exhibition told in several photographs | The sheet tiled edge to edge into hard rectangles: two or more black-and-white photographs of people or things seen close butt blocks of flat black type in one grotesk at the two ends of the scale, on neutral white paper with at most one clean accent ink, and one big move plays across the grid: the name's giant letters changing ink at the photographs' edges, or the name or date run from a photograph over its edge | [editorial-blocks.md](references/editorial-blocks.md) |

Nine pairs sit close. Decide them by what the sheet shows, never by mood:

- **The machine or the works?** The machine itself is hard tech; the yard, plant or firm that builds it, with no
  picture, is American dynamism; a mission with NASA's own photograph is space age.
- **Chrome, glass or grain: a look or a finish?** "Chrome" or "frosted glass" asked for on a subject is a finish
  (step 3) on the look the subject picks. A blurred photograph under glass is soft focus, and a gradient computed
  from two inks is neo-Swiss.
- **Stripes?** Flat stepped stripes running off the sheet are supergraphics; fields of a grainy gradient in the
  proportions of the subject's numbers are neo-Swiss.
- **A word behind a head?** A black-and-white portrait filling the sheet under a masthead, with a cover's furniture,
  is magazine cover; a colour photograph filling only the lower half and dissolving into bare paper, its word printed
  in the photograph's own colour through a dot screen, with only a typed poem and ORIGINAL for small type, is halftone
  poem; a drawn face (a manga panel or an anime still) printed in one hue and a charcoal, its hair or head breaking
  into the series' name in condensed capitals as big as the sheet, with no masthead furniture and no photograph, is
  one-hue anime.
- **A dark photograph in grain: space age or night glow?** One real archive photograph lit by its own world, with
  the record's numbers set as its press set them, is space age; a scene built from several photographs, in which
  one subject is the only light and falls on what is beside it, with small plain white type, is night glow.
- **A machine with its name and specs: hard tech or tech spec?** Hard tech shows one machine seen through, white
  shells on black with the joints that matter lit in one orange and leaders to mono data; tech spec never shows the
  inside: its name and its code are the two biggest things, the name stacked in a drawn face, over flat accent
  panels, a ghost or a glow and dozens of tiny capitals, on white, grey or black, with the machine as an elevation, a
  faded photograph of its world or a render in a cut window.
- **One monochrome photograph and small type: neo-Swiss or bitmap editorial?** A photograph printed as grainy tones
  of one pale tint's own dark ink, with a light dot screen or scanlines over it, under pale hairlines ruled across
  the whole sheet and through the small type, with a worn headline crossing the picture and small notes scattered
  through the fields, is bitmap editorial; a photograph kept in clean continuous tone or a grainy gradient, with one
  hot colour, a clean grotesk headline stating the one fact the picture proves and small type from the record on
  calm ground, is neo-Swiss.
- **One face filling the sheet: magazine cover or torn portrait?** A magazine cover keeps the face whole, one uncut
  full-bleed black-and-white portrait with a heavy masthead set behind the head, cover lines, an issue line and a
  barcode; a torn portrait breaks the face through the eyes, puts the pieces back visibly wrong in torn paper with
  its core and shadow, and lays its one-ink title into the break, with no masthead, issue line or barcode.
- **Black-and-white photographs and a grotesk: neo-Swiss or editorial blocks?** Neo-Swiss sets one real photograph
  by its shape, with air round a grotesk headline stating the one fact it proves; editorial blocks leaves no air: the
  sheet is tiled edge to edge into rectangles, two or more photographs, or one photograph through several blocks,
  butt blocks of type set at the two ends of the scale, and one move (the name's letters, or a giant date) crosses
  the blocks' edges.

If they gave a reference image, read it before the table: the picture's kind (plate, painting, photograph, a
machine seen through, none), the ground (paper, black, a blurred photograph, a printed grid), the headline's face
(serif or grotesk), how many colours besides black and paper, any Japanese type, and the one device that repeats (a
red sun, a giant numeral among small marks, stripes running off the sheet, a masthead behind a head, a barcode,
frosted glass). Name the look those add up to.

```
How many looks fit?
├── One   → that look
├── Two, or they name two styles ("an old master and the space age", "a Japanese print on a Swiss sheet")
│        ├── a POSTER → a fusion. Say both in one line ("a Japanese print on a Swiss sheet") and walk
│        │              references/fusion.md, which finds the one thing the two looks share and builds the
│        │              poster on it. A style with no row above may still have a card in
│        │              references/fusion-looks.md; with neither a row nor a card, the "None" branch applies
│        └── a STAMP  → ask which leads, once. The leader supplies picture and palette; take only type or
│                       ornaments from the other
└── None
    ├── a STAMP, or they handed over finished artwork to frame or finish
    │        → no look: stamp-steps.md alone, with their artwork as the picture
    └── a POSTER → say in one line that they named no look, offer the two rows nearest the subject, and ask
                   what the piece is for and what picture they imagine. Never pick silently, and never fake a
                   look this table does not list.
```

Why a fusion has its own page: each look is one decision about picture, palette and type, and half of two looks is
a pastiche. A fusion takes one whole thing from each and joins them at the one thing they already share (fusion.md,
"The hinge"). "One leads, the other lends its type" gave the leader's poster in the other's letters, which judges
called "the stock museum poster".

## 3. Finish

Only when they ask: foil, holographic, gold, chrome, liquid metal, glass, frosted, prism, embossed. One finish a
piece. The recipes are in [references/finishes.md](references/finishes.md); they are written on a stamp and work
through a poster's shapes too. Its "On which look" says which finish each look takes and through what, and which it
refuses: a soft focus poster's glass is the look's own, and it takes no finish.

## 4. Read, then make

Say in one line where the request went and why ("botanical look, as a se-tenant pair, no finish"). Then read the
pages in your row, all in `references/`, and no others:

| Look | Poster | Stamp |
| --- | --- | --- |
| Botanical | botanical.md, botanical-poster.md, poster.md | botanical.md, stamp-steps.md, stamp.md |
| Space age | space-age.md, poster.md | none yet: offer the poster |
| Japanese Swiss | japanese-swiss.md, poster.md | japanese-swiss.md, stamp-steps.md, stamp.md |
| Sports micrographics | sports-micrographics.md, sports-micrographics-pictures.md | none: offer the poster |
| Neo-Swiss | neo-swiss.md | neo-swiss.md, stamp-steps.md, stamp.md |
| Any of the five from hard tech to soft focus | the look's page and words-sets-checks.md. The look's page sends you to its pictures page at the step that needs one (hard tech, magazine cover, soft focus) | none: offer the poster |
| Two looks | fusion.md, poster.md, and each look's page (or its card in fusion-looks.md) | the leading look's row |
| No look | none: ask (step 2) | stamp-steps.md, stamp.md |
| Halftone poem | halftone-poem.md, which sends you to halftone-poem-pictures.md at step 2, and words-sets-checks.md | none: offer the poster |
| Night glow | night-glow.md, which sends you to night-glow-pictures.md at steps 2, 3 and 5, and words-sets-checks.md | none: offer the poster |
| Tech spec | tech-spec.md, which sends you to tech-spec-pictures.md at step 3, and words-sets-checks.md | none: offer the poster |
| Bitmap editorial | bitmap-editorial.md, which sends you to bitmap-editorial-pictures.md at step 2, and words-sets-checks.md | none: offer the poster |
| One-hue anime | one-hue-anime.md, which sends you to one-hue-anime-pictures.md at step 3, and words-sets-checks.md | none: offer the poster |
| Torn portrait | torn-portrait.md, which sends you to torn-portrait-pictures.md at step 2, and words-sets-checks.md | none: offer the poster |
| Editorial blocks | editorial-blocks.md, which sends you to editorial-blocks-pictures.md at step 4, and words-sets-checks.md | none: offer the poster |

With a finish, add finishes.md to the row: its recipe overrules the look's paper, ink and colour rules for whatever
takes the finish. A hard tech, magazine cover, halftone poem, night glow, tech spec, bitmap editorial, one-hue anime
or torn portrait piece whose picture must be generated adds generated-pictures.md.

Walk them in one of three orders:

- **One page, first step to last:** a neo-Swiss or sports micrographics poster (sports reads its pictures page at
  its step 2), and a stamp with no look (stamp-steps.md, with their artwork as the picture). A poster whose row ends
  in words-sets-checks.md is walked the same way, with that page read in three places: "Whose facts" before the
  look's first step, "Words", "Small type" and "A set" when the look's page sets type, and "Render and check" and
  "Deliver" last. The look's page reads its pictures page at the step that names it.
- **The look, then the format, then the look:** every other poster in one look, and every stamp in a look.
  1. The look's page: the subject, the picture and its preparation.
  2. The format's page: for a poster, poster.md's sheet, peak, presence and meeting, with the look's poster steps
     deciding how; for a stamp, stamp-steps.md's form, issue, shape and ground, then the composition (the look's
     tree says what to keep of the picture; stamp-steps.md places it and hangs the type).
  3. The look's page again: its colours, type and words, at the format's sizes.
  4. Render, then the format's checks: poster.md's, or stamp-steps.md's render, finish and checks.

  A botanical poster takes its colours with the plate in 1, and botanical-poster.md stands in for botanical.md's
  compose step and type table in 2 and 3.
- **Two looks fused:** fusion.md's steps in order, reading each look only for its own part: the look that gives
  the hero picture for finding and preparing it, the other for the sheet, type and marks. Then render, poster.md's
  checks and fusion.md's tests.

Carry into those pages what steps 1 to 3 settled: the subject, the format, the finish, every word the person gave, and
any reference image.

# Never

- **Never read a second look's reference "for ideas".** One look a piece; the other look's rules pull the piece
  toward an average of the two. A fusion is the one piece that reads two, each for its own part (fusion.md).
- **Never fake a look the table does not list** from its name alone. A look here is a studied decision about
  pictures and type; a guessed one is a costume.
- **Never copy a reference piece's words, picture or layout,** and never give a reference image to an image model.
  The kit's study set (`print.mjs refs`) is there to measure against.
- **Never pass off a generated picture as a real one, and never generate one where a real one or the person's own
  exists.** Nine looks may use a generated picture, each only as its pictures page allows: sports micrographics'
  photograph, hard tech's machine, a magazine cover's portrait, a halftone poem's two photographs, night glow's
  ground, second scene and subject, tech spec's line drawing or render, bitmap editorial's photograph, one-hue
  anime's drawing of an original character, and torn portrait's photograph of an invented person. Say so in the line
  that delivers the piece.

# Deliver

The one line saying where the request went, then everything the look's reference (and stamp-steps.md, for a
stamp, or words-sets-checks.md, for a poster whose row names it) lists under its own Deliver.
