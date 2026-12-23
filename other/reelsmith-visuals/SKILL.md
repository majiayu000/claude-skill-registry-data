---
name: reelsmith-visuals
description: Choose and place data visuals (counters, charts, comparisons, timelines, maps) in a Reelsmith reel. Use when a script has numbers, steps, dates, rankings or before-and-after changes, or when the user asks what to show on screen.
---

# reelsmith-visuals

Part of the `reelsmith` skill (step 6, beat map). Read `reelsmith/references/visual-beats.md` first.

## Finding the moments

Run `find_visual_moments` after `analyze` or `story`. It finds steps, years, before-and-after
changes, comparisons, percentages and places in the transcript. Use a suggestion only when:

- the numbers are spoken in the clip (the visual takes them from the words, never from you), and
- it shows something the face can't: a scale, a change, an order.

Two or three strong visuals beat six weak ones.

## Turning an abstract idea into a picture

Pick the closest template `list_assets` offers; if none fits, keep the face and a featured word.

| Idea in the script      | What tends to read                                       |
| ----------------------- | -------------------------------------------------------- |
| "From X to Y", growth   | A before-and-after or a counter rising to the new number |
| "Better than", rankings | A ranked comparison with the winner last                 |
| A price or a cost       | A counter in the creator's currency                      |
| Steps, a process        | Numbered steps, one per beat                             |
| A date, history         | A timeline with "now" marked                             |
| Where something happens | A map with the place lit                                 |
| "Tiny next to huge"     | A size comparison                                        |
| "Works with everything" | A row of plain shapes lighting one by one, never logos   |

## Where the board sits

`layout` is chosen per visual; the style guide has the rules. Two more besides full-screen, lower-plate
and split: `face-circle` puts the board on the top of the frame and the speaker in a circle at the
bottom (9:16 and 4:5; captions sit between), and `top-card` puts a rounded card in the top third
while the speaker stays full-frame. If the card would cover the face it drops to lower-plate, then
split, on its own (`VISUAL_LAYOUT_FALLBACK`). With no face track the circle shows the upper middle
of the frame (`FACE_CIRCLE_FACE_UNKNOWN`); on canvases other than 9:16 and 4:5 it draws full-screen
(`FACE_CIRCLE_CANVAS_FALLBACK`), and with captions too high for the strip under the board (a
translation line, a bigger caption size or a smaller `bottomY`) it draws full-screen and plan_edit
warns `FACE_CIRCLE_FALLBACK`; in both fallback cases it counts as full-screen in the talking-head limits.

## Boards that build up

A comparison, ranking or table can fill in as it is spoken instead of showing everything at once.
Add `data.actions` to the visual (`versus`, `comparison-bars`, `short-list`, `steps-list` and
`build-up-table` take them): one action per spoken value, firing on `atWord`, in word order, at
most 12. The full rules (what each `do` does, targets, timing) are in the style guide, section
"Boards that build up".

```json
{
  "template": "versus",
  "anchor": { "startWord": 0, "endWord": 19 },
  "layout": "full-screen",
  "data": {
    "title": "Rent or buy? (5 years)",
    "left": { "label": "Rent", "value": "₹18 L" },
    "right": { "label": "Buy", "value": "₹25 L" },
    "actions": [
      { "atWord": 8, "do": "reveal", "target": "left" },
      { "atWord": 12, "do": "reveal", "target": "right" },
      { "atWord": 17, "do": "win", "target": "left" },
      { "atWord": 19, "do": "pill", "text": "Renting cheaper by ₹7 L" }
    ]
  }
}
```

`atWord` is the word's index in the transcript; the values come from what the speaker says.

## Pictures on a word: glyphs

`key-word` takes an optional `glyph`, drawn above the word in the accent colour (dark text on a white stage). Use one when the
word names a thing a small picture makes instant (money, a rocket, a warning), not on every beat.

- `"icon:<lucide-name>"`: never guess the name. Call `find_icon` with plain words (English or
  common Hinglish like `paisa`); it returns up to 6 `icon:<name>` with tags and up to 3
  `emoji:<char>`. An unknown icon is an error that lists the 3 closest names.
- `"emoji:<emoji>"` (or hex, `emoji:1f525`): only the 124 emoji in the emoji pack. Install it
  first with `install_assets { "ids": ["emoji:noto"] }`; a missing file at render is a warning
  with that hint.

## Pictures on list items

`versus` (left and right `image`), `comparison-bars` (item `image`) and `short-list` (an item may be
`{ "text": "...", "image": "..." }` instead of a string) take a small picture per item. An `image` is:

- an absolute `.png`, `.jpg` or `.webp` path on this computer: the user's own file, or one `get_broll`
  saved. A PNG with a transparent background reads best.
- `"icon:<name>"` (call `find_icon`; never guess the name) or `"emoji:<emoji>"`.

A file is drawn whole inside its box, never stretched or cropped; a photo without transparency shows as
a plain rectangle. If the frame has no room (a split, long labels, many rows) the pictures are left
out and the visual is laid out as without them: `plan_edit` warns `PICTURES_DROPPED`. Use
`full-screen`, or fewer or shorter items, to keep them. Usually give every item a picture, or none.

## Scenes: a small diagram that builds as it is spoken

Use `scene` (`full-screen` or `split`) when an idea is a relationship you can draw with a few
things: "you pay, the app takes a cut, you get the rest". One idea per scene; 1 to 6 pieces,
arrows and lines included (more is `TOO_DENSE`). For two or three strong beats it beats a chart.

