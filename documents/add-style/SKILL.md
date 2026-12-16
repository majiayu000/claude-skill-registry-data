---
name: add-style
description: Use when adding a new designer reel style under styles/.
---

# add-style

A style is a folder. The render engine finds it by listing `styles/` (the style registry in
`packages/render/src/application/style-registry.ts`), so adding a style never edits engine code.
The designer rules (layer names, markers, safe zones, fonts) are in `docs/styles/slot-contract.md`.

1. **Make the folder** `styles/<id>/` (`<id>`: lowercase letters, digits, dashes, ≤ 40 chars):
   - `template.json`: the designer's Lottie export, designed at 1080×1920 (its `w`/`h` are the
     design canvas). Text layers to fill are named `slot:<name>`, colours `color:<name>`, and each
     cue group has `<slot>.in`, `<slot>.hold`, `<slot>.out` markers.
   - `slots.schema.json`: JSON Schema 2020-12 of what the agent may fill. Set `title` (shown by
     `listStyles`). Every slot the engine plays carries `"x-reelsmith": { "binder": … }`.
   - `fonts/`: OFL fonts only, with `OFL.txt`; a font is used for the Lottie font whose `fName`
     equals the file name without extension. Captions and data visuals can also name any family
     in render's bundled library (`packages/render/assets/fonts/library/index.json`, OFL/Apache);
     a style's own font of the same family wins. Lottie text still needs its file in `fonts/`.
   - `README.md` (what it looks like, every `slot:` and `color:` name, limits) and `preview.mp4`.
   - `GUIDE.md` (optional, strongly recommended): how an agent should plan this style, which words
     or moments to feature and how to check the render. The MCP server sends it to every agent and
     makes it mandatory; write it for agents and keep team notes in the README.
     `styles/mural/GUIDE.md` is the example.
2. **Pick a binder** that already exists (`anchored-text` today). If the style needs a new one,
   add a module in `packages/render/src/domain/` that implements `SlotBinder` (`binder.ts`), add
   it to `BUILTIN_BINDERS` in `slot-binders.ts` (one line), and test it like
   `anchored-text-binder.test.ts`. Nothing else in render changes.
3. **Check it loads**: run `pnpm style:check <id>` until no line is `fail`. It checks that
   `template.json` and `slots.schema.json` parse, the fonts the template names are in `fonts/`
   (no `fonts/` folder is a warning: render falls back to Noto Sans), `captions.json` is valid, and
   slots, binders, text layers and markers match (render's `validateStyleSlots`, which names
   `TEMPLATE_SLOT_MISSING` / `TEMPLATE_INVALID` / `SLOT_SCHEMA_INVALID`). It then renders
   talking-head-01 and saves preview stills under `tests/golden/output/style-<id>-<run>/`.
4. **All five canvases**: the engine places the design's safe box inside each canvas's safe box
   (`frameLayout`), so one template serves 9:16, 16:9, 1:1, 4:5 and 4:3. Render a still of each
   (see `packages/render/test/render-stills.test.ts`, `RENDER_STILLS_DIR=<dir>`) and check that
   no text sits in the bottom 20% or right 12%, and nothing is cropped.
5. **Golden suite**: add recipes `tests/golden/recipes/<clip>.<id>.recipe.json` for the smoke
   clips (talking-head-01, fillers-pauses-02, hinglish-hindi-01) with featured words that exist in
   each transcript, run `pnpm golden:run --set smoke --style <id>` (skill `golden-render`) and put
   the stills in your report; the lead approves the baseline. Check Mac/Windows parity on the
   same clips before the style ships.
6. `pnpm check`, a changeset if a package changed, then the "ready to merge" report.
