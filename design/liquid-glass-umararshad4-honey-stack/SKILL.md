---
name: liquid-glass
description: "Liquid Glass surfaces and optics"
license: MIT
metadata:
  reviewed: "2026-12-21"
  sources: "Batuhan Karasakal, batuhankarasakal/Skills @ 13b8cc03768e03fa30c6b4f65ff233ab5667dac5, skills/liquid-glass"
---

# Liquid glass

Most glass on the web is `backdrop-filter: blur(20px)` on a box with `rgba(255,255,255,.1)`. It looks like frosted plastic, not glass: nothing bends, the edge is a hard line, and the highlight is a static white border. It also breaks in use. The tab bar was designed over the hero photo, so its white labels vanish when a white product shot scrolls under them. The modal blurs the whole screen and the page stutters on a phone. The "liquid" version from a CodePen is turbulence noise that wobbles everything behind it, text included, and only works in Chrome, so in Safari the bar is see-through with labels floating on the content. The specular highlight jumps with every `mousemove` and keeps sweeping for people who asked for less motion. Someone who turned on Reduce transparency still gets a see-through bar.

This skill makes glass a material with rules: **it bends what's behind it at the edge (and only at the edge), its tint is exactly as strong as the text on it needs, it switches with what's behind it, it never covers more than it has to, and every browser and setting gets a version that still reads.**

## The material

| Layer | What it does | Numbers |
| --- | --- | --- |
| Refraction | The backdrop is sampled from further inside the shape near the edge, so straight lines behind it curve into the rim and the edge magnifies, like a drop of water. Flat in the middle | bezel **0.6–0.9 × the radius** on capsules and panels (16–24 px), **≤ 0.55 ×** on circles so their middle stays flat, depth (thickness) ≈ bezel, n = **1.5**; the bend peaks at ~0.42 × depth right at the edge and falls to a seventh of that by 40% of the bezel |
| Lens (optional) | The middle magnifies too: a linear field that samples towards the centre | `magnify` **1.2–1.5**, for fixed-size lenses: a loupe, a slider thumb |
| Chromatic edge | Red bends least, blue most, so the rim shows a hair of colour fringing | `chroma` .1–.15 of the bend, capped at **1.5 px** apart |
| Frost and vibrancy | A small blur under the bend, and saturation so the colours behind come through rich instead of grey | blur **1–3 px** with refraction, **12–16 px** in the blur-only fallback; saturate **150–180%** |
| Tint | Light glass (white) over bright content, dark glass (near black) over dark content, with an alpha just strong enough for the text | α from `tintFor()` for **4.5:1** (3:1 for icons and text ≥ 24 px), clamped to **.16–.78**; tone switches past 0.5 ± **0.08** luminance; eases **280 ms** `cubic-bezier(.2,0,0,1)` |
| Rim highlight | A thin ring, brightest on the side facing the light and again, softer, on the far side | **1.25 px**; far side 55% of the near side; strength .45–1 by the pointer's distance, `e^(−d/240 px)` |
| Bevel | Light catching the inner edge on the lit side, a faint shade opposite, a soft inner glow | 2 px offset, 3 px blur; glow 16 px at 28% (10% on dark glass) |
| Lift | A soft shadow separating it from the content | `0 10px 30px -10px` at 22% (45% on dark), plus a 0.5 px edge |
| Light source | Pointer on hover-capable devices, the tilt on phones, a fixed angle otherwise | follows with a **90 ms** exponential ease; rests at **−40°** (from the upper left); unwrapped so it never spins the long way |
| Morph | A glass button grows into its panel (and back) by animating its real width, height and radius; the lens follows the edge every frame | open **460 ms** `cubic-bezier(.32,.72,0,1)`, close **340 ms** `cubic-bezier(.4,0,.2,1)`; content in from 35% of the open over 220 ms, out in 100 ms before the close |

Every number above is the runtime's and the CSS file's default.

### By component

| Component | Shape | Glass settings |
| --- | --- | --- |
| Tab bar | A capsule, 56–62 px tall, radius = height / 2, 4 px inside padding, a separate round search button beside it | bezel 22–26, depth 22–30 (the search circle 16); the selected tab is a fill (7% black / 14% white), concentric (radius 25 inside 29) |
| Toolbar | A capsule 44–48 px tall, items 40 px, 1 px separators at 16% | bezel 18–22; its buttons and pills sample and switch tone **together** |
| Icon button | A circle, 40–44 px (44 on touch) | bezel 10–12 (about half the radius: a bezel that fills the circle turns it into a fisheye that smears one detail across the button), depth 16 |
| Floating action → panel | A 52 px circle that becomes a 240–320 px panel with a 24–28 px radius | bezel 20–24; frost 2–3 px so a menu over a photo reads |
| Menu, popover | Radius 20–26, rows 40–44 px with a 12–14 px radius (concentric) | the panel is glass; the rows' hover is a fill |
| Lens, slider thumb | A circle 40–140 px | clear tint (≤ 4%), blur 0, `magnify` 1.3–1.5 |