```json
{
  "template": "scene",
  "anchor": { "startWord": 0, "endWord": 12 },
  "layout": "full-screen",
  "data": {
    "pieces": [
      { "id": "me", "kind": "icon", "value": "user", "place": "left" },
      { "id": "money", "kind": "icon", "value": "indian-rupee", "place": "right", "atWord": 6 },
      { "kind": "arrow", "from": "me", "to": "money", "atWord": 6 },
      {
        "kind": "number",
        "value": "₹4.5L",
        "place": { "nextTo": "money", "side": "below" },
        "atWord": 9
      }
    ]
  }
}
```

- **Pieces.** `kind` is `icon`, `emoji`, `text`, `number`, `arrow` or `line`. `value` is the icon name
  (`find_icon`; the `icon:` prefix is optional), the emoji, or the label; a `number` is at most 12
  characters and contains a digit. `id` (lowercase letters, digits and `-`, at most 16 characters)
  names a piece so others can sit next to it or connect to it.
- **Cells.** `place` is one of the 9 cells of a 3 by 3 grid: `top-left`, `top`, `top-right`, `left`,
  `center`, `right`, `bottom-left`, `bottom`, `bottom-right`. Or `{ "nextTo": "<id>", "side": ... }`,
  one cell `left`, `right` (the default), `above` or `below` that piece. Two pieces on one cell is
  `PIECES_OVERLAP`; running off the grid is `PIECE_OFF_GRID`; a loop of `nextTo` is `PIECE_PLACE_CYCLE`.
- **Arrows and lines** take `from` and `to` (piece ids) and no `place`. They draw on, start no
  earlier than the later of their two ends, and stay clear of every other piece
  (`PIECE_ON_CONNECTOR_PATH` if a piece sits in the way). If the two pieces are too close the
  connector is not drawn and `CONNECTOR_TOO_SHORT` warns: leave a cell between them, or go diagonal.
- **Timing.** `atWord` is the transcript word index a piece appears on, like `startWord` (it must be
  inside the visual's anchor, else `PIECE_OUTSIDE_ANCHOR`); without it the piece shows with the visual. The newest piece is in the
  accent. Default entrances: `pop` for icon and emoji, `fade` for text, `count-up` for a number,
  `draw-on` for an arrow or line; `entrance` overrides.
- **Labels.** One or two short words. On 9:16 a word of up to 5 letters; up to 12 when the cell beside
  it on its row is empty and no arrow or line runs through it. Write numbers short (`₹4.5L`, `25k`).
- Other codes: `PIECE_ID_DUPLICATE`, `PIECE_TARGET_UNKNOWN` (a `nextTo`, `from` or `to` names no piece),
  `PIECE_VALUE_INVALID`, `PIECE_PLACE_MISSING`, `PIECE_ENDS_MISSING`, `PIECE_FIELD_NOT_ALLOWED`,
  `TEXT_TOO_LONG` (a label longer than its cell allows).

## Entrances

Every visual takes an optional `data.entrance`: `fade`, `rise`, `pop`, `bounce`, `slide-up`,
`slide-left`, `draw-on`, `count-up`, `type`. Leave it out and the style's motion family
(`style.slots.motion.family`) applies, else a gentle rise. An unknown name is `SLOT_INVALID` at
`data.entrance`.

- `pop`: a small thing that should feel punchy (a key word, a badge). `bounce`: playful only.
- `slide-up`: a calm board or card that arrives with the line. `slide-left`: a next item or step.
- `draw-on`: lines and paths (line charts, timelines, routes). `count-up`: a number that rises.
- `type`: words that should appear as if typed (a quote, a search).
- Overshoot exists only in `pop` and `bounce`; use one entrance style for the whole reel and
  change it only when a beat calls for it.
- Never on `layout: "split"`: a split always cuts in hard, and the plan warns
  `ENTRANCE_ON_SPLIT`.

## Quoting a real web page

When the speaker cites a real article, study or post and its exact wording matters, use
`source-card`: it shows the page screenshot, zooms to the quoted sentence and marks it as it is
spoken. For a social post, or when there is no screenshot, keep `receipt-card`.

- **Capture.** Reelsmith never opens the page. Use your own browser tool, or ask the user to save
  a screenshot. In Claude in Chrome, scroll the quote into view (it captures the visible part
  only), then use the `computer` action `screenshot` with `save_to_disk: true` at scale 1.
  It returns a path in a temp folder that may be cleaned, so copy the file to a lasting
  folder (for example `~/Movies/Reelsmith/sources/`) and pass that absolute path as `image`.
  Very tall full-page screenshots lose detail; capture the part around the quote.
- **Quotes.** Put each quoted sentence in `quotes[].text` exactly as written on the page (1-3
  quotes, 240 characters each). Leave `imageSize` out; `plan_edit` fills it. On Windows and Linux
  also pass `boxes` (one per text line, as 0-1 fractions of the screenshot); on macOS `plan_edit`
  finds them. Changing a quote's text or the image? Drop its boxes so plan_edit finds them again.
- **Options.** `atWord` on a quote sets when its marker starts (without it, the marker follows
  the spoken words). `source` is the site name (40 characters at most), shown under the card.
  `page: "light"` or `"dark"` says what the page looks like; dark pages get an underline instead
  of a fill. Layouts: `full-screen` or `split`.
- **Privacy.** Never capture chats, inboxes, logged-in dashboards, or other people's names and
  avatars. Crop or blur first.
- **Warnings.** `SOURCE_TEXT_NOT_FOUND`: the text differs from the page, so fix the copy (or,
  off macOS, pass boxes).
  `SOURCE_TEXT_SMALL`: re-take the screenshot at 150 % browser zoom.
