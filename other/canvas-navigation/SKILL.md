---
name: canvas-navigation
description: "Pan, zoom and canvas navigation"
license: MIT
metadata:
  reviewed: "2026-12-21"
  sources: "Batuhan Karasakal, batuhankarasakal/Skills @ 13b8cc03768e03fa30c6b4f65ff233ab5667dac5, skills/canvas-navigation"
---

# Canvas navigation

Most infinite canvases are a `<div>` with `transform: scale(zoom)` and a wheel listener. Pinch on a trackpad and the whole page zooms, because the listener sits on `window` (passive in Chrome) or in React's `onWheel` (passive since React 17), so its `preventDefault()` is silently ignored. Scroll with two fingers and the board zooms instead of panning, because every wheel event is treated as zoom and `ctrlKey`, the flag a pinch arrives with, is never read. When it does zoom, it zooms toward the top-left corner, and the sticky you were aiming at slides off the screen. There is no floor or ceiling: one long pinch and you are at 0.4% looking at nothing, with no way back but reloading. Throw the board with the hand tool and it stops dead when you let go. Zoom to fit centres the content under the toolbar. And at 400% every word is blurry, because the layer got `will-change: transform` once and the browser keeps scaling the bitmap it made at 100%. It all looks fine in a screenshot. It feels like a web page pretending to be Figma.

This skill decides every one of those moments: **the camera is one transform, the point under the cursor never moves, gestures follow the hand 1:1 and keep their momentum, the camera can't get lost (limits, a rubber band, fit, a minimap), every jump is an animated flight you can follow, and the board stays crisp and fast at every zoom.**

## The behaviours

| Moment | What the canvas does | Numbers | Function |
| --- | --- | --- | --- |
| Two-finger scroll on a trackpad, a mouse wheel | Pans by `deltaX`/`deltaY`, 1:1; Shift + a vertical wheel pans sideways | lines ×16 px, pages × the viewport's height; **no** momentum added (the OS already sends it) | `canvas()` |
| Pinch: a `ctrlKey` wheel event (Chrome, Edge, Firefox, Ctrl + mouse wheel), Safari's `gesturechange`, two touches | Zooms around the point under the cursor (or between the fingers) | `z · e^(−deltaY · 0.01)` per event, `deltaY` held to ±30 (one Ctrl + wheel notch ≈ ×1.35) | `zoomAt`, `pinchFactor` |
| The zoom passes 10% or 800% | Resists in log space, never more than 25% past the limit; after 140 ms without input it eases back to the limit around the same point | settle **280 ms** `cubic-bezier(.23,1,.32,1)` | `rubber` |
| A drag with the hand tool, Space held, the middle button, one finger on the board | Follows 1:1; on release the board keeps the hand's velocity and slows down | velocity from the last **100 ms** (least squares), 0 after a 40 ms rest, capped at 5 px/ms; decay **0.998 per ms** (τ ≈ 500 ms: 1 px/ms carries ≈ 500 px) | `velocity`, `decay` |
| `+` / `−` (or `=` / `-`), the zoom buttons | Next stop: 10, 25, 50, 100, 200, 400, 800%, around the viewport's centre | **200 ms** `cubic-bezier(.23,1,.32,1)`, in log space | `zoomIn`, `zoomOut` |
| `⇧0`, `⇧1`, `⇧2` | 100%; fit the content (64 px padding, never past 100%); fit the selection (never past 200%), in the area floating panels leave visible | flight `240 + 180·S` ms, **300–900 ms**, `cubic-bezier(.65,0,.25,1)`, ρ 1.4 | `zoomTo(1)`, `zoomToFit`, `zoomToSelection` |
| A jump to a far place (a frame in a list, a search result, a comment) | Flies on the van Wijk and Nuij path: zooms out until both places are in view, travels, zooms in | same as above; `S` is the path length | `flyTo` |
| The minimap is clicked or dragged | Click: centres the camera there; drag the rectangle: pans 1:1 at map scale | **240 ms** | `minimap` |
| The zoom crosses a level of detail | Detail fades across a band of zoom with the gesture; text under ~4 px on screen becomes soft bars | titles and body **30–45%**, metadata **60–86%**; named levels with **8%** hysteresis | `--cn-lod-1`, `--cn-lod-2`, `lodLevel` |
| The camera stops | `will-change` comes off so text is re-rasterised at the new zoom; the translation snaps to whole device pixels | **150 ms** after the last change | built in |