Glass is for the controls that float over content. Never put it on content itself (cards in a list, article text, table rows), on a whole page or a full-screen layer, or on something that sits on an opaque surface (it would just be a grey box with extra cost).

Out of scope here, and owned by sibling skills: menus and popovers opening from their trigger in general (surface-morph; this skill's `morph()` is the material's own shape change), sliding selection indicators in tab bars and segmented controls (smooth-state), press and focus states on glass buttons (interaction-states: the press here is its `.97` scale on the glass), dark mode switching (theme-switch), and condensing headers and edge fades (scroll-craft).

### Display sizes

On a cover video, a slide or a TV (controls over ~90 px tall on screen), keep the product's sizes and zoom the whole UI rather than scaling the glass by hand (the runtime measures in CSS pixels and the filter follows CSS zoom), slow every duration by about 1.5× and keep the easings. A morph at display size opens in ~690 ms; a tone change eases in ~420 ms.

## The optics

The refraction is one displacement map per glass, built from the shape. The steps (all in the runtime, `offset()` and `profile()` expose them):

1. **Distance to the edge.** For a rounded rectangle of radius R, inside a corner square the distance to the edge is `R − |p − c|` (c is the corner's arc centre) and the inward normal is `(c − p) / |c − p|`; along a straight edge it is the distance to that edge and the normal is perpendicular. That is the signed distance field of the shape.
2. **The bezel.** Over the first `bezel` pixels the surface rises as a convex squircle, `h(t) = depth · (1 − (1 − t)⁴)^¼` with `t = d / bezel`: vertical at the edge, flat (zero slope) where it meets the top, so the bend fades out without a visible line.
3. **Snell's law.** A ray from the eye arrives vertically, meets the surface at `θi = atan(h′(d))`, refracts to `θt = asin(sin θi / n)`, and crosses the glass's height at `θi − θt` from vertical. It reaches the page `offset(d) = h(d) · tan(θi − θt)` pixels towards the centre. Sampling from there is what makes lines curve into the rim.
4. **The map.** Channels encode the sampling offset: `R = 128 + 127·dx / max`, `G = 128 + 127·dy / max`, with `max` the peak offset; `feDisplacementMap scale = 2·max` turns them back into pixels. The map is drawn at up to 2× device pixels.
5. **Nine tiles.** The field only depends on the corner geometry and the distance to an edge, so the map is four R × R corner images, four 2 px edge strips stretched along their edge, and a neutral grey flood in the middle, merged with `feMerge`. A resize or a morph moves tiles; nothing is redrawn or decoded per frame. During a morph the corners drawn for the starting radius are scaled to the current one.
6. **The pass.** `feGaussianBlur` (edges duplicated, so the blur never pulls in transparency) → `feColorMatrix saturate` → `feDisplacementMap` (three of them for the chromatic edge, one channel each, recombined with `screen`). Applied as `backdrop-filter: url(#lg-N)` on the element, under its tint.

The lens adds a linear field, `offset = −(p − centre) · (1 − 1/m)`, drawn as a 64 px image stretched to the box and applied as its own displacement pass before the rim's, so the magnified middle stays free of colour fringes and only the rim splits red from blue.

The tint math: composite the tint over the backdrop in sRGB (as browsers blend), `c = α·tint + (1 − α)·backdrop`, convert to luminance, and find the smallest α where `(L1 + .05) / (L2 + .05)` reaches the target against the text. The backdrop is sampled on a 5 × 3 grid inside the glass (inset from the corners): `elementsFromPoint`, then an `<img>`/`<video>`/`<canvas>` pixel (object-fit and object-position honoured, CORS permitting), a `data-lg-luminance` / `data-lg-tone` hint, or the first opaque background colour. The tone comes from the mean; the alpha from the bad end of the samples at the 85th percentile (the darkest under dark text, the brightest under light text), so one stray highlight doesn't fog the whole bar.

## The style

- **Bend at the edge, stay clear in the middle.** The rim is where glass reads as glass: lines curving into it, a magnified sliver of what's just outside. The middle stays undistorted so the labels on it and the content under it stay calm. Turbulence noise is not refraction: it wobbles everything, including text, and nothing happens at the edge.
- **Bend what's behind, never the label.** The displacement goes on `backdrop-filter`. `filter: url(#…)` on the element bends its own text and icons and leaves the page straight.
- **Frost a little, saturate a lot.** With refraction, 1–3 px of blur is enough to calm detail behind the text; more hides the bend. Saturation at 150–180% keeps colour behind glass rich instead of milky. The blur-only fallback has nothing else to sell the material, so it gets 12–16 px.
- **The tint is a number, not a taste.** Size it with `tintFor()` for 4.5:1 against the worst content that can sit behind the text, not against the screenshot. Over a calm sky that's ~16%; over surf and white trams it's 50% or more. Clamp between .16 (so it still reads as a surface) and .78 (so it still reads as glass). Never ship a fixed 10% tint with white text.
- **Light glass or dark glass, chosen by what's behind.** Bright content gets white glass with dark text, dark content gets near-black glass with light text. Switch past 0.5 ± 0.08 mean luminance (hysteresis, so a mid-grey photo doesn't make it flicker) and ease the switch over 280 ms. A toolbar's buttons and pills sample together and switch together; one bar never shows two tones. Separate groups (a back button on the left over a dark hillside, Share on the right over the sky) decide on their own.
- **The light has a direction.** The rim is brightest where the light comes from and dimmer on the far side, the inner bevel catches it on the lit side. On a mouse the light comes from the pointer, on a phone from the tilt, otherwise from the upper left (−40°). It follows with a 90 ms ease, never jumping to each event, and its strength falls off with the pointer's distance.
- **Highlights are white light, added.** The rim is drawn with `mix-blend-mode: plus-lighter` in white at the highlight's strength, so it brightens what's behind instead of painting a grey line over dark content.
- **Corners are concentric.** Anything inside glass takes the outer radius minus the padding (a 29 px bar with 4 px padding holds 25 px tabs). A square selection inside a capsule looks pasted on.
- **Selection is a fill, never more glass.** Glass inside glass can't see the page: in Chrome the outer one is a backdrop root, so the inner one samples only the outer tint and looks flat, at twice the cost. Draw the selected tab, the hovered row and the pressed segment as a translucent fill (7% black on light glass, 14% white on dark).
- **Nothing that contains glass fades, filters or masks.** `opacity < 1`, `filter`, `mask`, `mix-blend-mode` or `clip-path` on a parent make it a backdrop root too: the glass inside goes blank while the parent fades in, then pops. Fade the glass element itself, or move the parent with `transform`.
- **Morph the box, never scale it.** A glass button becomes its panel by animating width, height and border-radius from its own corner (anchor it with `right`/`bottom` so it grows up and left into the screen). Scaling would squash the content and stretch the lens. The icon rotates out in the first 180 ms, the content fades in from 35% of the way, and leaves 100 ms before the close starts.
- **Small surfaces, few of them.** Refraction costs a filter pass over every pixel of the glass every frame anything behind it moves (three with the chromatic edge). Keep each glass under ~15% of the viewport and all of it under ~35%; past that the runtime drops the largest to the blur fallback. Four or five floating controls on a screen is plenty. Never on a page, a full-screen scrim or a sidebar that runs the full height.
- **The filter never animates.** Changing the blur radius or the map's scale re-renders the filter at each step and stutters in Safari. Animate the tint, the colour, the highlight and the box; keep the filter fixed. No `transition: all` on glass.
- **Weak devices get the cheaper glass.** With 4 cores or fewer, 4 GB of memory or fewer, or Save-Data on, the chromatic edge is off (one displacement pass instead of three). The bend stays.
- **Every browser gets something that reads.**
  - Chromium: refraction (url() in `backdrop-filter`).
  - Safari, Firefox: `blur()` + `saturate()` with the same tint; Safari before 18 needs `-webkit-backdrop-filter`.
  - No `backdrop-filter` at all: an opaque surface (`--lg-solid`), never a see-through one.
  - `prefers-reduced-transparency: reduce`: opaque, no filter, the rim at half strength.
  - `prefers-contrast: more`: opaque with a 1 px edge, no highlights.
  - `forced-colors: active`: `Canvas` and `CanvasText` with a border.
  - `prefers-reduced-motion: reduce`: the light stops following and rests at −40°, morphs and tone changes are instant.
