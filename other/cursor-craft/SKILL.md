---
name: cursor-craft
description: "Custom and adaptive cursors"
license: MIT
metadata:
  reviewed: "2026-12-21"
  sources: "Batuhan Karasakal, batuhankarasakal/Skills @ 13b8cc03768e03fa30c6b4f65ff233ab5667dac5, skills/cursor-craft"
---

# Cursor craft

Most custom cursors are a div that follows the mouse, and most of them feel worse than the arrow they replace. The div is moved with `left` and `top`, so every mouse move lays out the page. Someone added `transition: all .2s` to make it smooth, or a lerp of 0.12 per frame, and now it arrives 120 ms after the hand stops, so the cursor feels like it's dragged through syrup and clicks land where the dot isn't yet. The CSS says `* { cursor: none }`, so if the script loads late, or the device is a phone, there is no cursor at all, and the text fields lose their I-beam. The follower has no `pointer-events: none`, so it eats the click. On a phone it sits in the top-left corner. The "magnetic" button jumps 20 px toward the pointer and the highlight shows on a button the click won't reach. The pen tool's image clicks from its top-left pixel instead of its tip, and it's blurry on a retina screen. None of this shows in a screenshot. In use, it makes a polished product feel like a template.

This skill makes the pointer part of the interface: **the cursor is always exactly where the hand is, only its shape moves, it becomes what it's over (a highlight, a line of text, a tool), and it steps aside for the system cursor wherever that does the job better.**

## The cursor

| Moment | What the cursor does | Numbers | Function |
| --- | --- | --- | --- |
| Over nothing | An 18 px dot in the text colour at 30% (34% on dark), exactly on the pointer | position written in the `pointermove` handler, `transform` only | `cursor()` |
| Approaching a button | The dot leans toward the button's centre; it never crosses the button's edge before the pointer does | within **36 px** of the edge, up to **10 px** × (1 − d/36), never more than half the distance to the edge | `attract`, `reach` |
| Over a button | The dot morphs into the button's own rect and radius as a highlight behind its content: a hover fill, not a shape on top | 8% of the text colour (11% dark), 13% while pressed; morph on the spring: **stiffness 520, damping 46** (ζ ≈ 1, ~280 ms, no overshoot) | `cursor()` |
| Moving inside a button | The highlight follows the pointer by 18% of its offset from the centre; the button's content follows by 10% | highlight ≤ min(8 px, 15% of the size); content ≤ min(4 px, 8%); both 1:1 with the pointer, no lag | `magnet`, `lift` |
| Leaving a button | The highlight shrinks back into the dot from where it was; the content eases home | same spring; content τ ≈ 70 ms | — |
| Over text | An I-beam 2 px wide, as tall as the caret box of the line under the pointer, centred on that line; free along the line, it slides to the next line on the spring | 80% of the text colour; height from `caretRangeFromPoint` | `data-cursor="text"` |
| Over a canvas or a tool area | The dot shrinks into the hotspot while the tool's glyph scales in (0.6 → 1) around it; the hotspot is on the pointer to the pixel | 24 px glyph: white body, 1.6 px outline, 4.2 px white halo, a soft shadow | `data-cursor="pen"` … |
| Pressing | The dot shrinks to 80%; a highlight deepens; grab becomes grabbing | 13% / 16% | `press()` |
| Typing, leaving the window, touch, pen, a field | The drawn cursor fades out and the system cursor comes back | same spring | — |

Every number above is the runtime's default. Only position-independent things animate: size, radius, opacity, the glyph's scale. The position is the pointer's (plus the lean or the magnet, which are functions of the position, not of time).

Out of scope here, and owned by sibling skills: a button's own hover, press and focus states and which `cursor` keyword each control gets (interaction-states), drag gestures, throws and their physics (drag-physics), when menus and tooltips open on hover (hover-intent), sliding indicators between tabs (smooth-state). This skill owns the pointer: what's drawn at it, how it changes, and when to leave it alone.