Out of scope here, and owned by sibling skills: dragging objects, sheets and cards with physics (drag-physics: this skill's momentum uses the same model, 0.998 per ms, and its rubber band the same curve), scroll containers, edge fades and scroll-to (scroll-craft), menus and popovers on the canvas (surface-morph), the ⌘K menu that jumps to a frame (command-palette: it calls `flyTo`), focus order and focus return (focus-flow), and selecting, moving, snapping and resizing the objects themselves, which belong to your editor.

### Display sizes

On a cover video, a slide or a demo drawn at 2× or more, slow every duration by about 1.5× (`T.key`, `T.fly`, `T.flyPerS`, `T.flyMin`, `T.flyMax`, `T.settle`, `T.map`) and keep the easings. Momentum and the rubber band are physics: leave them alone and author the gestures at display-size speeds.

## The style

- **One camera, one transform.** The camera is `{ x, y, z }`: `screen = world · z + (x, y)`, in the viewport's own CSS pixels. The world is laid out at 1:1 from its top-left corner (`transform-origin: 0 0`) and moved with a single `transform: translate(x, y) scale(z)` per frame. Never transform each item, never zoom with the CSS `zoom` property (it relayouts the board on every frame and moves the anchor), never change `width`/`height` to zoom.
- **Anchor every zoom to the cursor.** The world point under the pointer stays under the pointer: `x' = px − (px − x) · z'/z`, the same for `y`, with `px, py` measured from the viewport's own corner (`clientX − rect.left`), divided by any scale the page puts around it (a preview, a slide, CSS zoom). Pinch zooms around the cursor or the midpoint between the fingers; keyboard and button zooms around the viewport's centre. A zoom around the origin or the centre from the wheel is the single most common bug.
- **Read the pinch from `ctrlKey`.** A trackpad pinch arrives as a `wheel` event with `ctrlKey: true` and a small `deltaY` (Chrome, Edge, Firefox, Windows precision touchpads); Ctrl + mouse wheel looks the same, which is what users expect. Everything without `ctrlKey` pans. Safari on macOS sends the pinch as `gesturestart` / `gesturechange` / `gestureend` with a cumulative `e.scale`: prevent `gesturestart` (or the page zooms) and zoom to `scaleAtStart · e.scale`. Touch screens send two pointers: zoom by the ratio of their distance around their midpoint, and pan by the midpoint's movement, in the same frame.
- **Pan by default, zoom on request.** Plain wheel pans (Figma, FigJam, tldraw, Excalidraw); a maps-like surface may zoom on the plain wheel (`wheel: "zoom"`), offered as a setting, since a trackpad can't then pan. There is no reliable way to tell a mouse from a trackpad, so don't guess per event.
- **Own the gesture, not the page.** Listen for `wheel` on the canvas viewport with `{ passive: false }` and call `preventDefault()` there. Not on `window`, `document` or `body` (passive by default in Chrome and Edge, so `preventDefault()` does nothing), not in React's `onWheel` (passive), and never `{ passive: false }` on a listener that doesn't prevent anything (every page scroll waits for it). The viewport also gets `touch-action: none` and `overscroll-behavior: none`, so the browser doesn't take touch gestures or swipe back. A canvas embedded in a scrolling document lets plain scrolls through to the page until it's clicked or focused (`capture: "focus"`); a pinch is always the canvas's.
- **Momentum for throws, not for scrolls.** A drag with the hand tool, Space or the middle button follows the pointer 1:1 (no easing behind the hand) and, on release, continues at the hand's velocity: measured over the last 100 ms of samples (coalesced events included) and zero if the pointer rested 40 ms before lifting, decaying by 0.998 every millisecond, so a 1 px/ms throw travels about 500 px. Any new pointer, wheel or key stops it where it is. Trackpad scrolls already carry the system's momentum in their deltas; adding your own makes them float.
- **The camera can't get lost.** Zoom stays between 10% and 800% (a design tool may go to 2% and 25,600%; pick the range where your content is still useful). Past a limit the zoom resists with a rubber band in log space (`limit · e^(D · (1 − 1 / (o · 0.55 / D + 1)))`, `D = ln 1.25`, `o` the overshoot), never more than 25% past, and when the gesture ends (140 ms without a wheel event, or the fingers lift) it eases back to the limit around the same point in 280 ms. A visible zoom control shows the level (`38%`, whole percents, tabular figures), and `⇧1` / Fit is always one step back to everything.
- **Zoom in steps from the keyboard.** `+` / `=` and `−` / `-` go to the next stop of 10, 25, 50, 100, 200, 400 and 800% (from 38%, `+` lands on 50%, never on 47.5%), easing in log space over 200 ms so 25 → 50% feels the same as 200 → 400%. `⇧0` (or ⌘/Ctrl 0) goes to 100%, `⇧1` fits the content, `⇧2` fits the selection. Space held turns any tool into the hand until it's released, but never while typing in a field and never on a focused button.
- **Fit to what's visible.** Fit and zoom-to-selection centre the rect in the area that floating panels leave visible (`insets`: the layers panel, the toolbar, an open inspector), with 64 px of padding, capped at 100% for fit (a tiny drawing shouldn't fill the screen at 800%) and 200% for a selection.
- **Jumps are flights.** A jump to a far place (a frame in the layers panel, a comment, a search result, ⇧1 from 800%) animates on the van Wijk and Nuij path: the camera zooms out until both places are on screen, travels, and zooms back in, eased with `cubic-bezier(.65,0,.25,1)`. Its duration grows with the path, `240 + 180·S` ms, held between 300 and 900 ms. A straight linear pan-and-zoom between far places sweeps across the board too fast to follow; a cut loses the user.
- **The minimap shows where you are.** A quiet card in a corner (about 170 × 100 px) with the content as soft shapes and the viewport as a rectangle (6% fill, a 1.25 px edge at 55% of the text colour) that moves on every frame of the camera. Click outside the rectangle to centre the camera there (240 ms), drag it to pan 1:1 at map scale. Its scale comes from the content (padded 8%), so the map never rescales under you while you move; the rectangle clips at its edges. Opaque, not frosted: a translucent map over moving content reads as a smudge.
- **Fade detail, don't pop it.** Detail is a function of zoom, not a threshold: titles and body text fade in across 30–45%, metadata (authors, dates, tags) across 60–86%, with the gesture, so pinching back and forth scrubs it. Text that would be under about 4 px on screen is drawn as soft bars where its lines are (greeking): cheaper, and calmer than unreadable grey text. Heavy content that can't fade (iframes, video, charts, embeds) mounts and unmounts at named levels (`far` < 35% < `mid` < 75% < `near`) with 8% hysteresis, so a zoom resting at the edge doesn't flicker.
- **Chrome keeps its size.** Selection outlines (1.5 px), resize handles (8 px), frame labels (12 px), collaborator cursors and comment pins are the canvas's UI, not its content: they stay the same size on screen at every zoom (multiply by `--cn-inv`, which is `1 / z`).
- **The grid follows the zoom.** Dots every 24 world px, 1 px on screen; when they fall under 16 px apart they double (48, 96 …), the finer level fading out across the band, so the grid never pops and never turns into a grey wash. Dots are opaque so the two levels can overlap.
- **Crisp at every zoom.** `will-change: transform` goes on the world only while the camera moves (cheap, composited frames) and comes off 150 ms after the last change, so the browser re-rasterises text and lines at the zoom you're reading them at; a permanent `will-change` (or `translate3d` hack) keeps the bitmap made at the first zoom and blurs everything you zoom into. At rest the translation is rounded to whole device pixels, so 1 px hairlines and text stems land on pixels. A `<canvas>` sizes its backing store at `cssSize · devicePixelRatio` and draws with `setTransform(dpr·z, 0, 0, dpr·z, dpr·x, dpr·y)` every frame; never scale a bitmap you drew at 100%. WebGL text uses SDF or MSDF glyphs.
- **Frames are cheap.** Input handlers only update the camera; one `requestAnimationFrame` writes the transform, the custom properties and the minimap. No layout reads per frame, no per-item work, nothing that depends on the number of events per frame (trackpads send up to 120 a second).

