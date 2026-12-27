---
name: journal-ready
description: "Inspect or prepare figures for a named journal or technical submission profile. Use for artwork specifications, final type sizes, resolution, panel labels, legends, accessibility and disclosure checks."
---

# Journal figure preflight

For a CNS-style request distinguish visual direction from a named venue and submission stage. The main Iris skill includes `references/cns.md` and `scripts/cns.py` for designing and comparing placements. If reviewing an existing export, work from that export and its native source.

Determine the journal, article type, submission stage, intended placed width and any instructions from the editor. Check the current official author and artwork pages for the specific venue. Record the date and direct links. Resolve differing requirements by stage or explicitly flag the open issue. Use a provisional profile if the destination is unknown.

Before producing new artwork, distinguish measured data graphics, primary images, hand-drawn schematics, generated imagery and AI-assisted code. Check the venue's rules for each. Record provenance and any author disclosures needed. Preserve the data-only version where useful. Never relabel a generated image to evade a restriction.

## Inspect what will be placed

- Read the PDF page box and the intended placement. Multiply native type, stroke widths and symbol diameters by placed width divided by native width. A 7 pt label in a 183 mm file becomes about 3.4 pt at 89 mm. Recompose that figure.
- Inspect embedded fonts and missing glyphs, vector strokes, panel order and case, units, letter spacing and smallest text. Raster resolution is source pixel width divided by displayed width in inches. Check each embedded or cropped image individually. Increasing export DPI cannot restore lost pixels.
- Rasterize the saved output at final scale. Inspect grayscale, color-vision differences, clipped labels, stroke overlaps, crowded keys, scale bars, tick signs and any element near a threshold. Recheck a representative observation and the stated sample size.
- Check the caption and alt text against the final panel order and interpretation. Include biological and technical units, summary definitions, interval level, calibration, missing values, schematic status and appropriate credits.

The full collection includes `../iris/references/journals.md` with dated profiles and an example preflight. From a checkout run the following in the project directory with `S` pointing to the installed `iris` folder.

```sh
python "$S/scripts/preflight.py" Figure2.pdf --journal nature --at-width-mm 89 \
  --panels abc --caption caption.txt --alt alt.txt --vision --out preflight-2
```

Report measured values, requirements, repairs and remaining checks separately. An automated result cannot establish publication eligibility, editorial acceptance or biological accuracy. Preserve the original files unless replacement was requested.

[Worked example · What happens at one-column width?](https://jlsteenwyk.com/iris/journal-ready.html#example)
