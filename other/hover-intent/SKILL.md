---
name: hover-intent
description: "Pointer intent for hover menus"
license: MIT
metadata:
  reviewed: "2026-12-21"
  sources: "Batuhan Karasakal, batuhankarasakal/Skills @ 13b8cc03768e03fa30c6b4f65ff233ab5667dac5, skills/hover-intent"
---

# Hover intent

Hover is the one input where the interface has to guess. Most products don't guess; they react. The pointer crosses "Share" on its way to the submenu "Move to" just opened, so "Share" replaces it and the folder you were aiming for is gone. To stop that, someone added a 500 ms delay to every submenu, and now the menu feels broken when you stop on an item and wait. The dropdown under the nav sits 8 px below its trigger, the pointer falls into the gap and it snaps shut. Every icon in the toolbar has its own tooltip with its own delay, so reading the third one takes as long as the first, or none have a delay and they flash past like a strobe. On a phone, a tap shows the tooltip and leaves it over the button. The hover card on a name closes as soon as you head for the Follow button in it. Hover-only row actions can't be reached with Tab. None of it is visible in a screenshot. In use, the interface feels like it's fighting the hand.

This skill makes hover answer the intention, not the position: **open when the pointer slows down, hold while it is heading somewhere, forgive a slip for a moment, and never make touch or keyboard users depend on hover.**

## The timings

| Moment | What happens | Timing |
| --- | --- | --- |
| A submenu or mega menu panel opens | When the pointer slows down on its item: under 0.1 px/ms, measured over the last 100 ms. A pointer that passes through never opens it; one that stops opens it about 100 ms later; one that crawls opens it while it crawls | intent, not a fixed delay. Click, tap, Enter, Space and → open at once |
| The pointer heads for the open panel | The safe triangle: from where the pointer left its item to the panel's near edge, stretched 8 px at both ends. While the pointer is inside it and moving toward the panel, the highlight and the panel hold, whatever items it crosses | every move toward the panel extends the hold to 300 ms; it ends when the pointer leaves the triangle, turns away or stalls for 300 ms, and the item under it takes over on intent |
| The pointer leaves the menu | The open panel and the highlight stay for a grace period; coming back cancels it | 300 ms |
| The first tooltip | Shows once the pointer has stayed on the trigger | 500 ms; fades in and scales from .98 in 140 ms, out in 100 ms |
| The next tooltip | While one is open, or within 300 ms of one closing, the next shows at once. If the tooltip is still up, it slides to the new trigger and its label crossfades; it never closes and re-pops | slide 200 ms `cubic-bezier(.65,0,.25,1)`; old label out 90 ms, new label in 140 ms after 60 ms |
| The pointer leaves a tooltip's trigger | It stays a moment so the pointer can move onto it (WCAG 1.4.13, hoverable) | 100 ms |
| Scroll, Escape, pressing the trigger | The tooltip hides and stays shut until the pointer leaves that trigger. After scroll and Escape the group is cold again: the next one waits 500 ms | hide in 100 ms |
| Keyboard focus | `:focus-visible` shows the tooltip at once and follows focus; blur hides it. Hover cards open after 500 ms of focus; Tab moves into them | at once / 500 ms |
| Touch | Tooltips and hover cards never open. Menus open on tap and close on a second tap | — |
| A hover card or preview | Opens once the pointer has settled on the trigger and then waited; stays open while the pointer is on the trigger, on the card, or travelling between them inside the safe triangle | intent + 400 ms (about 500 ms after the pointer stops); grace 300 ms; opens 200 ms on a damped spring, closes 140 ms |
| Prefetch | When the pointer settles on a link, on `pointerdown` with a mouse or pen, on a touch held 80 ms without scrolling, on keyboard focus held 300 ms. Once per URL; never on Save-Data or 2G | intent (100 ms); `pointerdown` buys about 100 ms before the click |

Every number above is the runtime's default. Out of scope here: how a surface grows from its trigger and closes back into it (surface-morph: these panels use its origin, scale and spring), hover, press and focus styles of the controls themselves (interaction-states), sliding indicators in tabs and toggles (smooth-state), and what to prefetch and how to cache it (perceived-speed: here only *when*).

### Intent, not delay

A fixed open delay answers the wrong question. It asks "how long has the pointer been here?" when the question is "is it stopping here?". A pointer moving at 1 px/ms crosses a 36 px menu item in 36 ms; a pointer that means it is down to a few pixels per 100 ms. Measuring the slowdown opens a submenu about 100 ms after the hand stops (it feels instant) and never opens the ones the pointer is just passing, which no delay short enough to feel instant can do. The runtime keeps a short trail of pointer samples from one passive `pointermove` listener; `speed(100)` is the distance between where the pointer is and where it was 100 ms ago, divided by 100, so jitter on the spot doesn't count as motion and a quick pass never counts as rest.

