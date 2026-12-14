---
name: hosanna-game-runtime
description: Use when implementing, debugging, or optimizing Hosanna Game code in src/hosanna-game or src/hosanna-game-examples, especially Roku roScreen performance, GameSceneRenderer layers, tilemaps, sprites, parallax, asset bundles, or game loop behavior.
---

# Hosanna Game Runtime

Use this skill for shared Hosanna Game code that must run through the TypeScript-to-BrightScript pipeline and hold 60fps on Roku.

## Non-Negotiable Rendering Rule

The Hosanna Game engine path is `GameSceneRenderer` plus cached surfaces/compositor layers/pooled sprites, following `ParallaxTilemapGameController` and `HosanarioGameController`. Before editing a game renderer or tilemap rig, inspect those references and copy the pattern. Do not invent a new render pipeline, do not fall back to old `roScreen` tile loops, and do not make web and Roku behave differently.

- Static or mostly static tilemaps must be cached to an offscreen surface and rendered by composing a camera viewport/region each frame.
- Dynamic tilemaps must use pooled compositor sprites and update only changed or visible entries.
- Tile and sprite art must come from packaged asset bundle images resolved with `resolveGameAssetBundleUri(...)` or `resolveGameAssetUri(...)` and loaded through `GameBitmapCache`.
- Do not generate replacement tile/sprite art in controllers with `CreateObject('roBitmap')` plus `DrawRect`, `DrawText`, or primitive drawing, except for tiny diagnostic HUD overlays.
- If measured FPS is below 55 on Roku, stop adding features and fix the render path first.

## Runtime Boundaries

- Treat `src/hosanna-game`, `src/hosanna-game-examples`, and `src/game.ts` as Roku-transpiled unless a file is explicitly web-only.
- Do not use `async` / `await`, browser `fetch`, DOM APIs, or platform-specific web helpers in shared game code.
- Use `HsPromise`, `HsFetch`, `roUrlTransfer`, `AssetBundleManager`, or a small platform adapter for IO. If promises poll ports, make sure `TimerService._tick(deltaMs)` is driven by the main loop.
- Keep the game loop to one obvious update path: input, simple simulation, camera, renderer snapshot, render. Avoid hidden per-frame work in getters or renderer helpers.

## Fast Rendering Pattern

Prefer the `GameSceneRenderer` pattern used by the fast parallax and updated Hosanario games:

- Build a small set of layers: `SkyLayer`, `ParallaxLayer`, foreground `SpriteLayer`s, and optional `HudLayer`.
- Draw into stable offscreen surfaces/compositors, then compose those surfaces onto `roScreen` in a fixed order with one `SwapBuffers()`.
- Use `GameBitmapCache.preloadAll(...)` at startup for every sprite/tile/background path needed in steady state.
- Resolve packaged assets with `resolveGameAssetBundleUri(...)` or `resolveGameAssetUri(...)`; do not hand-build web-only asset URLs.
- Reuse `roRegion`s and pooled sprites. Update pooled objects with `MoveTo`, `SetRegion`, and `SetDrawableFlag`.
- Cull offscreen actors before drawing. Use `GameCameraCuller` / `camera.isRectVisible(...)`, and hide unused pooled sprites by setting drawable false and moving them offscreen.
- Keep static or slow-changing surfaces cached. Redraw parallax/background layers only when their integer scroll position changes.
- Keep background/parallax layer count low on Roku. Do not stack several full-screen transparent parallax surfaces for decorative art. If a game needs a rich scene with multiple decorative parallax elements, put the sky and moving decorative sprites inside one cached `CompositorSurfaceLayer` and compose that single background surface each frame.
- Hosantris performance lesson: four independent parallax compositor layers dropped Roku to 30-40fps; one compositor background layer containing the sky plus four moving decorative sprites restored 60fps. Use that pattern for decorative non-interactive backgrounds.

Reference files:

- `src/hosanna-game/scene/GameSceneRenderer.ts`
- `src/hosanna-game-examples/parallax-tilemap/ParallaxTilemapGameController.ts`
- `src/hosanna-game-examples/hosanario/HosanarioGameController.ts`

## Tilemaps And Camera

- Let the renderer query visible tiles directly from level/tile data when possible; avoid building large visible-tile snapshots each frame just to feed the renderer.
- Scale art deliberately when it reduces visible tile count. A 1.4x world render scale can cut tile work materially, but keep physics in world units.
- Quantize render positions to integers before moving sprites.
- Do not render tiles, coins, enemies, effects, or labels outside the camera rect.

## Simulation Pattern

Keep gameplay simulation simple and explicit:

- One `_tick` or `tickForRenderer` function should own player/enemy state updates.
- Use simple velocity, acceleration, friction, gravity, and tile probes instead of broad collision sweeps unless the game needs them.
- For platformers, preserve horizontal velocity while jumping and support a small jump buffer, about 200ms, for responsive controls.
- Avoid fixed-step catch-up loops, expensive collision graphs, allocation-heavy entity snapshots, and per-frame sorting unless there is measured need.

## What Not To Do

- Do not draw tiles with `screen.DrawRect`, `screen.DrawObject`, or `screen.DrawScaledObject` in steady-state per-frame loops.
- Do not call `DrawScaledObject` in large per-frame loops for every tile or actor on Roku.
- Do not allocate or generate tile/sprite bitmaps inside controllers to fake missing art.
- Do not allocate bitmaps, regions, sprites, arrays of draw commands, or level snapshots during steady-state rendering.
- Do not use full-screen transparent surfaces where a smaller strip or static cached surface is enough.
- Keep gameplay logic shared between native Roku and its browser emulator. The renderer implementation can be platform-aware; game state and frame semantics should stay shared.
- Do not add browser-only fixes to shared game files.

## Validation

Use focused checks first:

```sh
npx eslint --config eslint.config.mjs <changed game files> --quiet
npx tsc -p tsconfig.roku-game.json --noEmit --pretty false
npx vitest run <focused game tests>
npm run roku:game:build
```

For focused Roku game runtime/performance debugging, build and run the game target directly. `npm run roku:game:build` is the required BrightScript compile check for Hosanna Game changes. Do not substitute `npm run roku:build` for this loop unless the user specifically asks for PR readiness or a full Roku app compile.

```sh
npm run roku:game:build
npm run roku:game:run
```

Watch the device logs after a fresh launch marker. Verify FPS while the game is idle and while scrolling, and check for runtime BrightScript errors before claiming the fix.