### Display sizes

On a cover video, a slide or a kiosk (a surface zoomed 2× or more), slow the spring 1.5×: stiffness ÷ 2.25, damping ÷ 1.5 (the same ζ, 1.5× the time), and keep the pointer moving at a calm hand's pace with a beat of stillness on each target. The cover for this skill does exactly that at 2.2–3.2× zoom.

## The style

- **The position is never smoothed.** The drawn cursor is where the hand is, on the frame the hand is there. A lerp of 0.12 per frame at 60 Hz trails by (1 − 0.12) / 0.12 ≈ 7 frames, about 120 ms at constant speed; a `transition: transform .2s` trails by 200 ms; a 0.55 s tween trails by half a second. That is what people call "floaty". If a design wants something to trail, it's a decoration beside a cursor that is on the pointer, never the cursor itself.
- **Animate the difference, not the position.** When the shape changes (dot → highlight, highlight → beam, line → line), record where the drawn shape was, compute where it should be now, and let a critically damped spring decay the difference to zero while the goal keeps following the pointer. The morph is smooth and the cursor still never falls behind. `stiffness 520, damping 46`: no overshoot, no wobble, settled in ~280 ms.
- **Transform only, written in the event.** One `position: fixed` layer with `pointer-events: none`, moved with `transform: translate3d(x, y, 0)` inside the `pointermove` handler itself (a rAF loop only finishes springs that are still moving). Never `left`/`top`, never a `left: var(--x)`, never React state per move: each of those lays out (and re-renders) the page 60–120 times a second. The highlight's size changes inside a `contain: strict` box, which lays out nothing else.
- **No geometry reads while moving.** Target rects are measured once when the pointer enters (minus any shift the magnet applied) and refreshed on scroll and resize. One `elementFromPoint` per move tells what's under the pointer; nothing reads `getBoundingClientRect()` in a loop.
- **The drawn cursor and the click agree.** The highlight shows only while the real hit test is on the target, so it never promises a click that would miss. The lean outside never crosses the edge. To make a small target easier to hit, grow its hit area (padding, a `::before`), don't snap the drawn cursor to it.
- **Magnet means a little, and only inside.** The highlight follows the pointer by 18% of its offset from the centre and the content by 10% (parallax: the content moves half as much as the light behind it), capped at 8 px and 4 px. Buttons that jump 20 px toward the pointer are a toy; a 3 px drift reads as weight. Outside the target the dot only leans.
- **Morph into the target's own shape.** Size and radius come from the target (`border-radius` read once on enter). Solid buttons get `data-cursor-pad="3"`, so the highlight shows as a 3 px glow around a fill it can't tint; tight icon buttons may use 2–4 px. Disabled and inert targets, inline text links and anything bigger than 320 × 72 px (cards, rows, panels) keep the dot and their own hover.
- **The I-beam is the line's height.** Read the caret box at the pointer (`caretRangeFromPoint`, `caretPositionFromPoint`) and draw a 2 px bar exactly that tall, centred on that line: a 36 px title gets a tall beam, a 15 px paragraph a short one, and moving down the paragraph slides the beam line by line instead of floating between them. It is the same height as the caret a click will place.
- **Tools put their hotspot on the pointer.** A pen acts at its tip, a crop at its inside corner, a crosshair at its centre, a hand at its palm. The glyph is drawn so its hotspot is exactly on the pointer, 1:1, with no spring on the position; on the switch, the dot shrinks into the hotspot and the glyph scales in around it.
- **Prefer the OS for tools that don't morph.** A CSS cursor is drawn by the system compositor and never lags at all. Use it for every tool cursor that doesn't need to animate: `cursor: image-set(url(pen.png) 1x, url(pen@2x.png) 2x) 3 21, url(pen.png) 3 21, crosshair` — 1x and 2x (one resolution is blurry on retina; SVG cursors are rasterized at 1x in Chrome), the hotspot in 1x pixels, a keyword last (without it the declaration is invalid and dropped), at most 32 px (bigger images are ignored on some platforms). `toolCursor("pen")` builds exactly that from the same glyphs. Draw the cursor yourself only where it has to morph or carry live state (a brush-size ring).
- **Grab closes.** `grab` over what can be dragged, `grabbing` from `pointerdown` to `pointerup`, set on the document too so it holds when the pointer outruns the element.
- **Hide the system cursor only where yours is drawn, and only once it is.** `cursor: none` only under a class the script adds after it starts (`.cc-on`), only inside `@media (hover: hover) and (pointer: fine)`. If the script fails or loads late, the system cursor is still there. Never `* { cursor: none }` in a stylesheet.
- **Respect the system cursor where it matters.** Text fields, selects and contenteditable keep the system I-beam (caret placement, IME, autoscroll, the OS cursor-size setting); iframes, embeds, video controls, maps, resize handles and splitters keep theirs (`data-cursor="system"`). Forced colors, touch, pen, `pointer: coarse` and `hover: none` get no drawn cursor at all. Typing hides it (as iPadOS does) and the next move brings it back; leaving the window hides it.
- **Trails are short or absent.** Off by default. When a brand asks for one: only behind the dot (never a highlight, a beam or a tool), the last 110 ms at most, at most 8 samples, tapering from 85% of the dot's width to nothing at 55% of its opacity, gone the moment the pointer stops. No glow, no colour cycling, no particles, never under reduced motion.
- **Pick the surfaces.** The adaptive cursor belongs on a canvas or design tool, a creative or marketing site, a media surface, an iPad-like app. In a dense productivity app (tables, forms, settings), keep the system cursor and good hover states, or scope the drawn one to the one surface that benefits (`cursor({ root: canvas })`).