## The look

The CSS file's defaults are one quiet foundation, written as tokens: the board a step off the surface (`--cn-board`, 2.5% of the text colour), frames on the surface with a hairline at 8% (`--cn-line`) and a 12 px radius, 1 px grid dots at 17% (`--cn-dot`), selection in the focus blue (`--cn-select`) with an outline that fades in over 120 ms, the minimap as an opaque 10 px-radius card with a hairline and a soft shadow, and the zoom readout in tabular figures. The viewport shows `grab` for the hand tool and Space, `grabbing` while dragging, and turns off pointer events on its contents during a pan so hover states don't flicker.

Every token reads a shadcn-style project variable first (`--foreground`, `--muted-foreground`, `--background`, `--radius`, `--ease-out`, `--option-blue`), with this foundation as the fallback, so a project that has them gets its own look with no edits. Override any `--cn-*` to go further. Dark mode follows a `.dark` class (or the system setting when the page has no theme class).

## Keyboard and screen readers

- **The viewport is focusable** (`tabindex="0"`, an `aria-label` such as "Canvas, Onboarding redesign") so the keys work after a click, and the keys are scoped to it (or to the document with `keys: document`, for a full-screen editor).
- **Every gesture has a key or a button.** `+` / `−`, `⇧0`, `⇧1`, `⇧2` and Space; a visible zoom control with labelled − and + buttons and the level between them; a Fit button. Arrow keys belong to the selection (nudge); pan with them only when nothing is selected.
- **A structure outside the canvas.** A frames or layers list (real buttons that `flyTo` their frame) is the canvas's table of contents for keyboard and screen-reader users; reading every item on the board aloud is not.
- **Announce what keys and buttons change**, once and politely ("Zoom 200%", "Zoomed to fit"), never on every frame of a pinch.

