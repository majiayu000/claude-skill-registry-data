---
name: expert-roku-rendering
description: Use when building, debugging, or optimizing Roku native roScreen, roCompositor, roBitmap, sprite, tilemap, parallax, or BrightScript rendering paths, especially when chasing 60fps, flashing, clearing, alpha, clipping, or layer-order artifacts.
---

# Expert Roku Rendering

Use this skill for Roku native rendering experiments and production design involving `roScreen`, `roCompositor`, `roBitmap`, sprite tilemaps, parallax backgrounds, alpha surfaces, clearing, and frame-rate stability.

## Proven 60fps Parallax Tilemap Recipe

Use this structure for layered parallax behind a scrolling tile/enemy map:

1. Create one `roCompositor` per parallax layer.
2. Give each parallax compositor its own offscreen `roBitmap` surface.
3. Draw foreground tile/enemy sprites into a separate transparent offscreen surface.
4. Draw the fixed sky/background into a separate opaque offscreen surface.
5. Per frame:
   - Clear/draw sky surface.
   - Update parallax sprites with `MoveTo` only when integer X/Y changed.
   - Redraw only dirty parallax layer surfaces.
   - Clear/draw foreground tile surface.
   - Draw to `roScreen` in order: sky, parallax layer surfaces, foreground, HUD.
   - Call `SwapBuffers()` once.

Core rule: compositors may be layered, but the screen should receive stable bitmap surfaces in a controlled order.

## Layer Surface Pattern

For each parallax layer:

- Surface width: screen width.
- Surface height: visible layer height plus small vertical padding.
- Source bitmap width: screen width plus horizontal scroll slack.
- Source bitmap height: surface height.
- Draw visible layer art into the source bitmap at `verticalPad`.
- Place final layer surface at `layerY - verticalPad`.
- Move the sprite inside the compositor surface for X/Y parallax.

Pseudocode:

```brightscript
verticalPad = 48
surfaceHeight = layerHeight + (verticalPad * 2)
surface = CreateObject("roBitmap", { width: screenWidth, height: surfaceHeight, AlphaEnable: true })
compositor = CreateObject("roCompositor")
compositor.SetDrawTo(surface, &h00000000)

source = CreateObject("roBitmap", { width: screenWidth + 960, height: surfaceHeight, AlphaEnable: true })
source.DrawObject(0, verticalPad, visibleLayerArt)

region = CreateObject("roRegion", source, 0, 0, source.GetWidth(), source.GetHeight())
sprite = compositor.NewSprite(-480, 0, region, z)

' Final screen composition:
screen.DrawObject(0, layerY - verticalPad, surface)
```

## Performance Rules

- Prefer many small or strip-sized surfaces over full-screen alpha surfaces.
- Keep parallax surfaces as short as the art allows; extra height directly costs fill.
- Use the smallest vertical padding that covers the expected Y parallax. In the proven rig, `48px` worked; `128px` removed clipping but dropped FPS into the 40s.
- Do not redraw parallax surfaces if their sprite position did not change.
- Quantize movement to integer pixels before calling `MoveTo`.
- Track `lastX` and `lastY`; skip `MoveTo` and redraw when unchanged.
- Keep one `SwapBuffers()` per frame.

## UI, Text, and Floating Labels

For in-game UI over a native compositor game, keep the work startup-heavy and frame-light:

- Pre-render simple bars and shapes into small `roBitmap` atlases at startup.
- Create fixed pools of `roSprite`s for health bars, meters, icons, and other repeated UI marks.
- Update pooled UI sprites with `MoveTo()`, `SetRegion()`, and `SetDrawableFlag()`; do not create/destroy bitmaps or sprites while the game is running.
- Put world-space bars and labels in the foreground/gameplay compositor with a clear high z range, or draw cached text directly after the compositor surfaces.
- Keep HUD text as direct cached bitmap draws after compositing when that is simplest.

Use a text bitmap cache for all direct text:

```brightscript
cache = rig.textCache[key]
if cache = invalid or cache.text <> text or cache.color <> color
  bitmap = CreateObject("roBitmap", { width: width, height: height, AlphaEnable: true })
  bitmap.Clear(&h00000000)
  bitmap.DrawText(text, 0, 0, color, font)
  rig.textCache[key] = { bitmap: bitmap, text: text, color: color, width: width, height: height }
end if
screen.DrawObject(x, y, rig.textCache[key].bitmap)
```

For floating damage/bonus text:

- Use a fixed pool of floating text entries, not per-event objects that allocate sprites or bitmaps.
- Store world `x/y`, velocity, age, lifetime, message, and a stable cache key per pool slot.
- Move the label in world space each frame, then draw at `world - camera`.
- Fade by coarse alpha/color buckets, such as 4 lifetime buckets, so each text bitmap is redrawn a few times per lifetime rather than every frame.
- Reuse message strings such as `+100`, `LEVEL UP`, `CRIT`, and `Bonus +100` to improve cache reuse when possible.
- Track `text redraws/sec` and `text draws/sec`; high draw counts can still be OK, but high redraw counts are the expensive part.

Custom fonts in native rigs:

- Bundle a `.ttf` under the rig package, for example `fonts/Roboto-Medium.ttf`.
- Register with `roFontRegistry.Register("pkg:/fonts/Roboto-Medium.ttf")`.
- Fetch with `GetFont(...)`, and always keep a `GetDefaultFont(...)` fallback.
- Report whether registration succeeded in the HUD/logs; font family names can vary, so fallback must be explicit.

The reference rig proved that pooled health bars, shape sprites, cached HUD/world text, and a small floating text emitter can coexist with the five-compositor parallax/tilemap path at mostly 59-60fps. Expect a short launch/cache warmup dip while text cache entries are first created.

## Avoid Flashing Artifacts

Avoid these patterns:

- Drawing multiple transparent compositors directly to the same `roScreen`.
- Clearing a foreground compositor after parallax has already been drawn to screen.
- Moving final `screen.DrawObject(...)` positions dynamically for Y parallax.
- Using `OffsetRegion` for moving parallax plates when `MoveTo` can do it.
- Partial-height transparent screen draws that are invalidated by vertical tile churn.

Use these patterns instead:

- Move sprites inside offscreen compositor surfaces.
- Keep final screen `DrawObject` placement stable.
- Clear all offscreen surfaces before drawing them.
- Composite to screen only after all layer and foreground surfaces are ready.
- Draw foreground last.

## Debugging Checklist

When a Roku rendering path flashes, masks, clips, or drops frames:

- Verify each compositor's destination bitmap/screen and clear color.
- Verify draw order and that `SwapBuffers()` happens once.
- Check whether any compositor draws directly to `roScreen` with transparent clear.
- Check whether foreground clearing happens after background drawing.
- If vertical movement breaks layers, keep final screen placement fixed and move sprites inside padded surfaces.
- If Y parallax clips, pad both the source bitmap and destination surface.
- If FPS drops, reduce surface height before reducing layer count.
- Read Roku logs after the fresh launch marker; telnet often shows stale lines from the previous app before `Running dev ... main`.

## Validation

For native rig experiments:

```bash
npx --yes brighterscript@0.65.26 --rootDir native-rigs/<rig> --files "source/**/*.brs" "manifest" --createPackage false
timeout 70s npx hst roku:run --source-root native-rigs/<rig> --log-output
```

Judge FPS only from log lines after:

```text
------ Running dev '<app name>' main ------
```

For the reference implementation, inspect:

```text
native-rigs/roku-parallax-tilemap/source/ParallaxTilemapRig.brs
```