## The look

The CSS file's defaults are one quiet, neutral foundation, written as tokens: the cursor's ink is the text colour (`--cc-ink`), the dot at 30% (`--cc-dot`, 34% on dark), the highlight at 8% (`--cc-hover`, 11% on dark) and 13% while pressed (`--cc-press`), the beam at 80% (`--cc-beam`). Tool glyphs are 24 px on a 24 grid with a white body, a 1.6 px outline in `--cc-tool-ink` (the dark text colour on both themes, as system cursors are) and a 4.2 px white halo with a 1.5 px soft shadow, so they read on photos, canvases and both themes. Dark mode follows a `.dark` class (or the system setting when the page has no theme class). Override any `--cc-*` on the root you pass to `cursor()`.

## Touch, keyboard and assistive tech

- **Fine pointers only.** `cursor()` does nothing (no layer, no class, no listeners) unless `(hover: hover) and (pointer: fine)` matches and forced colors are off, and it hides itself for any `pointermove` whose `pointerType` isn't `"mouse"`. The CSS file hides the layer under `(hover: none)`, `(pointer: coarse)` and `(forced-colors: active)` as a second guard.
- **The layer is invisible to assistive tech** (`aria-hidden`, no focusable content) and never changes focus, so screen readers and keyboard users see the page as it is.
- **Keyboard focus is not the cursor's job.** Focus rings stay on the controls (interaction-states); the drawn cursor hides while the user types or tabs.
- **OS cursor size.** People who enlarge the system cursor get it back in fields and wherever the drawn one steps aside; for surfaces where that matters, offer a setting to turn the drawn cursor off and remember it.

## Reduced motion

Under `prefers-reduced-motion: reduce` the cursor still adapts (a highlight, a beam, a tool), but every change is instant, the magnet moves no content, the dot doesn't lean and there is no trail. CSS `@media (prefers-reduced-motion)` doesn't stop a script's springs; the runtime checks `matchMedia` on every frame, and so must any cursor motion written by hand.

## Workflow

### 1. Find what makes the cursor feel cheap