## Large boards

- **Cull to the viewport.** Render items inside `visible()` plus a margin of half a screen; below the `far` level, draw the cheap version (a coloured rect for a sticky, a tile for an image).
- **DOM to about 2,000 items, then a `<canvas>` or WebGL** for the content, with DOM only for the chrome and the item being edited. The camera math is the same.
- **Images by zoom.** Swap image sources by the size they're drawn at (`width · z · devicePixelRatio`), so 300 thumbnails at 25% don't decode 300 full-size photos.
- **Stay near the origin.** Far from (0, 0), floats lose precision (beyond a few million px, shapes jitter). Keep new content near the existing content, and recentre the world if it drifts.

## Reduced motion

Under `prefers-reduced-motion: reduce`, the user's own gestures still follow the hand 1:1: pan and pinch are direct manipulation. Flights, fits and key zooms arrive at once instead of animating, a throw stops where the hand lifts, and the zoom limits are hard (no rubber band). Level-of-detail fades still follow the zoom, since they move only when the user does. CSS `@media (prefers-reduced-motion)` doesn't stop animations driven from JavaScript; the runtime checks `matchMedia` itself, and so must any camera animation written by hand.

## Workflow

### 1. Find what navigates like a scaled div

```bash
node <this-skill>/scripts/check-canvas-navigation.mjs src
```

It lists wheel zoom that isn't anchored to the cursor (or anchors on `clientX` without the canvas's own offset), wheel handlers that never read `ctrlKey` (a pinch pans, or a two-finger scroll zooms), pinch handling with no Safari gesture events, the non-standard `mousewheel` event and `wheelDelta`, wheel and touch listeners whose `preventDefault()` is ignored because they're passive (on `window`, `document` or `body`, React's `onWheel`, `{ passive: true }`) and non-passive ones that prevent nothing, a permanent `will-change: transform` on a zoomed layer and transforms written straight from the event, pan surfaces with no `touch-action`, zoom with no limits, wheel zoom with no keyboard zoom, and the CSS `zoom` property used as the camera. `✗` is almost certainly a problem; `?` needs a look in context. `?` findings fold per file; `--all` lists each one. Read every finding before changing anything.

### 2. Write the canvas's navigation sheet

Before touching code, write one line per decision for each canvas the user asked about: what the plain wheel does (pan, or zoom for a map), the zoom range and the stops, what the hand, Space and the middle button do, where floating panels sit (the insets), what fit and zoom to selection frame, how far jumps happen (layers list, search, comments), whether there's a minimap, the levels of detail (what fades, what unmounts, at which zoom), which canvas chrome keeps its size, and whether the canvas is full-screen or embedded in a scrolling page. Most canvases need about ten lines.

### 3. Bring in the runtime and the CSS, or set up the library you have

