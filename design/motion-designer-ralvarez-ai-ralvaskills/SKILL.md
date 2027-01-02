---
name: motion-designer
version: 1.4.1
description: Cross-surface motion systems and web animation design - surface-to-tooling matrix (CSS/WAAPI, Canvas 2D, motion/react, anime.js, GSAP, Remotion, Manim), motion tokens, compositor budgets, SVG/scroll choreography, View Transitions and WCAG 2.2 reduced-motion gates. Use when choosing a motion stack, designing tokens or sandboxes, or reviewing motion accessibility.
---

# Motion designer

Chooses the smallest motion tool that fits each surface, defines reusable timing tokens, and
enforces compositor-first performance and reduced-motion accessibility before any dependency enters a
repo. Defers UI interaction budgets to [ui-ux-architect](../ui-ux-architect/MOTION.md),
frame-deterministic video rendering to [remotion-architect](../../frameworks/remotion-architect/SKILL.md),
and math/diagram clips to [manim-architect](../../frameworks/manim-architect/SKILL.md). Companion skills:
[explainer-designer](../../media/explainer-designer/SKILL.md), [svg-designer](../../media/svg-designer/SKILL.md),
[mockup-kit](../mockup-kit/SKILL.md) and [docs-architect](../../workflows/docs-architect/SKILL.md).
CSS and ADR skeletons live in [RECIPES.md](RECIPES.md), detailed web/SVG/Canvas patterns in [PATTERNS.md](PATTERNS.md), and library baselines/licenses in [STACK.md](STACK.md).

## 1. Scope motion tooling by surface

Pick **one** motion tool per surface and record the boundary in an ADR (`docs-architect`) so
video libraries never leak into static renderers and heavy engines stay out of small UIs:

| Surface | Default choice | Switch criterion |
| --- | --- | --- |
| Static posts, cards, PDFs | Zero animation libraries | Never animate; render deterministic stills only |
| App UI states, dialogs, routes | CSS transitions, `@starting-style`, View Transitions API (with reduced-motion gate, see §6), WAAPI | Add `motion/react` only for coordinated exits, shared layout or drag gestures (`ui-ux-architect/MOTION.md`) |
| Brand site SVG and hero timelines | CSS first | Pick at most one JS engine: `anime.js` or `GSAP`, never both; see [STACK.md](STACK.md) for versions, licenses and stability notes |
| Interactive Canvas 2D hero and diagram scenes | Native Canvas 2D + `requestAnimationFrame` | Cap DPR at 2, auto-pause via `IntersectionObserver` + `visibilitychange`, clamp `dt` on resume, expose deterministic `?freeze=<t>` render seam; move to WebGL/Three.js only for real 3D shaders or meshes |
| Vertical social reels, animated stories | `remotion-architect` (React + TS) + `ffmpeg` | Use `ffmpeg` alone for simple push-ins and crossfades on stills |
| Technical/math explainers | `manim-architect` offline clips inside Remotion | Keep Manim offline; do not ship Python runtimes in web pipelines |

## 2. Motion tokens and choreography grammar

- **Semantic duration tokens.** Define named custom properties instead of scattering raw
  milliseconds: `--motion-instant` (80-100 ms), `--motion-fast` (120-160 ms),
  `--motion-base` (200-280 ms) and `--motion-slow` (360-500 ms).
- **Named easing tokens.** Pair `--ease-enter` (decelerating ease-out), `--ease-exit`
  (accelerating ease-in, shorter than entrance), `--ease-move` (ease-in-out) and `--ease-snap`
  (crisp technical curve for mechanical or industrial brands).
- **Match brand personality.** Hardware/technical products fit sharp snaps and linear wipes;
  editorial or tactile brands fit calmer ease-outs or damped springs with low overshoot.
- **Bound travel and stagger.** Keep UI movement to 4-16 px, scale from `0.95` (never `0`),
  and total first-load stagger under 400 ms so users never wait for copy to arrive.
