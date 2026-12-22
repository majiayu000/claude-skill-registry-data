---
name: bold-store-screenshots
description: Design and render bold, original App Store screenshot sets (1320x2868) and wide header art from an app's raw captures, with before.click references, a concept from the app's own world, an HTML/CSS + Playwright pipeline and a critique pass, then localize per store locale. Use for store screenshots, a screenshot redesign or panorama, or screenshots in more languages.
---

# Bold store screenshots

The goal is a set that looks like it came from a good studio that knows this one app, not from a
template. The user's measure is before.click's best sets (bforbank, albo, commons, focusflight,
capwords, yapster). A set they rejected looked like this: headline band on top, a framed phone in
the middle, one zoomed callout, a different flat colour per frame. That is goldie's classic layout
with new colours, and every template tool produces it. If a draft can be described that way, it is
not done.

## Inputs to gather first

- **Raw captures**: one PNG per scene per locale at the store size (1320x2868 for iPhone 6.9").
  Look for existing ones (`goldie/out/raw/<device>/<locale>/`, fastlane's screenshots folder, a
  screenshots folder). If new ones are needed, they come from the app's own capture flow on ONE
  headless simulator (`xcrun simctl boot`, then `xcrun simctl io <udid> screenshot`; slim it with
  simslim first if it is installed); don't boot several.
- **Brand**: colour tokens, type, icon, mascot or character drawing code (search the repo for
  brand tokens, `Theme`, an icon generator, a mascot file).
- **Copy**: the store listing per locale (`metadata/<locale>.md` or similar) so headlines echo the
  ASO keywords, plus any existing screenshot headlines.
- **Device frame**: the goldie plugin, if installed, ships iPhone 17 Pro bezels derived from a Figma community file
  (in Claude Code: `~/.claude/plugins/cache/goldie/goldie/*/assets/17-pro-{silver,blue,orange}.png`, 606x1252 with
  a transparent screen, CC BY 4.0 Kelly Hu). Use the PNG only; credit it in the generator's README.
  Clip the capture to a ~112px radius at 1040px wide so square corners don't poke out. Without
  goldie, use the user's own bezel or an unframed capture with rounded corners.

## Workflow

### 1. Look at references, widely

Run `scripts/fetch_references.sh <out-dir> [slugs…]`. It downloads before.click ASO images and makes
`contact-sheet.png`. The featured slugs are only a start. Browse `https://before.click/explore`
(hundreds of apps) and pull 10–20 sets chosen for THIS app: a few from its own category, a few
whose tone or audience matches (playful, premium, utilitarian, calm, loud), and a few from far
outside it that do something brave. Open the contact sheet and the strongest sets at full size.
`references/before-click-notes.md` describes a handful of sets as examples of how to read them. It
is not a style to copy.

### 2. Decide the style for this app, and be brave about it

Nothing in this skill is a house style. Every app gets its own look, decided from:

- **its category and audience**: a kids' game, a bank, a medical tool and a print utility want
  different energy;
- **its own brand**: colours, type, icon, mascot, the tone of its UI copy. Extend the brand
  rather than overriding it, unless the brand is weak and the user wants it pushed;
- **its world**: what the app is about physically and emotionally. A printer app has paper, ink
  and tape on a wall. A bank has speed and numbers. A focus app has flights and boarding passes.
  A recipe app has food and hands.
- **what competitors in its category look like**: so the set stands apart from them in a search
  result, not blends in.

Sketch three genuinely different directions in a few lines each (for example: photographic and
calm; illustrated with a character; typographic and loud). They must differ in layout and medium,
not only in colour. Pick the boldest one that still fits the app and its audience, and say in one
line why. Take the initiative here: the user wants a confident creative call, not a menu of safe
options.

Moves that have worked are listed below. Use the ones this concept calls for. Using all of them
every time is just another template.

- hero numbers when a number is the promise;
- a character as protagonist, in a different role in each frame;
- physical objects made from real UI crops instead of plain callouts;
- one continuous scene across all frames;
- photography or hands;
- sticker or collage type;
- a single saturated colour carried through the whole set;
- texture from the app's world;
- social proof or awards, only when they are real.

Write the chosen concept in 5–8 lines and a one-line idea per frame before building. The first
three frames must sell the app on their own, since they are all a search result shows.

### 3. Copy deck

A data file keyed by locale: headline (with the highlight word marked), short kicker, hero
numbers, `dir` for RTL, a `scale` for long languages. Headlines are short, name the feature the way
the app names it, and survive translation (no English-only wordplay). Claims must be true of the
app.

### 4. Build and render

HTML/CSS per frame or one panorama page, rendered headless with the global `playwright` package
and system Chrome (`chromium.launch({channel: 'chrome', headless: true})`). Bundled:

- `scripts/render_panorama.cjs <page.html> <out-dir> <frames>`: renders a `frames*1320 x 2868`
  page and slices it into `01.png … NN.png` plus `panorama.png`.
- `scripts/finalize.py <out-dir>`: flattens to RGB (the store rejects alpha), checks every frame is
  exactly 1320x2868 (pass `--width/--height` for other sizes), writes `overview.png` (a scaled strip) and `thumbs.png` (frames at 200px).

If your agent has subagents (a `worker` in Claude Code), delegate the HTML/CSS and generator code to one with a full brief (concept, per-frame
ideas, inputs, paths, these rules); the main thread directs and critiques. Keep generators per-locale
parameterized from the start.

### 5. Critique before anyone sees it

Look at every frame at full size, then `thumbs.png`, then frames 1–3 beside the two strongest
references. Reject and fix when any of these show:

- the layout repeats the template (same band, same centred phone, same corner for the mascot);
- a phone, mascot or object is sliced by a frame edge (only the panorama's background element may
  cross frame boundaries; a frame seen alone in search must look whole);
- words cut mid-word (poster tiles, crops), or text under a lens or callout cut oddly;
- headline blur: misregistration or glow effects that read as soft at store size (keep such
  effects off headlines; at most a subtle touch on hero numbers);
- UI too small to recognise in frames 1–3 (phone ~55–60% of frame width there);
- a claim the app can't back.

Only then show it. When the user's verdict comes back harsh, compare against the references again
rather than defending the draft.

### 6. Deliver as one review page

Make one review page (a horizontal snap-scrolling strip of the frames, plus the panorama). Publish it
as an artifact where the agent can (claude.ai artifacts), otherwise as a local HTML file. **Update the
same page** for every later version; tell the user it was updated, with the link or path.
Keep earlier versions' folders (`out/<locale>-v1/`, `out/<locale>-v2/`) for comparison.

### 7. The other App Store artwork: header and search result

App Store Connect also asks for wide artwork beside the screenshots. Make it with the same concept
and pipeline (`scripts/render_panorama.cjs` with `--width/--height` and 1 frame), as part of the same set,
not as an afterthought. Run `scripts/finalize.py` with the same `--width/--height` on the result.

Sizes and art safe areas from Apple's Creative assets specifications
(developer.apple.com/help/app-store-connect/reference/app-information/creative-assets-specifications/),
checked Dec 2026; re-read the upload panel, because they change:

| Slot | Ratio | Size (px) | Art safe area (w × h at x, y) | Format |
|---|---|---|---|---|
| Universal (fills both slots; needed for App Store/Games tab hero placements) | 16:9 | 5244 × 2950 | 1402 × 962 at 1921, 660 | PNG |
| Header (top of the product page) | 21:9 | 3840 × 1646 | 1646 × 661 at 1097, 493 | PNG |
| Search result (Search tab card) | 3:2 | 3840 × 2560 max, 1920 × 1280 min | 2168 × 1030 at 836, 765 (at max; scale for smaller) | PNG/JPEG |

- The safe areas are small (the universal one is about a quarter of the width). The key subject and
  any text go inside them. Everything outside is "auxiliary art": background and atmosphere only,
  because devices crop it. Give the page its own debug toggle (for example a `?debug` query) that draws the safe area as
  an overlay, render once with it, and remind the
  user to check the Preview tool in App Store Connect.
- Make a universal asset first. Then make a header and a search asset of their own only when the
  universal crop doesn't work well in those slots. Re-lay the page out for each ratio rather than
  blindly cropping.
- No alpha. RGB only (flatten, as with screenshots).
- Apple's rules for this art: one clear idea, and a short phrase that adds to the picture rather
  than describing it. No prices or discounts, URLs, ©, logos, other platforms, unverifiable claims,
  or Apple awards.
- Text gets localized per language. Apple's templates (Photoshop/Pixelmator, Figma/Sketch for
  Universal) are at developer.apple.com/app-store/asset-best-practices/#header.
