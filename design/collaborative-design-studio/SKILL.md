---
name: collaborative-design-studio
description: Builds a self-contained HTML studio that shows 3 to 6 finished design options in their real context so the user can pick one fast. Use when the user must choose between subjective or high-craft options such as icons, themes, motion or shaders, sound effects, vibe packs, typography or report visuals, or asks for a design studio, playground or side-by-side comparison.
metadata:
  category: visual-media
---

# Collaborative design studio

The user is the creative director. You bring finished options, shown where they will live, and make picking one take seconds. The studio is the decision tool, not the deliverable.

Use `frontend-design` for direction and `better-ui` for polish. This skill covers the loop around them: scope, options, studio, QA, decision.

## 1. Scope the pass

- Keep data, harness or asset work out of the design pass. Do it first, or in another worker, and hand the studio clean JSON and assets.
- One studio answers one question ("which icon", "which transition feel"). Two linked axes, such as visual plus sound, are fine as two pickers in one studio.

## 2. Anchor to the real product

- Pull the product's real tokens: surface ladder, hairlines, 1 or 2 accents, type pairing, real copy and names. Never lorem ipsum or a generic grey SaaS card.
- Name 2 or 3 concrete craft references for the brief (for example Apple HIG, Braun, Teenage Engineering, Linear, Panic, Things 3, Bear) and say what each one lends.

## 3. Make finished options, not knobs

- 3 to 6 options that differ in idea, not in parameter. Each has a name, a one-line blurb, one strength and one trade-off.
- No sliders, no debug panels, no mixing boards. If you tune values, tune them yourself and ship the result as a preset. A slider wall means you have handed the design work back to the user.
- Use real media: live WebGL2 or canvas for shaders and motion, real audio through Web Audio, raster art for icons. For icons and illustrations, generate studio-lit raster art (`gemini-api-cli` or `chatgpt-imagegen`); never flat clipart SVG.

## 4. Build the studio

Show every option inside a realistic frame: the app window with real copy, a macOS Dock and Spotlight row, an icon size ladder (512, 64, 32, 16 px), or the page the visual sits on. Always include a Dark and Light toggle.

Pick one layout:

| Content | Layout |
|---|---|
| Motion, shaders, transitions, audio | Screening room: live stage left, picker rail right, `grid-template-columns: minmax(0, 1fr) 348px` to `376px` |
| Icons, packs, static visuals | Gallery: centred, `max-width: 1180px` to `1240px`, live context stage on top, option grid below |

Required interaction:

- Keys: `1` to `6` select, `Space` replays, arrow keys step, `Esc` closes detail.
- A "Copy my pick" button that copies a plain summary (option names per axis) with a textarea fallback for `file://`.
- Previous-round winner or the current product shown beside new options when iterating, for A/B.

Skeleton and snippets: [references/studio-skeleton.md](references/studio-skeleton.md). Read it when you write the HTML.

## 5. Keep it self-contained

One HTML file that renders from `file://` offline, so it shows crisply in the Plannotator Inbox. Inline CSS, JS and SVG. Embed raster art as WebP data URIs (512 px, quality about 88) and audio as base64 AAC or MP3. No CDN, font or image URLs. Aim for under 1 MB.

`python3 scripts/check_studio.py studio.html` checks external URLs, size and inline JS syntax. Run it after every build.

## 6. QA before you show anything

1. `scripts/check_studio.py` passes.
2. Screenshot at 2x device scale in headless Chromium (`agent-browser`, or `chrome --headless --screenshot --force-device-scale-factor=2 --window-size=1440,960`): Dark, Light, and each key interactive state.
3. Check for zero console and WebGL errors.
4. Open every PNG and look at it. Fix clipping, density, contrast, alignment and options that look alike. Repeat until a pass finds nothing.

Never present a studio you have not looked at.

## 7. Close the loop

- In a Lead workflow, attach the HTML and one 2x screenshot to the Inbox with a `:::question` listing the options by name. Otherwise give the file path and screenshot in chat.
- Name rounds `v1`, `v2` and keep each round's file. The next round starts from the user's pick and their words about it, and shows the previous winner beside the new options.
- Once a winner is chosen, export production assets from it. Do not ship the studio code.