If the canvas already uses a library, keep it and set it to match the sheet: **React Flow / xyflow**: `panOnScroll`, `zoomOnPinch`, `zoomOnScroll={false}` (so two-finger scroll pans), `panOnDrag={[1]}` with `panActivationKeyCode="Space"`, `minZoom={0.1}` and `maxZoom={8}`, `fitView({ padding, duration })`, and `<MiniMap pannable zoomable />`; **d3-zoom**: `scaleExtent([0.1, 8])`, and a `filter` plus your own wheel handler if two-finger scroll should pan (its default wheel zooms on every event); **tldraw** and **Excalidraw** already do most of this: check their camera options against the sheet rather than layering your own. For everything else (DOM boards, Konva, Pixi, a plain `<canvas>`), copy `scripts/canvas-navigation.js` and `scripts/canvas-navigation.css` into the project (for example `src/lib/`), so it doesn't depend on this skill being installed. The JS is one ES module with no dependencies (about 30 KB of commented source, 11 KB gzipped); the camera math is exported on its own for canvases drawn with `<canvas>` or WebGL.

```html
<div class="cn-viewport" id="board" aria-label="Canvas, Onboarding redesign">
  <div class="cn-grid" aria-hidden="true"></div>
  <div class="cn-world">
    <section class="cn-frame" data-cn-item style="left:0;top:0;width:910px;height:600px"><span class="cn-frame-label">Research</span></section>
    <div class="sticky" data-cn-item style="left:380px;top:40px"><p class="cn-lod-1">Import first, tour later</p><i class="cn-greek" aria-hidden="true"></i></div>
  </div>
  <div class="cn-minimap" aria-hidden="true"></div>
</div>
```

```js
import { canvas, minimap, percent } from "./lib/canvas-navigation.js";

const board = document.getElementById("board");
const c = canvas(board, board.querySelector(".cn-world"), {
  grid: board.querySelector(".cn-grid"),
  insets: () => ({ left: layers.offsetWidth + 12, bottom: 56 }),     // fit around the floating panels
  selection: () => editor.selectedElements(),                          // ⇧2
});
minimap(board.querySelector(".cn-minimap"), c);
c.on("change", cam => zoomLabel.textContent = percent(cam.z));
fitButton.onclick = () => c.zoomToFit();
layersList.onclick = e => c.flyTo(c.worldRect(frameFor(e.target)), { max: 1 });
handTool.onclick = () => c.tool = "hand";
```

For a `<canvas>` or WebGL board, keep the camera in your own state and use the math: `zoomAt(cam, [px, py], z')` in the wheel handler, `fitRect(bounds, w, h, { insets })` for fit, `flight(cam, target, w, h)` for jumps (call `at(ease(u))` per frame), `decay(velocity(samples, now))` for throws, and redraw at `setTransform(dpr·z, 0, 0, dpr·z, dpr·x, dpr·y)`.

### 4. Wire it in React (and other frameworks)

The runtime owns the camera and writes the transform outside React's render: re-rendering the board on every pinch frame is the classic slow canvas. Mount it once, and read the camera from `on("change")` only where React needs it (the zoom label, culling every few frames).

```jsx
import { canvas, minimap, percent } from "./lib/canvas-navigation.js";

function Board({ items, selection }) {
  const vp = useRef(null), world = useRef(null), map = useRef(null), sel = useRef(selection);
  const [zoom, setZoom] = useState("100%");
  sel.current = selection;
  useLayoutEffect(() => {
    const c = canvas(vp.current, world.current, { selection: () => sel.current, grid: vp.current.querySelector(".cn-grid") });
    const m = minimap(map.current, c), off = c.on("change", cam => setZoom(percent(cam.z)));
    return () => { off(); m.destroy(); c.destroy(); };
  }, []);
  return (
    <div ref={vp} className="cn-viewport" aria-label="Canvas">          {/* no onWheel: the runtime listens with { passive: false } */}
      <div className="cn-grid" aria-hidden="true" />
      <div ref={world} className="cn-world">{items.map(i => <Item key={i.id} {...i} />)}</div>
      <div ref={map} className="cn-minimap" aria-hidden="true" />
      <ZoomControl label={zoom} />
    </div>
  );
}
```

- **Never `onWheel` for the camera.** React registers it as passive, so `preventDefault()` is ignored. If you write your own handler, add it in an effect with `addEventListener("wheel", fn, { passive: false })`.
- **Never put the camera in state that re-renders the board.** `setZoom` above re-renders a label, not the items. Cull with the camera from a ref, throttled to every few frames.
- **Vue and Svelte:** the same with a template ref and `onMounted` / `$effect`. Vue's `@wheel.passive` and Svelte's `on:wheel|passive` make `preventDefault()` a no-op too.

