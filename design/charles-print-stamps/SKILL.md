---
name: charles-print-stamps
description: "Makes postage stamps as printed objects: a single, a se-tenant pair, strip, block of four or cluster on a flat ground, with real perforations and live type. Adds finishes through the artwork's own shapes: holographic or metal foil, chrome, frosted glass, prism, blind emboss. Use for \"make a stamp\", \"stamp set\", \"foil stamp\". Looks come from charles-print-botanical and its siblings."
compatibility: "Node 18+, Google Chrome, and the npm package playwright-core (npm install in kit/, or run from a project that has it). Fonts, pictures and study references are fetched from the network on first use."
---

# Goal

A stamp someone would believe was issued: an idea about its subject, one picture cropped to carry that idea, a few
true words in small type, and paper with teeth, on an empty ground. It is judged on a phone, beside the best stamp
designers' work, and it must not be the weakest thing in the row.

The kit is in `kit/` next to this file (`<kit>` below); `kit/README.md` lists every command and component.
[references/stamp.md](references/stamp.md) holds the object's numbers: read it before step 3.
[references/finishes.md](references/finishes.md) is for step 6.

# Steps

## 1. Decide what the stamp says

Write three one-line ideas before touching a file, each in this shape: *what is true of the subject* + *how the crop
or the set shows it*. Pick the one that could only be this subject.

- "The same anemone from four sides: a block of four titled Front, Turning, Side, Back."
- "Six flowers that are all open in the first week of June: one bouquet, the ground in the poppy's red."

Why: a frame is the only tool a stamp has that a poster does not. A picture with teeth round it and a slogan under it
is a mockup; a crop that means something, named by the words, is a design. If you cannot say the idea in one line,
you do not have one yet.

## 2. Take the look from a style

```
Did the request name a look, or does the subject imply one?
├── botanical plates, flowers, fungi, insects      → charles-print-botanical
├── old-master painting, museum, portrait          → charles-print-classical
├── space, orbit, retro-future                     → charles-print-space-age
├── Japan, a red sun, vertical Japanese            → charles-print-japanese-swiss
├── grotesk type, gradients, labels, brutalist     → charles-print-neo-swiss
└── none of these, or they handed you finished artwork → stay here: step 3 with their artwork as the picture
```

If the style skill is installed, load it and take the picture, the palette, the faces and the ornaments from it; this
skill then decides only the object and the finish. Order: the style's steps for the subject and the picture come
first (you cannot choose a form or a shape before you have seen the picture), then steps 3 to 7 here, with the
style's own tables for colour, type and words. If it is not installed, say so in one line with its install
command (`npx skills add LemonFace0309/charles-skills --skill <name>`) and carry on with what the request gives you.
Why: a style is a decision about pictures and type that took its own study; guessing it from a name produces pastiche.

## 3. Choose the form, the issue, the shape and the ground

Walk four trees in [references/stamp.md](references/stamp.md), in this order:

1. "Forms and sizes": the form (single, pair, strip, block or cluster, each with a condition; a set that means
   nothing is one stamp).
2. "The issue": how this stamp was printed (ENGRAVED, PLATE, GRAVURE, DIECUT, FOIL), read off the picture you kept.
   The issue decides the face, the frame, the value's form, the paper and the edge; take them all from its table
   and nothing from habit. In a job of several pieces, no two share an issue unless they are cells of one set.
   Why: judges failed three rounds of otherwise first-ranked stamps as "templated" because every stamp carried the
   same serif, raised ¢, POSTAGE, keyline, imprint line and perforation.