- **Tactile press detents and CSS springs.** Pair immediate pointer press feedback
  (`:active { transform: scale(0.97); }`, gated on `no-preference`) with CSS `linear()` spring
  curves for tactile settle without JS, and keep hover and click selection decoupled
  (`active = hovered ?? selected`).

## 3. Compositor-first performance rules

- **Compositor-only (GPU-composited) properties:** `transform` and `opacity` (matches
  [ui-ux-architect/MOTION.md](../ui-ux-architect/MOTION.md)). Default here for every continuous
  or large-surface animation.
- **Paint-only (no layout, main-thread repaint) properties:** CSS `clip-path` (repaints in
  Firefox and for SVG `<clipPath>` or `path()` shapes) and SVG `stroke-dashoffset` /
  `stroke-dasharray` (repaints on the main thread every frame across browsers). Reserve them
  for small, profiled surfaces so large SVGs do not trigger mobile paint storms.
- **Ban layout-thrashing animations.** Never animate `width`, `height`, `top`, `left`,
  `margin` or `padding`, and never write `transition: all` (name exact properties).
- **Be stingy with `will-change` and filters.** Apply `will-change` only to an element with
  measured jank and clear it after settling; avoid animating large blurs or `backdrop-filter`
  surfaces on mobile GPUs.
- **Stay interruptible.** Prefer CSS transitions or WAAPI over uninterruptible keyframes for
  user-triggered states so rapid toggles reverse smoothly from the current frame.
- **Scroll-linked opacity ban.** Reserve `opacity` fade-ins for one-shot reveals
  (`IntersectionObserver`, settling at `1`). Scroll-linked CSS (`animation-timeline: view()` /
  `scroll()`) must animate `transform`, `clip-path`, or `stroke` only, because mid-scroll
  translucent text fails WCAG contrast checks in axe.

## 4. SVG, scroll-driven, View Transitions, Canvas 2D and polish patterns

Keep final states in HTML, never scroll-jack, and progressively enhance only where reduced motion allows. Full implementation rules live in [PATTERNS.md](PATTERNS.md):

