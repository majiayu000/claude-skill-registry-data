---
name: display-font
en_name: "Display font"
emoji: "🔤"
description: "An original display font for headlines: each letter drawn as an SVG file on a 1000-unit grid, built into OTF and WOFF2 with font.css and kerning, checked for even stems, metrics and spacing, and shown on a specimen with the font in use."
en_description: "An original display font for headlines: each letter drawn as an SVG file on a 1000-unit grid, built into OTF and WOFF2 with font.css and kerning, checked for even stems, metrics and spacing, and shown on a specimen with the font in use."
category: design-system
scenario: design
tags: ["font", "display font", "typeface", "lettering", "wordmark", "otf", "woff2", "specimen"]
triggers:
  - "font"
  - "display font"
  - "headline font"
  - "typeface"
  - "turn our wordmark into a font"
od:
  mode: design-system
  platform: desktop
  scenario: design
  preview:
    type: html
    entry: specimen.html
  design_system:
    requires: false
  example_prompt: "Turn the Kiln wordmark into a headline font we can type with: capitals, figures and basic punctuation, the same stem and square ends. Build it and show me a specimen."
---

# Display font

**Intent.** A brand wants its headlines in letters of its own, usually grown from its wordmark: an original display font it can type with on the web, in Office and in print. It is for large sizes; body text stays in a proven text font.

Follow the `feima-design-font` workflow for the steps (brief, grid, starter set, build, checks, saving to the design system). This entry fixes what the finished font holds.

## The files

In one folder `font-<name>/`:

- `font.json`: family, style, weight, the 1000-unit grid (ascender 800, descender -200, cap height, x-height, overshoot), the declared characters, designer, owner, licence (`all-rights-reserved` or `OFL-1.1`) and kerning pairs.
- `glyphs/<glyph name>.svg`: one per character (`A.svg`, `zero.svg`, `period.svg`), viewBox `0 0 <advance> 1000`, baseline at y = 800, drawn with fills or strokes.
- `build/`: what `build_feima_design_font` writes: `<Family>-<Style>.otf`, `.woff2`, `font.css` and `specimen.html`. Never edit these; build again.

## The set

At least A to Z, 0 to 9 and `. , : ; ! ? - ' "`; lowercase when the brief asks for it. One stem width for every straight stroke, round letters overshooting by the overshoot, even side space within the straight and round groups, and kerning for the common pairs the build suggests.

## The specimen

The built `specimen.html`, or a page in the brand's colours like the example: the name large in the font, the font in use (a poster line, a sign, a label), every glyph, the grid with cap height, x-height and baseline drawn on H O N S 0, a size waterfall, and a line with the owner and licence.

Finish with one line saying the font is original, who owns it and its licence.