- **Readable in a screenshot is not enough.** Check the glass over the brightest and the darkest thing that can scroll under it, and over a busy photo. If the content behind is user-generated (photos, maps, video), it will eventually be the worst case.

## Workflow

### 1. Find the glass that doesn't hold up

```bash
node <this-skill>/scripts/check-liquid-glass.mjs src
```

It lists translucent glass with text and too little tint, backdrop filters on pages and full-screen layers, url() refraction with no blur fallback, missing `-webkit-` prefixes and missing `@supports` fallbacks, packages with no `prefers-reduced-transparency`, pointer and tilt highlights that ignore reduced motion (and tilt that never asks iOS for permission), blur radii that animate, glass nested in glass, glass inside fading or filtered parents, and turbulence "liquid" filters. `✗` is almost certainly a problem; `?` needs a look in context. Read every finding before changing anything.

### 2. Decide which surfaces are glass

List the floating controls (tab bar, toolbar, navigation bar, floating buttons, menus, media controls) and, for each, what can scroll or play under it: photos, maps, video, white product shots, dark mode content. Those, and only those, are glass. Everything else is an opaque surface. For each glass surface write its shape (height, radius, padding), its group (which buttons switch tone together) and its worst backdrop.

### 3. Bring in the runtime and the CSS

Copy `scripts/liquid-glass.js` and `scripts/liquid-glass.css` into the project (e.g. `src/lib/`) so it doesn't depend on this skill being installed. The JS is one ES module with no dependencies (about 28 KB of commented source, 10 KB gzipped); the CSS holds the tint, the highlight, the bevel and every fallback.

