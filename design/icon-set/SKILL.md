---
name: icon-set
en_name: "Icon set"
emoji: "🔣"
description: "A set of icons in one style (one line weight, one end style, one 24-pixel grid) as SVG files plus a sprite, with a specimen sheet at 16, 24 and 48 px on light and dark and the icons in a real screen."
en_description: "A set of icons in one style (one line weight, one end style, one 24-pixel grid) as SVG files plus a sprite, with a specimen sheet at 16, 24 and 48 px on light and dark and the icons in a real screen."
category: design-system
scenario: design
tags: ["icons", "icon set", "svg", "sprite", "specimen", "ui icons"]
triggers:
  - "icon set"
  - "icons"
  - "custom icons"
  - "icon sprite"
od:
  mode: design-system
  platform: desktop
  scenario: design
  preview:
    type: html
    entry: specimen.html
  design_system:
    requires: false
  example_prompt: "Make 14 icons for our everyday banking app's tab bar and quick actions: light line, rounded, on a 24 px grid, as SVG files with a sprite and a specimen sheet."
---

# Icon set

**Intent.** An app or site needs icons that clearly belong together: same weight, same ends, same optical size. The set is the SVG files, a sprite for the web, and a specimen that proves they hold up small and on dark.

Follow the `feima-design-icons` workflow for the steps (settings, starting from the icon library, drawing rules, checks, saving into a design system). This entry fixes what the finished set holds.

## The files

- `icons-<name>/<icon>.svg`: one file per icon, named by what it shows, each `viewBox="0 0 24 24"`, `fill="none"`, `stroke="currentColor"` and the set's line weight, cap and join on the root, registered with kind `svg` and `svgRole: "icon"`.
- `sprite.svg`: every icon as a `<symbol id="<icon>">`.

## The specimen (`specimen.html`)

1. The set's settings in one line (grid, line weight, ends, corner radius).
2. Every icon in a grid with its name and file name.
3. All icons at 16, 24 and 48 px, on light and on dark.
4. Two icons enlarged on the grid with the padding and keylines drawn, and the drawing rules beside them.
5. The icons in use: a phone screen with a tab bar, quick actions and a list, so the set is judged in context.

Use the sprite on the page (`<use href="#<icon>">`) so the specimen always shows the real drawings, and let icons take `currentColor` so one file works on every ground.