```bash
node <this-skill>/scripts/check-cursor-craft.mjs src
```

It lists cursors moved with `left`/`top` (in handlers, React style objects and CSS variables), drawn cursors with no fine-pointer check in the package, `cursor: none` that's global, unscoped, outside a `(pointer: fine)` query or on fields, cursors whose position is transitioned, lerped, tweened or sprung, fixed cursor layers with no `pointer-events: none`, geometry read inside `mousemove`, `cursor: url()` with no keyword fallback, no hotspot or one resolution, `grab` with no `grabbing`, and trails or magnets with no reduced-motion path. `✗` is almost certainly a problem; `?` needs a look in context. `?` findings fold per file; `--all` lists each one. Read every finding before changing anything.

### 2. Write the cursor sheet

Before touching code, write one line per surface: where the drawn cursor runs (the whole app, one canvas, a hero), which targets highlight (and which keep the dot: cards, rows, inline links), which solid buttons get a pad, which text blocks get the beam, which areas get which tool and its hotspot, which tools stay native (`toolCursor`), where the system cursor stays (fields, embeds, resize handles), and whether there is a trail (usually not). Most products need under ten lines. Anything left blank is a default the user will notice.

### 3. Bring in the runtime and the CSS

Copy `scripts/cursor-craft.js` and `scripts/cursor-craft.css` into the project (e.g. `src/lib/`) so it doesn't depend on this skill being installed. The JS is one ES module with no dependencies (about 26 KB of commented source, 9 KB gzipped).

```html
<link rel="stylesheet" href="/lib/cursor-craft.css">
<nav class="toolbar">
  <button aria-label="Move">…</button>                       <!-- buttons highlight by default -->
  <button class="primary" data-cursor-pad="3">Share</button>  <!-- a 3 px glow around a solid fill -->
</nav>
<article data-cursor="text">…</article>                         <!-- the beam, line by line -->
<canvas data-cursor="pen"></canvas>                             <!-- a tool, tip on the pointer -->
<div class="splitter" data-cursor="system"></div>              <!-- the system's col-resize stays -->
<a class="card" data-cursor="dot" href="…">…</a>                <!-- a big target keeps the dot -->
```

```js
import { cursor, toolCursor } from "./lib/cursor-craft.js";

const c = cursor();                                   // no-op on touch, pen, coarse pointers and forced colors
// const c = cursor({ root: canvasArea, magnet: .22, lift: .14, attract: 14, reach: 44 });   scoped and stronger
eraser.style.cursor = await toolCursor("crosshair");  // a native cursor: 1x and 2x, hotspot, fallback, zero lag
```

In a project with its own design system, keep its tokens: map `--cc-ink` to the text colour and set `--cc-hover` to the strength of its quiet hover fill. Inside `.cc-on`, turn quiet buttons' own CSS hover fill off (the highlight is their hover) and, if you like, ease the icon with the highlight's progress: `color: color-mix(in oklab, var(--foreground) calc(var(--cc-p, 0) * 100%), var(--muted-foreground))`.

### 4. Wire it in React (and other frameworks)

The runtime owns one layer appended to the container, the root's `cc-on`/`cc-system` classes, and while a target is highlighted, its (or its `[data-cursor-content]` child's) `translate`, its `--cc-p` and `data-cursor-hover`. Render your markup and attributes yourself and don't render those.

```jsx
function useCursor(ref, opts) {
  useEffect(() => { const c = cursor({ root: ref.current ?? undefined, ...opts }); return () => c.destroy(); }, []);
}

function Editor() {
  const area = useRef(null);
  useCursor(area);
  return (
    <div ref={area}>
      <Toolbar />                                        {/* buttons: nothing to add */}
      <div data-cursor={tool === "pen" ? "pen" : tool === "hand" ? (dragging ? "grabbing" : "grab") : undefined}>
        <Canvas />
      </div>
    </div>
  );
}
```