The CSS reads tokens: `--lg-tint-light`, `--lg-tint-dark` (RGB triplets), `--lg-ink`, `--lg-ink-dark`, `--lg-solid`, `--lg-solid-dark`, `--lg-blur`, `--lg-saturate`, `--lg-rim`. Map them to the design system's colours. Without the runtime the same CSS gives the blur fallback with a fixed tint (`--lg-alpha`, default .36) and a fixed light.

In Tailwind, keep the material in the CSS file (`.lg` with `@apply` for spacing only): Tailwind's `backdrop-blur-*` can't express the url() filter, the registered properties or the fallbacks. For blur-only glass in Tailwind, make the opaque version the default: `bg-background/95 supports-[backdrop-filter]:bg-background/60 backdrop-blur-md`.

### 4. Wire it

```js
import { glass, light, adapt, morph } from "./lib/liquid-glass.js";

const bar = document.querySelector(".tab-bar"), search = document.querySelector(".tab-search");
glass(bar, { bezel: 22, depth: 22 });                 // refraction where it renders, the CSS blur elsewhere
glass(search, { bezel: 22, depth: 22 });
adapt([bar, search]);                                 // one tone for the group, tint sized for 4.5:1
light(".lg");                                         // the rim follows the pointer, or the tilt on phones

const toolbar = [...document.querySelectorAll(".toolbar .lg")];
toolbar.forEach(el => glass(el, { bezel: 18, depth: 18 }));
adapt(toolbar, { within: document.querySelector("main") });   // sample only the content, not other overlays

fab.addEventListener("click", () => {
  const open = fab.dataset.open !== "true";
  fab.dataset.open = String(open);
  morph(fab, open ? { width: 280, height: menu.offsetHeight, radius: 26 } : { width: 52, height: 52, radius: 26 }, { back: !open });
});
enableMotion.addEventListener("click", () => light.request());  // iOS asks before it hands out the tilt
```

```html
<nav class="tab-bar" aria-label="Sections">
  <a class="tab" aria-current="page"><span class="lg-fill"></span><svg>…</svg>Library</a>
  <a class="tab"><svg>…</svg>For you</a>
</nav>
<button class="tab-search" aria-label="Search"><svg>…</svg></button>
```

- `glass()` adds `.lg`, sets `data-lg-mode` (`refract`, `blur` or `solid`) and, in refract mode, an inline `backdrop-filter: url(#lg-N)`. A ResizeObserver keeps the tiles on the box.
- `adapt()` samples on scroll and resize, once per frame. Content that changes without scrolling (a carousel, a video, a map pan) calls `ctrl.update()` itself. Give images `crossorigin="anonymous"` (and the server CORS headers) so their pixels can be read; tainted images fall back to `data-lg-tone="dark|light"` or `data-lg-luminance="0.3"` on the element or a parent.
- `morph()` returns the Animation; it commits the final size on finish. Fade the panel's content yourself (opacity, from 35% of the duration).