Tooltips and hover cards use a time on top of intent because they interrupt: nobody asked for them. Submenus use intent alone because the user asked by moving toward the item.

### The safe triangle

When a submenu opens to the right of "Move to", the folder you want is often lower down. The straight line to it crosses "Share" and "Duplicate". The triangle from the point where the pointer left "Move to" to the submenu's top-left and bottom-left corners contains every straight path into the submenu; anything outside it isn't heading there.

- **Apex:** the last pointer position inside the open item, updated on every move inside it.
- **Near edge:** the panel edge facing the apex across the bigger gap: the left edge of a submenu on the right, the right edge of one flipped to the left (RTL, or no room), the top edge of a mega menu panel below its bar. A mega menu's triangle includes the lower half of the next trigger, which is exactly what a pointer cutting toward the panel crosses.
- **Slack:** 8 px past each corner, so a path that aims at the first or last item doesn't graze the edge.
- **Direction:** inside the triangle is not enough; the last 40 ms must move at least half a pixel toward the panel. Moving straight down out of the item, or back, switches at once.
- **Stall:** each move toward the panel extends the hold to 300 ms. A pointer that stops inside the triangle over another item gets that item after 300 ms plus intent.
- **Arrival:** inside the panel the triangle is gone and the item that owns the panel stays highlighted (`aria-expanded="true"`).

The same geometry keeps hover cards open while the pointer travels from the name to the card, across empty space that belongs to neither.

## The style