### 5. Verify

- **Anchor.** Put the cursor on a small mark (a dot, a letter) and pinch from 10% to 800% and back: the mark never leaves the cursor's tip. Do it with the canvas offset from the page's corner and inside any scaled container.
- **Trackpad, mouse, touch.** Two-finger scroll pans in every direction; pinch zooms; Ctrl + mouse wheel zooms; Shift + mouse wheel pans sideways; the page itself never zooms or scrolls (Chrome, Edge, Firefox and Safari, whose pinch comes as gesture events). On a phone or tablet, one finger pans, two pinch, and the page doesn't move.
- **Limits.** Pinch hard past 800% and past 10%: the zoom resists, and eases back to the limit when you stop, around the same point.
- **Momentum.** Throw the board with the hand tool: it glides and slows; a slow drag that stops before release doesn't glide; a click during the glide stops it where it is. Trackpad scrolling doesn't float.
- **Keys.** `+` and `−` land on the stops; `⇧0`, `⇧1`, `⇧2` animate; Space in a text field types a space; Space on the canvas shows the grab cursor.
- **Fit and fly.** Fit with every panel open: nothing lands under a panel. Jump between the two farthest frames: the camera zooms out on the way, and the jump takes under a second.
- **Level of detail.** Scrub a pinch slowly through 30–90%: text fades in and out with the fingers, nothing pops, greek bars sit where the lines are; selection outlines and frame labels keep their size.
- **Crisp.** Zoom to 400% and 800%, wait 150 ms, and screenshot: text and hairlines are sharp (compare with `will-change: transform` set permanently to see the difference). In the Layers panel, the world is a layer only while it moves.
- **Fast.** Record a performance trace of a pinch over a board with 1,000 items: no layout in the frames, one style recalculation, 60 fps (120 on ProMotion).
- **Reduced motion.** Emulate it: pan and pinch still follow; fit, flights and key zooms arrive at once; nothing glides after a throw.
- **Run the checker again** and report what is fixed and what is left as `?` on purpose.

State what you could not check (a real trackpad, Safari, a Windows precision touchpad, a phone, a screen reader, 10,000 items), rather than implying it was.

## Edge cases

- **A canvas inside a scrolling page** (a diagram in docs, an embedded board): `capture: "focus"`, so plain scrolls scroll the page until the canvas is clicked or focused; show "⌘ + scroll to zoom" in the corner the first time a scroll passes through. A pinch always zooms the canvas.
- **Maps and viewers where the wheel should zoom:** `wheel: "zoom"`, offered as a setting ("Scroll to zoom") rather than detected: trackpads and mice can't be told apart reliably from their deltas.
- **Zooming with text being edited:** the editor lives inside the world and scales with it; keep the caret visible by panning the camera, not by scrolling the viewport (which has no scroll).
- **Selections larger than the screen at 10%:** fit stops at the min zoom and centres the selection; say so with the zoom readout at its floor.
- **Multiple canvases on one page:** keys stay on each viewport (the default); only a full-screen editor listens on the document.
- **iframes, videos and embeds on the board** swallow wheel and pointer events: the CSS turns off pointer events on the world's contents during a pan; above the `near` level, give embeds a click-to-interact overlay.
- **Pinch with an object selected:** still the camera. Resizing the object is a handle drag, never a pinch, unless the product says otherwise.
- **Precision far from the origin and huge zooms:** keep content within a few million px of (0, 0); at zooms above 25,600%, rebase the world around the view.
- **Old browsers:** `getCoalescedEvents` falls back to one sample per event; gesture events exist only in Safari; `{ passive: false }` is required in every Chromium since 73 for document-level wheel listeners.

## Runtime reference

