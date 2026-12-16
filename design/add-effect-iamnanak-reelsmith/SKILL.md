---
name: add-effect
description: Use when adding a new SkSL shader effect to packages/render/src/effects/.
---

# add-effect

An effect is an SkSL runtime shader run by CanvasKit (`bin/full`). The contract is
`packages/render/src/effects/effect.ts`; effects are looked up by id in the effect registry
(`effect-registry.ts`), so nothing that applies an effect ever switches on its id.

1. **Make the folder** `packages/render/src/effects/<id>/` (`<id>` kebab-case, unique):
   - `<id>.effect.ts`: `export const <name>Effect: Effect = { id, title, sksl, uniforms }`.
     The SkSL declares `uniform shader layer;` (the layer the effect reads), then one
     `uniform float <name>;` per entry in `uniforms`, in the same order, and
     `half4 main(float2 xy)`. Give every uniform a `min`, `max` and a `default` (the "no change"
     value where one exists). Keep the SkSL inline in the `.ts` file, not in a separate file.
   - `<id>.effect.test.ts`: `effectContract(<name>Effect, createCanvasKitEffectRunner)` from
     `test/contract/effect.contract.ts`, plus tests of what the effect does to known pixels.
2. **Register it**: add the export to `BUILTIN_EFFECTS` in `src/effects/builtin-effects.ts`
   (one line). The registry refuses duplicate or badly named ids.
3. **Contract**: the shared test checks the id and uniforms, that the SkSL compiles with its
   uniforms exactly as declared (`EFFECT_INVALID` otherwise), that values clamp to range, and
   that the same input gives the same bytes (determinism). `effect-registry.test.ts` runs it for
   every registered effect.
4. Effects never animate themselves; the caller passes uniform values per frame. Never write
   style animation as an effect: styles are designer Lottie templates.
5. Put a before/after still in your report, run `pnpm check`, add a changeset for
   `@reelsmith/render`.