- **Highlight with state, not `:hover`.** Menu items are highlighted by the runtime's `data-active`, which the triangle holds. A `:hover` highlight follows the pointer across the items it is ignoring and contradicts the open submenu. Keep `:hover` for things that aren't part of a menu.
- **One tooltip per group, and it moves.** The toolbar gets one tooltip element. Moving between triggers slides it over (translate and its own width, both 200 ms) while the label crossfades, so the eye follows one object instead of watching ten pop in and out. It is `position: fixed`, so animating its width moves nothing else.
- **Wait once.** 500 ms for the first tooltip, then no delay until the group cools down 300 ms after the last one closed. Escape and scroll cool it down at once.
- **Tooltips are short, never essential.** A name and a shortcut ("Bold ⌘B"), at most one line. Touch users never see them, so nothing a user needs to finish a task lives only in a tooltip. Icon buttons carry the same words in `aria-label`; the tooltip is linked with `aria-describedby` only when it says more than the name.
- **No `title` tooltips.** They appear after a browser-chosen delay of a second or more, unstyled, never on focus, never on touch, and screen readers treat them inconsistently. Use `aria-label` plus `data-tooltip`. `abbr`, `iframe` and SVG `<title>` are fine.
- **Forgive slips, briefly.** 300 ms of grace for menus and hover cards, 100 ms for tooltips. Longer feels sticky: a menu that lingers after you've clearly left is as wrong as one that snaps shut.
- **Gaps are allowed; dead zones aren't.** A panel may sit 4–8 px from its trigger. The triangle and the grace cover the gap. In CSS-only menus, bridge it with a transparent `::before` on the panel that reaches back to the trigger.
- **Hover is a pointer feature.** In JS, ignore events with `pointerType === "touch"` (`pointerenter` fires for touch, and mobile browsers fire `mouseenter` after a tap). In CSS, every hover reveal lives in `@media (hover: hover)`, and under `@media (hover: none)` hover-revealed actions are simply visible.
- **Everything hover opens, the keyboard opens too.** Submenus: arrow keys, Enter and Space, → to open and focus the first item, ← or Escape to close and return to the parent item. Tooltips: on `:focus-visible`, at once. Hover cards: on focus after 500 ms, Tab into them, Escape out. Row actions revealed on hover: also on `:focus-within`.
- **A click never undoes a hover.** If hover opened a panel and the user then clicks its trigger, it stays open. Closing on that click is the most common mega menu bug: the hover opened it 100 ms before the click arrived. Touch has no hover, so there a second tap closes.
- **Motion is the panel's, not the timing's.** The runtime only sets `data-open`, `data-active`, `aria-expanded` and three CSS variables; the CSS animates. Panels grow from the point nearest their trigger (surface-morph's rule), on transform and opacity only.
- **Reduced motion keeps the timing.** Under `prefers-reduced-motion: reduce` panels and tooltips fade without scaling and the tooltip moves to the next trigger at once while its label still crossfades. Intent, the triangle and the grace are not motion and stay exactly the same.

## Workflow

### 1. Find the misses

```bash
node <this-skill>/scripts/check-hover-intent.mjs src
```

It lists submenus that open on `mouseenter` or `:hover` with no aim or grace, tooltips with no delay or a fixed delay on every trigger, tooltips that open on touch, hover-only content with no keyboard path, `mouseleave` that closes at once when the panel sits a gap away, and `title` attributes used as tooltips. `✗` is almost certainly a problem; `?` needs a look in context. `?` findings fold per file; `--all` lists each one. Read every finding before changing anything.

### 2. Sort each hover surface into a row

For every finding, and every hover surface the user asked about, pick the row of the table above: submenu or mega menu, tooltip, hover card, prefetch, or a hover reveal (row actions, a card's buttons) that only needs a `:focus-within` twin and a `@media (hover: none)` default. Write down its keyboard path and what touch does instead. A surface with no touch answer is a bug unless what it shows also lives somewhere else.

### 3. Bring the runtime in, or use the library's knobs

If the project already uses a menu or tooltip library, keep it and set these values:

- **Radix / shadcn/ui.** `DropdownMenu.Sub` already has a pointer grace area. `<Tooltip.Provider delayDuration={500} skipDelayDuration={300}>` once at the root (one group), not per tooltip. `HoverCard` `openDelay={500} closeDelay={300}`. `NavigationMenu` has its own delays: `delayDuration={100} skipDelayDuration={300}`.
- **Floating UI.** Submenus and hover cards: `useHover(context, { restMs: 100, delay: { close: 300 }, handleClose: safePolygon() })` (`restMs` is intent). Tooltips: wrap the toolbar in `<FloatingDelayGroup delay={{ open: 500, close: 100 }} timeoutMs={300}>` and `useDelayGroup` in each tooltip; `useFocus` keeps its default `visibleOnly`.
- **React Aria.** `SubmenuTrigger` has the safe triangle built in. `TooltipTrigger delay={500} closeDelay={100}` (its warm-up and cool-down already make a group).
- **Tippy.** `createSingleton(instances, { delay: [500, 100], moveTransition: "transform 200ms cubic-bezier(.65,0,.25,1)" })`, with `touch: false` on the instances.

Everything else: copy `scripts/hover-intent.js` and `scripts/hover-intent.css` into the project (for example `src/lib/`) so it doesn't depend on this skill being installed. The JS is one ES module with no dependencies (about 28 KB of commented source, 9 KB gzipped). Map `--hi-ink`, `--hi-surface`, `--hi-hover` and `--hi-radius` to the project's tokens, or copy the rules onto its own components.

### 4. Wire it

```js
import { menuAim, tooltips, hoverCard, prefetchOnIntent } from "./lib/hover-intent.js";

menuAim(menuEl);                                     // items with aria-haspopup + aria-controls open their panel on intent
menuAim(navEl, { items: ".nav-trigger" });           // a mega menu: the same, with panels below the bar
tooltips(document);                                   // every [data-tooltip] in one group
hoverCard(nameLink, cardEl);                          // opens when the pointer settles, stays open on the way in
prefetchOnIntent(document, { load: href => router.prefetch(href) });
```

```html
<div role="menu" class="hi-panel" data-open>
  <div role="menuitem" class="hi-item" tabindex="-1">Open</div>
  <div role="menuitem" class="hi-item" tabindex="-1" aria-haspopup="menu" aria-expanded="false" aria-controls="move">Move to</div>
</div>
<div role="menu" class="hi-panel" id="move">…</div>                 <!-- stays in the layout; hidden until data-open -->

<button class="icon" aria-label="Bold" data-tooltip="Bold" data-shortcut="⌘B">…</button>
<a href="/people/mira" id="mira">Mira Sol</a><div class="hi-panel" id="mira-card">…</div>
```

- **Panels stay in the layout.** The CSS hides them until `data-open` (`visibility: hidden`, so they aren't focusable or read), which lets the runtime measure the near edge before the panel is visible. Position them with CSS or Floating UI as usual.
- **Your own open and close.** Pass `show(panel, trigger)` and `hide(panel, trigger)` to drive the panel yourself, for example with surface-morph's `openFrom(trigger, panel)` and its handle's `close()`.
- **Nested menus.** Call `menuAim` on each submenu too; it finds its parent, so the whole chain stays open while the pointer is anywhere in it, ← closes only the innermost, and leaving everything closes all of it after one grace period.
- **Tune it with `debug: true`.** The live safe triangle is drawn faintly over the page while it holds a panel open.
- **Display sizes** (cover videos, demos drawn at 2× or more): multiply `speed` and `slack` by the zoom, since both are in CSS pixels, and slow the CSS durations about 1.5×. Keep the times (100, 300, 500 ms) as they are: they're about the hand, not the screen.

**React** (and other frameworks): call the runtime from an effect and return its `destroy`. The runtime owns `data-open` on panels, `data-active` and `aria-expanded` on items, and the tooltip element it creates; don't render those from state. Tell React what happened through `onOpen` and `onClose`.

```jsx
function FileMenu({ children }) {
  const ref = useRef(null);
  useEffect(() => menuAim(ref.current, { onOpen: item => track("submenu", item.id) }).destroy, []);
  return <div ref={ref} role="menu" className="hi-panel" data-open>{children}</div>;
}

function App() {
  useEffect(() => tooltips(document).destroy, []);      // once, at the root: one group for the whole app
  return <Routes />;
}

function UserName({ user }) {
  const a = useRef(null), card = useRef(null);
  useEffect(() => hoverCard(a.current, card.current).destroy, []);
  return <><Link ref={a} to={`/people/${user.id}`}>{user.name}</Link><div ref={card} className="hi-panel" id={`card-${user.id}`}><UserCard user={user} /></div></>;
}
```

- Vue and Svelte: the same, with `onMounted`/`onUnmounted` or an `$effect` returning `destroy`.
- Server-rendered pages work without the script: panels stay closed, and every link still navigates. Make sure each hover surface's content is reachable from its link.

### 5. Verify

- **Watch the triangle.** Turn on `debug: true`, open a submenu and cut diagonally to its lowest item across two other items. The triangle appears faintly, the highlight stays on the open item, and nothing switches. Then move straight down instead: the next item takes over about 100 ms after you stop on it.
- **Read the timings.** Log `performance.now()` in `onOpen` against the moment the pointer stopped (DevTools → Performance, or a `pointermove` log): submenus about 100 ms, the first tooltip 500 ms, the next one in the same frame, hover cards about 500 ms. Sweep fast across a menu or a row of links: nothing opens, nothing prefetches.
- **Gaps and grace.** Leave a menu and come back within 300 ms: it stays. Leave for longer: it closes once. Travel from a name to its hover card along any path you'd really use: it never closes.
- **Tooltips.** In a toolbar, the second tooltip appears the moment the pointer reaches its button and slides over; press Escape, then scroll: each hides it and the pointer has to leave before it returns.
- **Touch.** In DevTools device mode, or on a phone: tap and long-press tooltip triggers and hover-card links. No tooltip, no card; menus open on tap and close on a second tap.
- **Keyboard.** Tab through the toolbar (each tooltip shows at once), walk the menu with arrows, open and close submenus with → and ←, Escape out. Focus is never lost to `<body>`.
- **Reduced motion.** Emulate it: panels fade without scaling, the tooltip jumps between triggers with its label crossfading, and every timing is unchanged.
- **Run the checker again** and report what is fixed and what is left as `?` on purpose.

State what you could not check (a real trackpad, a pen, Safari, a touch laptop, a screen reader), rather than implying it was.

## Edge cases

- **Hybrid devices.** A touch laptop matches `(hover: hover)`, and its touch screen sends `pointerType: "touch"`. The runtime decides per event, so the mouse gets hover and the finger gets taps on the same page. Don't detect touch once at startup.
- **Pen.** Pens hover over many tablets and report `pointerType: "pen"`; they're treated like a mouse. Where a pen can't hover, it acts like touch.
- **Submenus that flip** (no room on the right, or RTL): the near edge flips with them because it's measured from the panel's real rect. Arrow keys follow `direction: rtl`.
- **Scrolling menus.** The triangle is computed from current rects on every move, so a scrolled menu stays right. A scroll inside the open panel doesn't close it; a page scroll hides tooltips.
- **Pointer over an iframe, canvas or video** stops sending events to the page: the runtime sees the last position and the grace period closes the panel. Give embedded content a bit of margin from the panel's edge.
- **Hover-opened mega menus on large screens.** Keep the panel within the triangle's reach: a panel much wider than its bar makes the triangle wide and generous, which is fine; one that opens far from its trigger makes it thin, so center the panel under the bar.
- **Disabled controls with a tooltip** that explains why: interaction-states owns the reason; use `aria-disabled`, not `disabled` (a disabled button gets no pointer events in some browsers and can't be focused), and it joins the group like any other trigger.
- **Truncated text.** A tooltip that repeats the visible text is noise; show it only when the text is clipped (`el.scrollWidth > el.clientWidth`) by setting `data-tooltip` then.
- **Drag and press.** A tooltip never opens while a button is held: `pointerdown` mutes it until the pointer leaves that trigger.
- **Prefetch at scale.** A list of 200 links prefetches only those the pointer actually settles on. Pass a `load` that calls the router's own prefetch for SPAs; the default adds `<link rel="prefetch">`. Speculation rules with `"eagerness": "moderate"` do the same in Chromium without script (perceived-speed).
- **`mouseenter` code you can't change.** Wrap it: call it from `intent(el, fn)` instead of the raw event, and close from a 300 ms grace timer instead of `mouseleave`.
- **Old browsers.** The runtime needs Pointer Events, `:focus-visible` and `color-mix()` in the CSS (Chrome 111+, Safari 16.2+, Firefox 113+). Without the script, CSS-only menus keep working with a `::before` bridge and a delayed `visibility`.

## Runtime reference

```
menuAim(menu, opts) → { active, openItem, panel, aim, show(item, { focus }), close(), destroy() }
  items     '[role^="menuitem"]'   the menu's own items; aria-controls names each one's panel (or panel(item))
  window 100   speed .1 (px/ms)    intent: slower than speed over the last window ms
  hold 300   grace 300   slack 8   the safe triangle and the grace period
  orientation   "vertical" | "horizontal" (default: measured from the items)
  show(panel, item), hide(panel, item)   default: data-open on the panel, transform-origin from the item
  onOpen(item, panel), onClose(item, panel), onEscape(event)   parent (auto)   debug   container

tooltips(root = document, opts) → { current, element, show(trigger), hide(), destroy() }
  selector "[data-tooltip]"   text from data-tooltip, a <kbd> from data-shortcut, side from data-tooltip-side
  delay 500   skip 300   grace 100   gap 8   side "top"   container   onShow(trigger), onHide()

hoverCard(trigger, card, opts) → { open, aim, show(), hide(), destroy() }
  delay 400 (after intent)   grace 300   hold 300   slack 8   focusDelay 500   window 100   speed .1
  show, hide, onOpen, onClose, debug, container

prefetchOnIntent(root = document, opts) → { prefetched: Set, destroy() }
  selector "a[href]"   load(href, link)   focus 300   touch 80   sameOrigin true   window 100   speed .1

intent(el, fn, { window, speed }) → { destroy() }   fn(el) once the pointer slows down over el
geometry   aimTriangle(apex, rect, slack) → { side, points } | null    inTriangle(p, a, b, c) → boolean
pointer    speed(ms = 100) → px/ms    pointerAt(t) → { x, y }
setClock({ now, after, cancel })     drive time by hand (tests, frame-by-frame recordings); clears the trail
constants  EASE cubic-bezier(.65,0,.25,1)   OUT cubic-bezier(.2,0,0,1)
CSS hooks  .hi-item, .hi-panel, .hi-tip, .hi-tip-label, .hi-aim, .hi-reveal,
           [data-active], [data-open], [data-slide], [data-side], [aria-expanded],
           --hi-ink, --hi-bg, --hi-surface, --hi-hover, --hi-radius, --hi-shadow, --hi-ease, --hi-out, --hi-spring
```

## Checker reference

```
node scripts/check-hover-intent.mjs [dirs…] [options]
  --only <rules>   comma separated: submenu-aim, tooltip-delay, tooltip-touch, focus-path,
                   gap-close, title-tooltip
  --json           machine-readable output
  --check          exit 1 when there are ✗ findings (CI, pre-commit)
  --all            list every ? finding instead of folding them per file
```

It reads CSS/SCSS/Less, `<style>` blocks, styled-components and `css` templates, JS/TS, JSX/TSX, Vue, Svelte, Astro and HTML, resolving SCSS nesting and `@media` context. It skips `node_modules`, build folders, dot-folders, tests, stories and minified bundles. It follows a handler to the function it names (one hop), knows `:hover` reveals and their `:focus-within` twins, Tailwind `group-hover:` reveals, the libraries that already have menu aim (Radix, React Aria, Floating UI `safePolygon`, Ariakit, Base UI, Headless UI, MUI, Mantine) or a tooltip group (`Tooltip.Provider`, `FloatingDelayGroup`, `createSingleton`, React Aria, skip-delay code of its own), Tippy's defaults, and gaps made with offsets, `sideOffset`, `margin-top`, `mt-*` or `top: calc(100% + …)`. It is a regex heuristic, not a parser: it can't see behaviour a component library adds at runtime or timers set far from the handler, and it reports `title` on non-interactive elements as `?`. Confirm each finding in context.
