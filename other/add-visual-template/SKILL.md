---
name: add-visual-template
description: Use when adding a new data-visual template (chart, counter, card, map) to packages/viz/src/templates/.
---

# add-visual-template

A template turns a `VizSpec`'s `data` into display-list items for one frame. It computes geometry
and data-driven motion with D3; it never draws pixels and never writes style animation (designer
frames, backgrounds and icons come from `styles/<name>/viz/` Lottie files).

1. Check `docs/brief.md` ("Motion graphics and data visualization") for the catalog row and the
   design rules. Run `dependency-check` before adding any new D3 module or data file.
2. Create `packages/viz/src/templates/<id>/` (kebab-case id, same as the folder name):
   - `slots.schema.ts`: a `z.strictObject` for `data`, built from `domain/slots.ts`
     (`slotText(max)`, `titleSlot`, `unitSlot`, `numberSlot`, `highlightSlot`). Cap list lengths
     (≤ 5 bars or slices, ≤ 6 steps) and text lengths; write `error` messages the agent can act on.
   - `<id>.template.ts`: `export const <name>Template = defineTemplate({ id, summary, layouts,
slots, example, check?, frame })`.
     - `summary`: one line for the agent, ending with the data it needs.
     - `layouts`: the placement modes it supports (`full-screen`, `lower-plate`, `behind-speaker`).
     - `example`: sample `data`; the contract test runs it on every canvas and layout.
     - `check`: rules zod cannot express (`checkOneHighlight`, unknown names) as `VizIssue`s.
     - `frame(data, ctx)`: pure. Lay out inside `ctx.box`; use `ctx.motion.value` (0→1, lands on
       the stressed word) or `easedProgress(ctx.motion.localMs, from, to)` for data motion. The
       wrapper already does the fade in/out, rise and backdrop.
   - `index.ts`: `registerTemplate(<name>Template);`
   - `<id>.test.ts`: motion (values land at `SETTLE_AT_MS`), highlight colour, validation issues.
     Helpers are in `packages/viz/test/support/frames.ts`.
3. Add `import './<id>/index.js';` to `src/templates/catalog.ts` (the catalog test fails until
   you do), and a row to the templates table in `packages/viz/README.md`.
4. Rules the contract test (`test/contract/templates.contract.test.ts`) enforces on every canvas:
   - Text only through `textBlock` (`layout/text-items.ts`), never below `ctx.minTextPx`; prefer
     `ctx.bodyPx` for labels. Text that cannot fit is reported as `TEXT_TOO_LONG`.
   - Everything inside the safe area; report `TOO_DENSE` when items do not fit the area.
   - Colours only `accent`, `neutral`, `text`, `background` or `#rrggbbaa`; one item in `accent`.
   - Numbers through `formatForSpeech` / `formatLike` ("3.2M", never "3,214,889"); size a
     counting number for its final text so the font never changes mid-count.
   - Lines that draw on use `trim: { start: 0, end: progress }` instead of recomputing paths.
   - No bounce, overshoot or random motion: use `easedProgress` (ease-out cubic).
5. Look at it: add a case to `test/proof/proof-visuals.ts`, run
   `VIZ_PROOF_DIR=packages/viz/test/proof/out pnpm vitest run --project unit packages/viz/test/proof`
   and open the SVGs at 9:16 and 16:9. Put them in your report.
6. `pnpm check`, a changeset for `@reelsmith/viz`, then report to the monitoring engineer.
