---
name: logo-pack
en_name: "Logo pack"
emoji: "✳️"
description: "An original logo drawn as clean SVG files (primary lockup, stacked version, mark, one-colour and reversed versions, favicon) with a usage sheet showing the versions, clear space, minimum size, colours and don'ts."
en_description: "An original logo drawn as clean SVG files (primary lockup, stacked version, mark, one-colour and reversed versions, favicon) with a usage sheet showing the versions, clear space, minimum size, colours and don'ts."
category: design-system
scenario: design
tags: ["logo", "logo pack", "wordmark", "brand mark", "favicon", "svg", "usage sheet"]
triggers:
  - "logo"
  - "logo pack"
  - "wordmark"
  - "brand mark"
  - "favicon"
od:
  mode: design-system
  platform: desktop
  scenario: design
  preview:
    type: html
    entry: usage.html
  design_system:
    requires: false
  example_prompt: "Design a logo for Luma, a small lighting studio for homes and shops: warm, calm and simple. Give me the full pack as SVG and a usage sheet."
---

# Logo pack

**Intent.** A small business or product needs one original mark it can use everywhere: on the website, as an app icon, on dark photos, in one colour on a stamp. The pack is the SVG files plus one sheet that tells anyone how to use them.

Follow the `feima-design-logo` workflow for the steps (brief, directions, drawing rules, checks, exports). This entry fixes what the finished pack holds.

## The files

In one folder `logo-<name>/`, each registered with kind `svg` and its `svgRole`:

- `logo-<name>.svg` (primary lockup, `logo`), `logo-<name>-stacked.svg` (`logo`)
- `logo-<name>-mark.svg` (square, `mark`)
- `logo-<name>-one-colour.svg` (`currentColor` only, `logo-one-colour`)
- `logo-<name>-reversed.svg` (light ink for dark grounds, `logo-reversed`)
- `favicon.svg` (the mark on a rounded square, readable at 16 px, `favicon`)

Draw with a few primitives on a grid. Letters are shapes (paths), not live text, so the files look the same everywhere. Every file has a `<title>`.

## The usage sheet (`usage.html`)

1. The primary logo large, with one line on what the mark means.
2. Every version in a card on its intended ground (white, a tint, the dark ink colour), labelled with its file name.
3. The favicon at 16, 32 and 64 px.
4. Clear space drawn around the logo, and the minimum size shown at real size.
5. The colours with hex values.
6. Four don'ts: stretched, recoloured, with effects, on a busy picture.

Show the logo with `<img src="logo-<name>.svg">` or inline copies of the same paths, so the sheet always matches the files.

Finish with one line saying the logo is original and that a trademark search is the owner's step before they rely on it.