**React** (and other frameworks): the runtime owns the element's `.lg` class, `data-lg-mode`, `data-lg-tone`, `--lg-alpha`, `--lg-angle`, `--lg-spec` and its inline `backdrop-filter`. Don't render those from props.

```jsx
function TabBar({ children }) {
  const bar = useRef(null), search = useRef(null);
  useLayoutEffect(() => {
    const a = glass(bar.current, { bezel: 22, depth: 22 }), b = glass(search.current, { bezel: 22, depth: 22 });
    const tone = adapt([bar.current, search.current]), off = light([bar.current, search.current]);
    return () => { a.destroy(); b.destroy(); tone.destroy(); off(); };
  }, []);
  return <><nav ref={bar} className="tab-bar">{children}</nav><button ref={search} className="tab-search" aria-label="Search">…</button></>;
}
```

- After a route change or a list re-render under the glass, call the `adapt` controller's `update()` (or let the next scroll do it).
- Vue and Svelte: the same, with a template ref (`ref="bar"`, `bind:this`) in `onMounted` / `onMount`.

### 5. Verify

- **Over the worst content.** Scroll the brightest and the darkest content under every glass surface (a white product shot, a night photo, surf). Text on it holds 4.5:1 at every point: screenshot and measure, or log `ctrl.alpha` and `ctrl.tone`. The tone switches once per transition, never flickers over mid-grey.
- **The bend.** In Chrome, drag a straight line (a table border, a photo edge) slowly under the glass: it curves into the rim smoothly, with no seams at the corners (the tiles meet) and no displacement in the middle. `getComputedStyle(el).backdropFilter` reads `url("#lg-…")` and `el.dataset.lgMode` is `refract`.
- **Safari and Firefox.** `data-lg-mode="blur"`, the glass is frosted with the same tint, never see-through; on iOS 17 too (the prefixed property).
- **Settings.** Emulate `prefers-reduced-transparency: reduce`, `prefers-contrast: more`, `forced-colors: active` and `prefers-reduced-motion: reduce` (DevTools → Rendering). The surfaces turn opaque, keep their text, and the light stops following.
- **Performance.** Record a scroll in DevTools → Performance on a throttled CPU (4×): no long frames from "Paint" or "Composite" under the glass. Count the refracting surfaces and their area (each under 15% of the viewport). Turn on Rendering → Paint flashing: only the glass and what moves under it repaint.
- **Morph.** Open and close the panel: the shape grows from its corner, the rim's bend follows the edge on every frame (no frame without refraction), the content arrives after the shape and leaves before it, and nothing scales.
- **Run the checker again** and report what is fixed and what is left as `?` on purpose.