```
canvas(viewport, world, opts) → controller          the camera on a .cn-viewport and its .cn-world
  camera { x, y, z }    the start (default 0, 0, 100%)       min .1 · max 8 · stops [.1 .25 .5 1 2 4 8]
  wheel "pan" | "zoom"  what a plain wheel does               capture "always" | "focus" (embedded canvases)
  tool "select"|"hand"  the hand tool pans on a left drag     keys element for the shortcuts (viewport)
  insets {top,right,bottom,left} | () → insets               padding 64 · fitMax 1 · selectionMax 2 · rho 1.4
  selection () → [Element | rect]   ⇧2                        items "[data-cn-item]" (content bounds, minimap)
  grid element (dot grid) · gridSize 24 · gridGap 16         lod { far: .35, near: .75 }
  momentum true · rubber true · clock { now, frame, cancel }  (replace to test or record frame by frame)
controller   camera · lod · size · tool · viewport · world · set(cam) · panBy(dx, dy) · zoomBy(f, at)
             zoomTo(z, { at, duration }) · zoomIn() · zoomOut() · zoomToFit() · zoomToSelection({ items })
             flyTo(rect | cam, { duration, padding, max }) → Promise · stop() · contentBounds() · visible()
             toWorld([sx, sy]) · toScreen([wx, wy]) · worldRect(el) · on("change", fn) → off · paint() · destroy()

minimap(el, controller, { items, world, padding: .08, bounds }) → { layout, draw, destroy }

toScreen(cam, p) · toWorld(cam, p) · zoomAt(cam, [px, py], z) · visible(cam, w, h) · union(rects)
fitRect(rect, w, h, { padding, max, min, insets }) → cam
rubber(z, min, max, stretch = 1.25) → z shown          normalizeWheel(e, pageHeight) → { dx, dy, pinch }
pinchFactor(deltaY) → e^(−clamp(deltaY, ±30) · 0.01)   nextStop(z, ±1, stops) · percent(z) → "38%"
flight(from, to, w, h, { rho }) → { S, duration, at(u) → cam }   van Wijk and Nuij
velocity(samples [t, x, y], now) → [vx, vy] px/ms      decay([vx, vy], { rate: .998 }) → { duration, distance, at(t) }
smoothstep(a, b, z) · lodLevel(z, prev, { far, near, hysteresis: .08 }) · bezier(x1, y1, x2, y2)
constants   EASE cubic-bezier(.65,0,.25,1) · OUT cubic-bezier(.23,1,.32,1) · LIMITS · STOPS · PINCH .01 · RATE .998
            T { key 200, fly 240, flyPerS 180, flyMin 300, flyMax 900, settle 280, idle 140, crisp 150, map 240 }
CSS hooks   .cn-viewport .cn-world .cn-grid .cn-frame .cn-frame-label .cn-selected .cn-handle .cn-fixed .cn-lod-1
            .cn-lod-2 .cn-greek .cn-near-only .cn-minimap .cn-minimap-item .cn-minimap-view .cn-zoom [data-cn-item]
            [data-cn-tone] [data-cn-drag] [data-cn-tool] [data-cn-panning] [data-cn-moving] [data-lod]
            --cn-z --cn-inv --cn-lod-1 --cn-lod-2 --cn-dot-fine --cn-ink --cn-muted --cn-surface --cn-board --cn-line
            --cn-dot --cn-select --cn-view --cn-radius --cn-ease --cn-shadow
```

## Checker reference

```
node scripts/check-canvas-navigation.mjs [dirs…] [options]
  --only <rules>   comma separated: zoom-anchor, pinch, passive, will-change, touch-action,
                   zoom-limits, keyboard, css-zoom
  --json           machine-readable output
  --check          exit 1 when there are ✗ findings (CI, pre-commit)
  --all            list every ? finding instead of folding them per file
```

It reads JS/TS, JSX/TSX, Vue, Svelte, Astro, HTML and CSS/SCSS/Less with `<style>` blocks, and skips `node_modules`, build folders, dot-folders, tests, fixtures, stories and minified bundles. It finds wheel, touch and gesture listeners added with `addEventListener` (string types, `EVENT.WHEEL`-style constants and `addEventListener(target, type, fn)` helpers), React `onWheel`, Vue `@wheel` and Svelte `on:wheel`, and follows a named handler to its body in the same file, or to a file named after its path (`this.wheel.handle` → `App.wheel.ts`). Files that use d3-zoom, React Flow / xyflow, react-zoom-pan-pinch, panzoom, tldraw, Excalidraw, pixi-viewport or this runtime are checked only for their own listeners, since the library owns the anchor, the pinch and the limits. Project facts (ctrlKey pinch, gesture events, `touch-action`, zoom limits, keyboard zoom) count anywhere in the scanned folders. It is a regex heuristic, not a parser: it can't follow a handler through several layers of helpers, can't tell a minimap's deliberate centre zoom from a mistake, and can't see what a library does at runtime. Confirm each finding in context.