3. "Forms and sizes" again for a single stamp's shape, which follows the silhouette of the subject you keep.
4. "Ground and shadow" (or the issue's own ground): one flat colour drawn from the picture; a single bone stamp
   never sits on bone. In a job, no two pieces share a ground.

Then start the piece: `node <kit>/print.mjs new <dir> --format stamp --issue <issue> --shape <shape>`
(`--format stamp-foil` for FOIL; `pair|strip|block` for a set; `--shape` only for a single stamp). `new` never
overwrites a piece and keeps a `pic/` folder that is already there; candidates go in `work/`.

## 4. Compose from the picture

The template is a box of parts, not a layout. Every position comes from this picture, in this order:

1. **Place the picture, large.** `print.mjs grid <picture>` gives a labelled grid; `data-focus`, `data-zoom` and
   `data-at` put a point of the picture at a point of its box. Render and read `covers N% of its frame`: 55 to 70%,
   and a lone bloom or creature at least 55% of the frame's width. Why: at 34% a blind judge called a fine plate
   "safe" and found dead paper beside it; the same plate at 54% leads its row.
2. **Decide every edge** (the reference's "Edges"): each edge clears the art by 5% of the frame's width or cuts
   through its mass.
   The render names every clipped tip and how far to move; fix them all before any type exists.
3. **Hang the type where the picture leaves paper** (the reference's "Where the type goes"): read `bare paper at
   the frame's corners` from the render and give the title, the value and each list a corner (`class="hang tl"`,
   `tr`, `bl`, `br`, `tc`, `bc`). Never keep the template's corners because they were there.
4. **Fill the parts the issue carries, and no others, from the "Words" table.** The issue's row lists them (an
   ENGRAVED stamp: the name, the Latin, one credit and the value's tablet; a PLATE stamp: title, value and issuer,
   a list, the Latin, the imprint). A set's cell carries three and its credit. Every word is checkable against the
   picture or its source record; never a line that would fit another stamp. At most three marks, each with a job (a
   dash marker opening a list, a cancellation proving use). Why: the same five blocks on every stamp were what judges
   named as the template; small true detail reads as lush only where the issue would print it.
5. **On a single stamp in ink, make one move a tidy template would not,** chosen from what this picture offers.
   (A set already has its move: the picture across the gutters or the lead stamp. A foil stamp has its material,
   and its subject stays whole.)

```
What does the picture offer?
├── one bloom or creature with fine detail → CLOSE: crop until it is 55 to 90% of the frame's width; the frame
│                                            cuts through its body where it must, never through a tip
├── a whole subject that covers 55% of its frame, with a clean outline
│                                           → OPEN: delete the keyline; the art prints straight on the paper with
│                                            no box round it, standing on the bottom margin or ending in air
├── a tall subject with paper beside it     → TURNED: the title in tracked capitals reading up that side
│                                            (`class="turn"`), 26 to 34 px, the height of the subject
├── a plate with a second view of the subject (its back, its seed, its bud)
│                                           → CLUSTER: a second stamp 40% of the first one's width overlapping a
│                                            corner, showing that view
└── none of these                           → CLOSE
```

   Why: in two rounds, blind judges put the one reference "that takes a designer's risk" above tidier work, and
   said of ours "a safe layout keeps it from first". One move, never two: two is a collage.
6. **Name the peak:** the one thing a phone shows first (the reference's "One peak").

## 5. Render, read the checks, look twice

```bash
node <kit>/print.mjs render <dir>          # out/piece.png (2160 x 2700), out/piece-phone.png, check lines
```

1. Fix every `PROBLEM` line: clipped tips, near-misses, type on the picture, a scan's margin along a picture's
   edge, a faded or undated postmark, small type, size. Read the `check:` lines against "What the render must show"
   in the reference. In a job of several pieces, run `node <kit>/print.mjs house <dir> <dir> ...` once all are
   rendered and give a new issue to any piece it pairs.
2. Open `out/piece.png` and walk every frame edge at full size: no sliver of a neighbouring subject, no scan residue
   (a signature ghost, a plate mark, a fold line, a cast shadow), no type touching art. `print.mjs erase` paints a
   region of a prepared picture back to paper.
3. Open `out/piece-phone.png`. In three seconds it must read as a stamp (teeth), say its title, and show its one
   peak. If the picture is a tangle at this size, crop tighter.
4. Run the blind check (step 7) before calling it done.

## 6. The finish, only if asked

```
What should carry the material?
├── "foil stamp", "holographic", "gold": the picture itself in foil
│     → the FOIL issue (`new --format stamp-foil`): a LINE picture (an engraving, a woodcut, a drawing in ink) on a
│       dark panel; the picture, the title and the value carry data-finish="foil"
├── "foil lettering", a quiet luxury touch
│     → the title, the value and the keyline in foil; the picture stays in ink. On bone paper use palette "gold" or
│       "copper"; holographic foil needs a dark panel to show
├── "chrome", "liquid metal" → heavy shapes only: a compressed black word or numerals at least 60 px tall
├── "glass", "frosted"       → one plain rectangle laid over half the picture
├── "prism"                  → one narrow band across the picture
└── "embossed"               → the value, a seal or the keyline as a blind emboss
```

One finish a stamp. Recipes and proven settings are in [references/finishes.md](references/finishes.md). Why one:
a finish is a material, and two materials on a 3 cm object cancel each other.

## 7. The blind check

```bash
node <kit>/print.mjs check <dir>/out/piece.png --route <style>     # a folder of lettered images, yours among references
```

Give a fresh agent only that folder (never the key file it prints, never which image is yours) and ask it to rank
all of them for craft, to name the three weakest things in each with their exact place, and to say which look
generated or templated. Fix what it names in yours, then use a new agent: one that has seen an earlier version is no
longer blind. Stop when yours is not ranked last and is not called generated or templated, twice in a row. If no
agent is available, do the same comparison yourself on `sheet.jpg` and say in your delivery that it was not blind.

# Never

- **Never let an image model draw type, values or perforations.** Type is live HTML; teeth come from `<print-stamp>`.
  Why: model lettering wobbles at 8 px, and that wobble is the tell.
- **Never put a real postal authority's name, emblem or current design on a stamp.** Use `POSTAGE` or an invented
  issuer. It is a design object, not a counterfeit.
- **Never copy a reference stamp's words, picture or layout,** and never give a reference image to an image model.
  They are there to measure against.
- **Never use pure black or pure white.** Ink is `var(--ink)`; paper is bone.

# Deliver

`out/piece.png`, `out/piece-phone.png`, the idea in one line, the credit for every picture (from `pic/sources.json`), and
what the last blind check said. With `render --steps`, also the six step images for a tutorial.