- Use wide art as a stage, not as a screenshot strip: one strong scene (the character, the hero
  object, one line of type at most) reads at a glance behind the store's own UI.
- These slots are localizable too. Keep any text in the copy deck.

### 8. Localize after approval

Only after the English set is approved: fill the copy deck per locale from the ASO metadata, render
each locale from its own raw captures, recheck crop boxes where layouts reflow, mirror the scene for
RTL where direction matters, and re-run the critique on the longest languages (German, Russian) and
on Arabic. Then upload is the user's call.

## If something fails

| Failure | Fix |
|---|---|
| `scripts/render_panorama.cjs` can't find `playwright` | `npm i -g playwright`, then run it with `NODE_PATH=$(npm root -g)` |
| Chrome won't launch (`channel: 'chrome'`) | Install Google Chrome, or drop `channel` and run `npx playwright install chromium` |
| `scripts/fetch_references.sh` gets 0 images for a slug | The slug is wrong or the site moved; open before.click/explore and re-check the image URL pattern in `references/before-click-notes.md` |
| `scripts/finalize.py` reports a wrong size | The page doesn't match the `--width`/`--height` passed to both scripts; fix the page's size and margins, never resize the frame |
| WARNING broken images | A capture path in the page is wrong or relative to the wrong folder; fix it before critiquing |
| No raw captures and no way to make them | Ask the user for captures at the store size; don't upscale smaller screenshots |
| The user rejects the set as template-like | Go back to step 2 with new references and a different medium, not a recolour |

## Why the rules above exist

They come from a session where the first set was rejected as "no different from goldie". The
second set, a print-shop panorama for a printer app, was the right kind of thing, but it had
phones cut by frame edges, cut words, blurred headlines and the mascot in the same corner every
time. That panorama suited that app. For the next app the right answer may look nothing like it.
The user asked for a workflow that thinks fresh each time and decides with confidence.