- **SVG and scroll-driven CSS:** `pathLength="1"` buffered stroke draws, `transform-box: fill-box; transform-origin: center;`, `animation-timeline`/`animation-range` after `animation` shorthand (`entry 0% entry 100%`, never text `opacity`), and `IntersectionObserver` scroll-step cross-coupling ([PATTERNS §1](PATTERNS.md#1-svg-and-scroll-driven-motion)).
- **React SSR and `LazyMotion`:** `<MotionConfig reducedMotion="user">`, async `domMax` outside the entry chunk, no SSR `initial={{ opacity: 0 }}` ([PATTERNS §2](PATTERNS.md#2-bundle-safe-react-motion-and-ssr)).
- **Scoped and MPA View Transitions:** isolate local updates with `html[data-vt="local"]` and use `@view-transition { navigation: auto; }` on static multi-page sites ([PATTERNS §3](PATTERNS.md#3-scoped-and-mpa-view-transitions)).
- **Canvas 2D lifecycle:** DPR `<= 2`, offscreen/hidden auto-pause, clamped `dt <= 0.05 s`, reduced-motion static frame, `?freeze=<t>` seam, Pause/Replay when > 5 s ([PATTERNS §4](PATTERNS.md#4-interactive-canvas-2d-scene-lifecycle)).
- **Native accordions, pulse paths and instrument polish:** `<details>::details-content` with `interpolate-size: allow-keywords`, `ResizeObserver`-measured connectors, and fine-pointer specular rims, `<= 2.5deg` tilt, `<= 4px` magnetic CTAs and SSR-plain odometers ([PATTERNS §5-6](PATTERNS.md#5-native-accordions-and-svg-pulse-paths)).

## 5. Pure-CSS motion sandboxes before dependencies

- **Prototype before installing packages.** Before pulling a JS animation library into a viewer
  or app, build a zero-dependency CSS sandbox inside `mockup-kit` or the review hub.
- **Required sandbox controls.** Include selectable preset tabs, a replay button (re-trigger
  via key/class reset), an explicit reduced-motion toggle, and live readout of the active
  duration and easing tokens.
- **Final state first.** Markup must carry the readable settled state so information never
  depends on an animation finishing.

## 6. Accessibility and video frame-0 gates

- **Honor `prefers-reduced-motion: reduce`.** Remove travel, zoom, parallax and autoplay; keep
  at most a short opacity change or instant cut. Pair `animation-duration: 0.01ms` with
  `animation-iteration-count: 1` (otherwise `infinite` loops flicker rapidly, risking WCAG
  2.3.1) and set `scroll-behavior: auto`.
- **Gate View Transitions explicitly.** `document.startViewTransition()` still animates
  `::view-transition-*` under `prefers-reduced-motion: reduce` unless suppressed via CSS
  (`::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) { animation: none; }`)
  or a JS `matchMedia('(prefers-reduced-motion: reduce)')` check that skips `startViewTransition`.
- **Avoid `!important` in sandbox overrides.** Opt motion presets **in** via
  `@media (prefers-reduced-motion: no-preference)` plus `:not([data-motion-reduced='true'])`
  (or `@layer`) so later preset selectors never override reduced-motion rules.
- **WCAG 2.2.2 and 2.3.1.** Any autoplaying motion lasting longer than 5 s needs a pause, stop
  or hide control; nothing may flash more than three times per second.
- **Video frame-0 legibility.** On reels and video compositions, keep the opening hook and
  subject at `opacity: 1` on frame 0 so platform thumbnails and covers never render blank.
  Always pair video with burned-in captions or a `.vtt` track.

## 7. Review checklist

| Check | Pass criteria |
| --- | --- |
| Surface ADR | One motion tool assigned per surface; no library leaked into static renderers |
| Zero `transition: all` | Grep finds no `transition: all` or `transition-all` |
| Compositor-first | Continuous/large motion uses `transform` and `opacity`; `clip-path` and `stroke-dash*` are scoped to small, profiled paint-only effects; no layout properties |
| Reduced motion | Both OS emulation and sandbox toggle drop movement without `!important`; `0.01ms` pairs with `animation-iteration-count: 1` and `scroll-behavior: auto`; View Transitions gated |
| Interruptibility | Rapid hover/toggle/close reverses cleanly without snapping or blocking input |
| Frame-0 & captions | Frame-0 still shows readable hook; video ships burned-in captions or `.vtt` |
| Autoplay > 5 s | Visible pause/stop/hide control present; muted by default |
| Scroll-linked contrast | `animation-timeline: view()` / `scroll()` animates transform/clip/stroke only, never text opacity |
| Canvas 2D scenes | DPR <= 2, offscreen/hidden auto-pause, clamped `dt`, reduced-motion static frame, `?freeze` seam |

## Cross-skill ties

- [ui-ux-architect](../ui-ux-architect/MOTION.md) - INP/CLS/frame-time budgets and React
  interaction patterns (`motion/react`).
- [remotion-architect](../../frameworks/remotion-architect/SKILL.md) - frame-deterministic
  video compositions and MP4 rendering.
- [manim-architect](../../frameworks/manim-architect/SKILL.md) - offline math/diagram clips for explainers.
- [explainer-designer](../../media/explainer-designer/SKILL.md) - teaching-video structure and cues.
- [svg-designer](../../media/svg-designer/SKILL.md) - clean SVG geometry and `viewBox` prep before
  animating vectors.
- [mockup-kit](../mockup-kit/SKILL.md) - preview pages for motion sandboxes.
- [docs-architect](../../workflows/docs-architect/SKILL.md) - surface-scoping ADR records.

## Out of scope

- Remotion API details, Zod props, or encoding flags: use `remotion-architect`.
- Detailed INP, LCP, CLS and optimistic-UI budgets: use `ui-ux-architect/MOTION.md`.
- Manim scene scripting and narration pacing: use `manim-architect` and `narration-writer`.