- After a route change or a big re-render, call `c.refresh()` (or let the next scroll or resize do it): it drops cached rects.
- Vue and Svelte: the same, in `onMounted`/`onMount` with `onUnmounted`/`onDestroy` calling `destroy()`.
- For drawing, read `e.getCoalescedEvents()` for every sample between frames (a 1000 Hz mouse gives 16 per frame) and draw a short `e.getPredictedEvents()` segment at the tip, replaced next frame; a canvas with `getContext("2d", { desynchronized: true })` cuts another frame in Chrome. The cursor's tip and the ink then meet.

### 5. Verify

- **On the pointer.** Move fast in circles over empty space: the dot never trails. In DevTools → Performance, record a few seconds of moving: no Layout events per move, only one Composite per frame. `c.state.drawn` equals the pointer in dot mode.
- **Morph.** Sweep across a toolbar: the highlight takes each button's size and radius and slides between neighbours without overshoot; step slowly 1 px outside a button: the highlight lets go exactly when the button's own `:hover` does.
- **Magnet.** Inside a button, move to its edge: the highlight drifts at most 8 px, the content at most 4 px, and both come home when you leave.
- **Text.** Move down a paragraph: the beam is the line's height and steps line by line; over a heading it's taller. In a field, the system I-beam takes over.
- **Tools.** Draw on the canvas: the ink starts exactly at the pen's tip and stays on it. Press on a grab area: the hand closes, and stays closed while you drag off the element. With a native `toolCursor`, zoom the page to 200%: the cursor is sharp and the hotspot still acts at the tip.
- **The system cursor.** Disable JavaScript: the system cursor is there everywhere. Emulate a touch device, `pointer: coarse`, forced colors: no drawn cursor, no `cursor: none`. Type: the drawn cursor hides; move: it's back. Leave the window: it hides.
- **Reduced motion.** Emulate it: shapes change at once, nothing leans or drifts, no trail.
- **Run the checker again** and report what is fixed and what is left as `?` on purpose.

State what you could not check (Safari on macOS, Firefox, a 120 Hz display, a Windows high-DPI cursor, a real tablet with a mouse), rather than implying it was.

## Edge cases

- **Safari and `caretRangeFromPoint`.** Safari and Chrome have `caretRangeFromPoint`, Firefox and Chrome 128+ `caretPositionFromPoint`; the runtime uses either, and falls back to the element's own line height when there's no caret box (an empty line, an image).
- **iframes.** The parent page gets no `pointermove` while the pointer is over an iframe, so the drawn cursor would freeze at its edge. iframes are system areas by default: the drawn cursor fades and the system cursor shows inside.
- **Native drag and drop.** During an HTML5 drag the OS draws the cursor and pointer events stop; let it (`dragstart` → `c.hide()`, `dragend` → `c.show()`).
- **Pointer lock and canvases that hide the cursor** (games, 3D viewers): use `data-cursor="system"` on them and let their own code decide.
- **Scrolling under a still pointer.** Content moves while the pointer doesn't; the runtime re-hit-tests on scroll, so the highlight leaves a button that scrolls away.
- **Zoomed or scaled containers** (a preview, a slide, CSS `zoom`): pass the scaled element as `container`; the runtime converts screen coordinates into its own pixels.
- **Very large or irregular targets** (a round avatar stack, a pill inside a card): the highlight is the target's rect with its radius; for an irregular shape, point `data-cursor` at a tighter child, or use `data-cursor="dot"`.
- **Hybrid devices.** A touch laptop matches `(hover: hover) and (pointer: fine)` because of its trackpad; a tap sends `pointerType: "touch"`, which hides the drawn cursor until the trackpad moves again.
- **Windows and big cursors.** Windows draws custom cursor images up to 32 × 32 at 100% scaling; keep `toolCursor` at 24–32 px and let `image-set` handle 2×.
- **Many cursor libraries** (mouse-follower, react-animated-cursor, smooth-cursor components) lerp or spring the position by design. Keep them for decoration if the brand wants it, but put a real pointer (the system cursor or a 1:1 dot) on top.

