---
name: charles-print-design
description: "Routes a request for a print-style poster or stamp to the skill that makes it: picks the look (botanical plates, Japanese Swiss, neo-Swiss), the format (poster, stamp, stamp set) and any finish (foil, chrome, glass, prism), then hands off. Use when someone wants a poster or stamp that looks printed and the style is unclear. Witty brand posters are charles-create-posters."
compatibility: "Nothing itself. The skills it hands off to need Node 18+, Google Chrome and the npm package playwright-core."
---

# Goal

Send each request to the one skill that owns its look, with the format and finish already decided, so the maker
starts on the right picture instead of averaging styles. This skill makes nothing itself.

# Steps

## 1. Is it this family?

```
What do they want?
├── A poster for a company or product built on ONE clever picture idea, almost no type   → charles-create-posters
├── A landing page's first screen, a hero image for a site                               → charles-hero-mockups
├── A poster or stamp that looks printed: old plates or paintings, grain, small technical type, perforations
│                                                                                          → continue
└── Anything on a screen (app, dashboard, UI)                                              → not this family: say so
```

## 2. Format

- **Stamp** when they say stamp, postage, pair, strip, block, sheet, or want a collectible object.
- **Poster** otherwise. Ask for the size only if they will print it; the default sheet is 1214 x 2048, and 3:4
  (1080 x 1440) when they name Instagram or a feed.

## 3. Look

Match their words and their subject, top to bottom. The first row that fits wins.

| They say, or the subject is | Look | Skill |
| --- | --- | --- |
| flowers, plants, fruit, fungi, insects, herbarium, garden, "botanical" | Real 16th- to 19th-century plates from open collections, cropped hard, printed as their period would have printed them, true words in the plate's own period face; a stamp, a set or a poster | `charles-print-botanical` |
| Japan, a red sun, Japanese words, kanji, Kamekura, ink landscape, "Japanese Swiss" | Bone paper, black ink and one red sun behind a real monochrome photograph or ink painting, true vertical Japanese, a few checked facts; a poster, a tutorial poster in steps or a stamp pair | `charles-print-japanese-swiss` |
| "Swiss", "International Style", "brutalist", "grotesk", grainy gradients, a studio or event poster, a label stamp | A real monochrome photograph or a grainy gradient, a grotesk headline stating the one fact the picture proves, small type from the record, one hot colour; a poster or a label stamp | `charles-print-neo-swiss` |

If they gave a reference image, read it for six signals before the table: the picture's kind (plate, painting,
photograph, none), the ground, serif or grotesk headline, how many colours besides black and paper, any Japanese
type, which ornaments (globe, crosshair, barcode, cancellation). Name the look those add up to.

```
How many rows fit?
├── One        → that skill
├── Two        → say both in one line each ("botanical plate on a neo-Swiss grid") and ask which leads. Ask once.
│                 The leader supplies picture and palette; take only type or ornaments from the other.
└── None       → say in one line that no look here makes it, name the nearest, and ask what the piece is for and
                 what picture they imagine. Never pick silently, and never fake a look this table does not list.
```

Why ask instead of blending: each look is one decision about picture, palette and type. Half of two looks is a
pastiche, and pastiche is what these skills exist to avoid.

## 4. Finish

Only when they ask: foil, holographic, gold, chrome, liquid metal, glass, frosted, prism, embossed. Finishes live in
`charles-print-stamps` and work on posters too. One finish a piece.

## 5. Hand off

Load the look's skill. For a stamp or a finish, load `charles-print-stamps` as well: it owns the object (teeth, sets,
grounds) and the finish; the look's skill owns picture, palette, type and words. With both loaded, walk them in
this order: the look's steps for subject, picture and its preparation; then the stamp skill's form, issue, shape
and ground; then compose (the look's tree says what to keep of the picture, the stamp skill's steps place it and hang
the type); then the look's colours, type and words; then the stamp skill's render, finish and checks. Where a
finish is asked for, its recipe overrules the look's paper, ink and colour rules for whatever takes the finish.
Pass on, in one short brief: the subject, the format, the finish, every word the person gave, and any reference
image.

If a skill is not installed, say which and give its line:

```bash
npx skills add LemonFace0309/charles-skills --skill charles-print-botanical
```

# Deliver

One line saying where the request went and why ("botanical look, as a se-tenant pair, no finish"), then the
hand-off. Nothing else.