State what you could not check (a real iPhone and its tilt, Safari before 18, a low-end Android, Windows' transparency setting), rather than implying it was.

## Edge cases

- **Text that must sit on clear glass** (a media player over video, a map's controls): keep the clear tint and put a soft dimming layer under the glass only where the text is, or let `adapt()` raise the alpha; never drop below 4.5:1 to keep it pretty.
- **Content you can't read pixels from** (cross-origin images without CORS, video from another origin, iframes, WebGL without `preserveDrawingBuffer`): mark the region with `data-lg-tone` or `data-lg-luminance`, or pass `sample: () => [your numbers]` to `adapt()`. One image without CORS taints any canvas it's drawn into, and every read after it fails; the runtime remembers that image and starts a clean canvas, so the rest keep sampling.
- **Scroll containers.** Glass inside a scroller samples what's under it in the viewport, which is right; pass `within` so it ignores overlays and other layers above.
- **Sticky headers.** A glass header over a list is a bar: keep it short (44–56 px), and when it condenses (scroll-craft), animate its height, not a scale, and call `ctrl.update()` from the same frame.
- **Glass over glass is sometimes unavoidable** (a menu opening over a glass toolbar). The menu then samples the toolbar, not the page. Offset it so it doesn't overlap, or accept the flatter look for the overlap; never give the menu's rows their own backdrop filter.
- **Very small glass** (under ~32 px) can't show a bend; use `{ refract: false }` and let the blur fallback carry it.
- **Rounded rectangles with a small radius** get a bezel no wider than the radius, so a 12 px card corner bends only in a 12 px band. Glass reads best on capsules and generous radii (20 px and up).
- **Non-rounded shapes** (a blob, a notch) aren't covered by the nine tiles; draw your own map with `profile()` and the shape's distance field, and use it as the feImage of the same filter.
- **Printing.** `@media print` should drop the filter and the tint (most browsers don't print backdrop filters anyway).
- **Screenshots and server-side rendering.** Before the runtime runs, the element has the CSS blur fallback, which is a correct first paint. Don't hide glass until the script loads.
- **Dark mode.** The tone follows the content behind the glass, not the theme: dark glass over a light photo in dark mode is still wrong. Set the theme's tokens (`--lg-tint-dark`, `--lg-ink-dark`) and let `adapt()` decide.

## Runtime reference

```
glass(el, opts) → controller { el, id, mode, update(), set(opts), destroy(), options }
  bezel 20   depth 16   ior 1.5   blur 2   saturate 1.6   chroma .12   fringe 1.5 (px cap)
  magnify 1 (> 1 adds the lens)   res 0 (map pixels per CSS px; 0 = devicePixelRatio, up to 2)
  budget .35 (share of the viewport refraction may use)   refract true   mode: force "refract" | "blur" | "solid"

light(targets = ".lg", { source: "auto" | "pointer" | "tilt" | "none", angle: -40, strength: .75, follow: 90 }) → off()
light.request() → Promise<"granted" | "denied">   call from a tap, for iOS's orientation permission
setLight(el, angleDeg, strength)                    set the highlight yourself (a scrubbed demo, a 3D scene)
aim(el, { x, y } | { beta, gamma }) → { angle, strength }

adapt(el | els, { within, band .08, target 4.5, min .16, max .78, quantile .85, cols 5, rows 3, sample }) → { tone, alpha, update(samples?), destroy() }
sample(el, { cols, rows, within }) → luminances      luminanceAt(x, y, skip) → luminance
decide(samples, currentTone, opts) → { tone, alpha, mean, worst }
tintFor(backdropL, textL, tintL, target = 4.5) → alpha     luminance([r, g, b])     contrast(L1, L2)

morph(el, { width, height, radius } | element, { duration, easing, back }) → Animation
offset(d, { bezel, depth, ior }) → px     profile({ bezel, depth, ior }) → { at, max, get(d) }
support() → { backdrop, refraction, reducedTransparency, reducedMotion, moreContrast, forcedColors, weak }
T { tone 280, light 90, morph 460, morphBack 340 }   EASE { tone, morph, morphBack }   DEFAULTS   controllers

CSS hooks: .lg, .lg-clear, .lg-fill, .lg-muted, [data-lg-mode="refract|blur|solid"], [data-lg-tone="light|dark"],
           --lg-angle, --lg-spec, --lg-alpha (registered, so they ease), --lg-tint-light, --lg-tint-dark, --lg-ink,
           --lg-ink-dark, --lg-solid, --lg-solid-dark, --lg-blur, --lg-saturate, --lg-rim, --lg-ease
Markup hooks: data-lg-tone and data-lg-luminance on content (sampling hints), data-lg-ignore (never sampled)
```

Refraction needs Chromium (url() filters in `backdrop-filter`); `support().refraction` is the engine check the runtime uses. Registered custom properties (`@property`) need Chrome 85, Safari 16.4, Firefox 128; without them the tint and highlight change without easing. CSS `sin()`/`cos()` in the bevel need Chrome 111, Safari 15.4, Firefox 108.

## Checker reference

```
node scripts/check-liquid-glass.mjs [dirs…] [options]
  --only <rules>   comma separated: contrast, huge-area, fallback, reduced-transparency, motion,
                   animated-blur, glass-on-glass, backdrop-root, fake-refraction
  --json           machine-readable output
  --check          exit 1 when there are ✗ findings (CI, pre-commit)
  --all            list every ? finding instead of folding them per file
```

It reads CSS/SCSS/Less, `<style>` blocks, styled-components and `css` templates, JS/TS, JSX/TSX, Vue, Svelte, Astro and HTML, resolving SCSS nesting and `@media` context. It finds glass in backdrop-filter rules, Tailwind's `backdrop-*` utilities, inline styles and style objects set from script (`backdropFilter`, `setProperty`). It skips `node_modules`, build folders, dot-folders, tests, stories and minified bundles. Project facts (a `prefers-reduced-transparency` rule, an `@supports` fallback, autoprefixer, `adapt()`) count per package, so one example in a monorepo doesn't excuse the others; this skill's own `liquid-glass.css` counts as the fallbacks it contains. It is a regex heuristic, not a parser: it can't see what's actually behind a surface, styles a component library applies, or tints computed at runtime. Confirm each finding in context.