## Runtime reference

```
cursor(opts) → controller        an adaptive cursor; a no-op controller (active: false) on touch, pen, coarse pointers, forced colors
  root        document.documentElement   where it runs: targets inside, .cc-on / .cc-system on it, the system cursor outside
  container   body (or root)             where the layer goes; a scaled container is converted automatically
  size 18     magnet .18 (highlight follows)   lift .1 (content follows)   attract 10 px (lean)   reach 36 px
  pad 0       default highlight padding (data-cursor-pad per target)   maxHighlight [320, 72] for automatic targets
  spring      { stiffness: 520, damping: 46 }   auto true (buttons, [role=button], tabs, options, small links)
  trail       false | true | { life: 110, max: 8 }   system  extra selector for system-cursor areas
  clock       "raf" | "manual" (no listeners: call move, press and frame yourself; for tests and covers)
controller    move(x, y) · press(down) · frame(ms) → still moving · refresh() · hide() · show() · destroy()
              state → { mode: "dot" | "highlight" | "text" | "tool" | "system" | "outside", target, tool, drawn, pointer } · layer · active

toolCursor(name, { size: 24, ink }) → Promise<string>   a CSS cursor value: image-set 1x/2x PNG, hotspot, SVG, keyword
TOOLS       pen · pencil · crop · crosshair · grab · grabbing · move · zoom · eyedropper   { svg, hot: [x, y], fallback }
fine()      (hover: hover) and (pointer: fine) and not forced colors
constants   SPRING { stiffness: 520, damping: 46 } · SIZES { dot: 18, beam: 2, reach: 36, attract: 10, magnet: .18, lift: .1, maxHighlight }
            ALPHA { dot: .3, hover: .08, press: .13, beam: .8 } · TRAIL { life: 110, max: 8 }
Markup      data-cursor="" | "highlight" | "text" | "pen" | "pencil" | "crop" | "crosshair" | "grab" | "grabbing" | "move" | "zoom"
            | "eyedropper" | "dot" | "none" | "system"   data-cursor-pad="3"   [data-cursor-content]
CSS hooks   .cc-on .cc-system .cc-layer .cc-cursor .cc-shape .cc-tool .cc-trail [data-cursor-hover] --cc-p
            --cc-ink --cc-dot --cc-hover --cc-press --cc-beam --cc-tool-ink
```

## Checker reference

```
node scripts/check-cursor-craft.mjs [dirs…] [options]
  --only <rules>   comma separated: position, pointer-media, cursor-none, follow-lag, hit-through,
                   layout-read, cursor-url, grab, reduced-motion
  --json           machine-readable output
  --check          exit 1 when there are ✗ findings (CI, pre-commit)
  --all            list every ? finding instead of folding them per file
```

It reads JS/TS, JSX/TSX, Vue, Svelte, Astro and HTML, CSS/SCSS/Less, `<style>` blocks and styled-components, and skips `node_modules`, build folders, dot-folders, tests, fixtures, stories and minified bundles. It finds drawn cursors by name (`.cursor`, `.cursor-dot`, `follower`, `cursorRef`…), by a cursor-named file that tracks the mouse, by a script that hides the system cursor, and by the common libraries (mouse-follower, react-animated-cursor, smooth-cursor components). Project facts (a fine-pointer check, reduced motion, `grabbing`) are per package, so one guarded cursor in a monorepo doesn't excuse another app's. It knows `matchMedia` and `pointerType` guards, Tailwind's `pointer-fine:` and `cursor-none`, GSAP tweens and `quickSetter`, Framer Motion's `useSpring`, and template-literal cursor values. It is a regex heuristic, not a parser: it can't see a cursor a library draws at runtime from options, it can't tell a decorative follower that trails on purpose from the main cursor, and it reads a whole file as one component. Confirm each finding in context.
