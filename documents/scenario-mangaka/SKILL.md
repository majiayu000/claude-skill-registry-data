---
name: scenario-mangaka
description: "Use when a comic must read and look like manga, made with Scenario: a manga one-shot or chapter, right-to-left pages and spreads, screentone, speed lines and focus lines, Japanese or localized lettering and sound effects, a 4-koma strip, a shonen, shojo, seinen, josei, sports, horror or gag look, or a full-color manga. Keywords: manga, mangaka, video to manga, right to left, RTL, screentone, halftone, speed lines, 4-koma, yonkoma, one-shot, manga SFX, vertical text."
license: MIT
---

# Scenario Mangaka

## Overview

The parent's defaults make a Western comic: left-to-right pages, caption rectangles, any gray. Manga
reads right to left, uses dot tone and effect lines, and has its own slop: mirrored layouts, speed
lines on the wrong side, invented katakana. This skill is the manga layer over
`scenario-comic-creator`: run every phase, gate and script there, and add the decisions below. It
replaces no parent rule. Lettering goes through `scenario-text-overlay`, connection through the
`scenario` skill. If a sibling skill named here is missing from your available skills, load it with
`skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap. Without the parent, start no paid work past the budget or page count the task states.

Directions describe traits and conventions, never an artist, studio or title. The parent formula's
two named influences become two named traditions ("printed weekly boys' action manga").

## Quick reference

| Phase        | Manga adds                                                       |
| ------------ | ---------------------------------------------------------------- |
| 1. Brief     | RTL, a sub-genre card, tone or color, the lettering and SFX plan |
| 2. Story     | Four acts, page turns by page parity, decompression, ma          |
| 3. Direction | The card, a tone plan, one hair value per character              |
| 4. Style     | The layout clause in every direction; reject a wrong P1          |
| 5. Cast      | Turnaround, height in heads, expression symbols, outfit states   |
| 6. Pages     | Panels by position, gutters, effect lines and SFX per panel      |
| 7. Review    | `cells.py detect --rtl`, an RTL cold read, the manga checks      |
| 8. Fix       | Masked edits for lines and SFX; a page redraw for a wrong layout |
| 9. Deliver   | Page sides, spreads split right half first, `--rtl` PDF and CBZ  |

- Sub-genre cards: [style-cards.md](references/style-cards.md).
- Balloons, vertical Japanese, localization, SFX:
  [lettering-and-sfx.md](references/lettering-and-sfx.md).
- Four-panel strips: [four-koma.md](references/four-koma.md).
- Page sides, spreads, PDF and reader files: [rtl-presentation.md](references/rtl-presentation.md).

## Right to left

- **Pages.** The spine is on the right; page 1 is a left-hand page. A spread pairs an even right
  page with the next odd left page (2 and 3), the right page first.
- **Panels.** Top right first, each tier right to left, then down: a reversed Z. A tall right panel
  reads before the stack beside it.
- **Gutters.** Wider between tiers than inside a tier. No gutters cross in a plus: every junction is
  a T.
- **Balloons.** The top-right balloon reads first; stage the first speaker on the right.
- **Motion.** Moving left reads as forward; a blocker faces right. A figure moving left shows its
  left side, so its right hand is the far one. In one six-page test handedness failed on most pages
  even with near and far wording: keep handed props (a taped wrist) only where the story needs them.
- **Say it by position.** In the same test, prompts that named each panel's place and the first
  balloon's corner got layout and balloon order right on every proof:

```
Manga page, read right to left. Top tier: P1 at the top right, wide; P2 at the top left.
Middle tier: P3, full width. Bottom tier: P4 at the bottom right, P5 at the bottom left, the
last panel. Gutters between tiers twice as wide as gutters between panels in a tier. In each
panel the first balloon sits at the top right, the first speaker on the right.
```

- **Never mirror finished art.** Flipping swaps handedness, scars, hair parts, closures and signs. A
  left-to-right edition is a new layout from the script.

## Pages: pacing, tone, effect lines

- **Decompress.** A key beat takes three panels (before, the moment, after); a reveal, a page.
- **Ma, the pause.** Two or three wordless panels at one framing, one detail changing.
- **Frames.** Diagonal gutters for action only; borderless panels for memory and feeling; bleed
  panels off the trim, lettering inside the safe margin. An impact frame: one large panel, focus
  lines, the biggest SFX, the figure breaking the border. A figure across a border merges cells in
  `cells.py detect`: write those boxes by hand.
- **Tone** (black and white; full color takes its card). Every middle value is a visible dot screen:
  flat dots in two or three densities, gradient dots for skies and light, solid black for hair and
  night, the lit side white. Each lead's hair gets its own value (black, toned, white).
- **Gray mush.** Convert smooth gray to dots once at print size, as manga software does at export:
  `magick p03.png -colorspace Gray -ordered-dither h6x6a p03-tone.png`, always to a new file named
  for the page. It is the parent's one logged print pass: never chained, never over dots already
  drawn (moire). A page that mixes both repairs only its gray areas
  ([manga-checks.md](references/manga-checks.md)). Without ImageMagick, ship the gray and log the
  gap: error-diffusion dithering reads as speckle, not tone.
- **Speed lines** run parallel to the motion and trail the mover. On the background: the camera
  follows a sharp figure. On the figure: the camera stays still.
- **Focus lines** converge on the subject and never cross the face.
- Write each effect in screen terms: "horizontal speed lines trailing right of the rider, who moves
  right to left".

## Story and cast

- **One-shot**: ki-sho-ten-ketsu, four acts: introduction, development, twist (a new angle, not
  always a fight), conclusion. Twelve pages: 1-2, 3-6, 7-10, 11-12.
- **Opening.** A title page alone on page 1, or a two- or three-page cold open, then the title.
- **Turns.** The hook sits in the last panel (bottom left) of an odd page, the reveal on the next
  even page, never on its setup's spread. Double-page spreads start on an even page. A one-shot's
  last page echoes its first; a serial chapter ends on a hook.
- **Sheets** follow the parent's layout (front, back, a side view only for a character who is not
  simple, a larger close-up on the right), and add height in heads (6 to 7 for teen leads, 7.5 to 8
  for realistic adults, 2 to 3 for chibi), the genre's expression symbols (sweat drop, cross vein,
  blush hatching, blank eyes), one row per outfit state, and a chibi only when the genre uses one.
- **A real person** is redesigned in the style card's face rules (eye shape, nose, head count) from
  the photo's signature traits, with the photo left out of the request (Photos as identity in
  `scenario-comic-creator`). A gag or 4-koma card turns them into dot eyes and a three-head body.
- **SFX** go in the script: the exact word, its meaning, its place on the motion.

## Manga checks

Run the parent's cell inspection with the additions in
[manga-checks.md](references/manga-checks.md): the parent class each manga defect files under
(`cells.py check` accepts no other), four lines for the inspector instruction, the page-level
defects and their fixes. Tell the cold reader the book reads right to left.

## Worked example: a 12-page black-and-white one-shot

1. The user: "12-page manga one-shot in English, black and white: a bicycle courier races a rival
   downhill to deliver a lunch box before noon." The brief adds RTL, the sports card, dot tone,
   English balloons and Japanese SFX glossed in English.
2. Story: ki 1-2, sho 3-6, ten 7-10, ketsu 11-12. Hooks at the bottom left of pages 3, 5 and 7; the
   overtaking is the spread on 8 and 9. Page 11 opens on two silent panels of the box, steaming.
   Each SFX is scripted with its meaning: キキーッ, brakes squealing.
3. Direction: low sun at screen right, tone falling left. Hero's hair black, rival's white.
4. Style round: three cards on the densest page, each with the layout clause, plus a stock twin.
5. Cast: turnarounds at 6.5 heads, a bicycle prop sheet with thumbs under the grips.
6. The lettering test breaks two balloons, so overlay: empty wide ovals and drawn SFX in the art,
   English in right-to-left order with `scenario-text-overlay`, each SFX glossed beside it.
7. Review: `cells.py detect --rtl`, hand-written boxes on the spread where the rider breaks the
   frame. Speed lines ahead of the rival and one garbled SFX each get a masked edit naming the
   direction or the exact katakana.
8. Delivery: in print, page 8 is the spread's right half and page 9 its left. The screen PDF keeps
   the spread whole; `build_book.py build --rtl` flags both PDFs and `export --cbz --rtl` writes the
   reader file. The printer binds on the right.

## Common mistakes

- "Manga style" as the whole direction: it returns a stock glossy page. Use a card.
- "Right to left" without panel positions.
- Speed lines on still panels: they mark motion only.
- Katakana as decoration: every glyph is a scripted word.
- Sweat drops, veins and sparkles on every page: symbols are a genre choice.
- A spread on an odd page, or split left half first.
- Trusting `cells.py` order on a two-strip 4-koma page ([four-koma.md](references/four-koma.md)).
