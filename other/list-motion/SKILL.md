---
name: list-motion
description: "List and grid update motion"
license: MIT
metadata:
  reviewed: "2026-12-21"
  sources: "Batuhan Karasakal, batuhankarasakal/Skills @ 13b8cc03768e03fa30c6b4f65ff233ab5667dac5, skills/list-motion"
---

# List motion

A list is where an interface changes shape most often, and it usually changes in one frame. A task is checked off and vanishes; every row below jumps up a slot, and the eye loses its place. A sort reshuffles twenty rows at once and nobody can tell where anything went. A new row appears at the top and pushes the one you were about to tap out from under your finger. A live feed adds three posts while you read the fourth, and the page lurches down. In React, rows keyed by index don't move at all on a sort: each node just gets someone else's text. The delete animation was written as `height: auto` with a transition, so it snaps anyway. None of this looks broken in a screenshot. All of it makes a product feel careless.

This skill makes lists behave like objects on a table: **every row keeps its identity, moves from where the eye last saw it to where it now lives, and never moves out from under the reader.**

## The motions

| What changes | Motion | Function |
| --- | --- | --- |
| A row is added | The rows around it slide apart to make room; the new row fades and settles into the gap once it is half open. | `flip(list, () => list.prepend(row))` |
| A row is removed, checked off, dismissed | It fades where it stands, then the rows below close the gap. | `exit(row)` |
| Sort, filter, reorder, any re-render | Every row glides from its old place to its new one; rows that leave fade; rows that arrive enter after the room opens. | `flip(list, mutate)` or `flip(list)` after a render |
| Drag to reorder | The row lifts (scale 1.02, shadow) and follows the pointer; siblings part as it crosses their midpoint; on drop it settles. Space, arrows, Space on the keyboard. | `reorder(list, opts)` |
| New items at the top of a feed | If the reader is at the top, they arrive with `flip`. If not, the reader's row stays exactly where it is and a "3 new" pill counts them. | `keepScroll(list, insert, { pill })` |
| A list's first render, a page of results | Rows rise in, staggered 30 ms apart, the whole stagger capped at 240 ms. | `enter(rows)` |

Sliding indicators in tabs and toggles, popovers and dialogs opening from their origin, loading placeholders and optimistic rows, and hover, press and focus states are not list motion and are out of scope here.

### Timings and easings

These are the runtime's defaults (`T` in the module). Use them as given; change them only for display sizes.

| Motion | Duration | Delay / stagger | Easing | Detail |
| --- | --- | --- | --- | --- |
| Rows moving (make room, close gap, sort, filter) | 400 ms | none: all rows land together | `cubic-bezier(.65,0,.25,1)` | `transform: translate()` only; the row travelling furthest draws on top |
| The list's own height | 400 ms | same as the rows | `cubic-bezier(.65,0,.25,1)` | One height animation, on the list, only when its height really changes |
| Row leaving | 180 ms | — | `cubic-bezier(.4,0,1,1)` | opacity 1 → 0, scale 1 → .98, on a copy out of the flow |
| Gap closing after a removal | 400 ms | starts 120 ms in (⅔ of the fade) | `cubic-bezier(.65,0,.25,1)` | The row is gone before the others move |
| Row entering | 300 ms | after half the move (200 ms) when rows make room; 30 ms between rows, 240 ms cap in total | `cubic-bezier(.2,0,0,1)` | opacity 0 → 1, `translate: 0 -8px` → 0, scale .98 → 1 |
| Drag lift / siblings parting / drop | 160 ms / 200 ms / 240 ms | — | `cubic-bezier(.2,0,0,1)` | Parting is quicker than a sort: it follows a hand |
| "3 new" pill | 300 ms in, 160 ms out | — | out / in | Click scrolls to the top (smooth; instant under reduced motion) |

- **Display sizes** (rows taller than ~100 px, cover videos, TV): rows travel further, so slow down by about a third: moves 600 ms, exit 260 ms, enter 440 ms with a 70 ms stagger and an 18 px rise.
- **Never bounce.** A row that overshoots its slot reads as landing in the wrong place, and springs make a sort look like a shuffle.
- **Never stagger moves.** A stagger on twenty rows of a sort means the last one lands 600 ms late and the list is unreadable the whole time. Stagger only rows that enter, and cap it.

## The style

- **Identity first.** Motion is only possible when each row is the same node before and after. Key rows by a stable id (`key={task.id}`, `:key="task.id"`, `(task.id)`), never by index (React reuses the node at index 0 for whatever is now first, so rows swap text instead of moving), never by `Math.random()` or a fresh uuid (every row remounts on every render), never by `${id}-${index}` (the key changes when the row moves).
- **Transforms for rows, one height animation for the list.** Rows move with `transform` (FLIP: measure, change, invert, play), which costs no layout per frame. The list itself animates its `height` once, so whatever sits below it follows smoothly instead of snapping. Never animate `height`, `top` or `margin` on each row.
- **Collapse without `height: auto`.** A transition to or from `height: auto` doesn't run. For a list row, use `exit()` (fade, then FLIP the rest up). For a block that opens and closes in CSS alone, use a one-cell grid: `display: grid; grid-template-rows: 0fr → 1fr` with the child at `min-height: 0; overflow: hidden`. Never use the `max-height: 1000px` trick: it eases over 1000 px, so opening rushes and closing waits.
- **Fade, then close the gap.** A removed row leaves first; the rows below move into its space only once it has mostly gone. Both at once makes the next row slide under a ghost.
- **Make room, then arrive.** The new row starts appearing when the gap is half open, never on top of a row that is still there.
- **The traveller on top.** When rows cross (a sort, a drag), they paint in DOM order, so a row moving up passes *under* the others and vanishes mid-flight. The runtime raises the row moving furthest; `z-index` works on positioned rows and on flex or grid items, so give rows `position: relative` or render the list as flex or grid. Rows need an opaque background, or crossing text overlaps.
- **Interruptible, always.** A second change during a move starts from where each row is *on screen* right now, not from where it was going. Never queue changes, block input or wait for `finished` before accepting the next one. `flip()` does this.
- **Pin the list's top edge.** A list centred vertically (a dialog, an empty-state layout) moves as a whole while its height animates, under rows that are being moved by transforms. Anchor it at the top or give it a fixed height.
- **Name transition properties on rows.** `transition: all` (or a transition with no property, which means all) on a row also animates `transform`, `translate` and size: a dragged row lags behind the pointer and FLIP measures a size mid-transition. Use `transition: background-color 150ms, box-shadow 150ms`.
- **The reader's row never moves on its own.** Content arriving above what someone is reading must not push it. At the top of the feed, new rows may arrive with motion; anywhere else, hold the position and show a count.
- **Motion budget.** Animate what the user caused or is watching. Rows that are offscreen before and after a change just land (the runtime skips them). A table of 2,000 rows re-sorted by a header click moves only the visible ones.

## Screen readers and keyboard

- **Announce the result, once, politely.** One `role="status"` region per page (`announce(text)` creates it). Say what changed in words: "Task added", "Checked off Water the plants", "Sorted by name", "Showing 2 of 4 tasks". Never one announcement per row, never `aria-live="assertive"`.
- **Ghosts are invisible to assistive tech.** A leaving row's copy is `aria-hidden`, `inert` and has no ids. The real row is gone from the accessibility tree the moment it is removed.
- **Focus never falls to `<body>`.** When the focused row is removed, move focus to the next row (or the previous one, or the list's heading when it is empty) before removing it. When a row moves, focus moves with it (`reorder()` uses `moveBefore()` where available and refocuses otherwise).
- **Every drag has a keyboard path.** Space or Enter lifts the focused row, the arrow keys move it one place, Space drops it, Escape puts it back. Each step is announced: "Lifted Draft the launch post, position 2 of 5. Arrow keys move it, Space drops it, Escape cancels." → "Draft the launch post, position 3 of 5." → "Dropped Draft the launch post, position 3 of 5." The rows (or their handles) are focusable and point at the instructions with `aria-describedby`. Where a keyboard mode is too much, a "Move up / Move down" menu on each row is the minimum.
- **The "3 new" pill is a button**, its count is announced once per batch ("3 new"), and activating it takes the reader to the top. Batch live updates (one call per poll or per second), or the region chatters.

## Reduced motion

Under `prefers-reduced-motion: reduce`, nothing moves: rows change places in one frame, the list's height snaps, drags lift without scaling and siblings jump to their new slots. Rows that enter fade in over 150 ms with no rise, rows that leave are removed at once, and the pill's scroll to top is instant. Fading is kept on purpose: it shows that something arrived without moving anything.

CSS `@media (prefers-reduced-motion: reduce)` does not stop `el.animate()`, Motion, or `animate:flip`. Any list motion written by hand needs its own `matchMedia("(prefers-reduced-motion: reduce)")` check (Motion: `<MotionConfig reducedMotion="user">`).

## Workflow

### 1. Find the janks

```bash
node <this-skill>/scripts/check-list-motion.mjs src
```

It lists rows keyed by index or by a fresh random key, rows removed with no exit (state `.filter()` with nothing to animate it, `row.remove()`, lists rebuilt with `innerHTML`, `exit={}` outside `<AnimatePresence>`), `height: auto` and `max-height` transitions, prepends from a live source with nothing keeping the scroll, `transition: all` on rows, drag-to-reorder with no keyboard path, and list animation with no reduced-motion path. `✗` is almost certainly a problem; `?` needs a look in context. Read each finding before changing anything.

### 2. Fix identity before motion

Keys and node identity come first: no animation can fix a list that recreates or relabels its rows. Then decide, for each list the user cares about, which changes it has (add, remove, sort, filter, drag, live inserts) and pick the motion from the table above.

### 3. Bring the runtime in

Copy `scripts/list-motion.js` into the project (e.g. `src/lib/list-motion.js`) so the app doesn't depend on this skill being installed. It is one ES module with no dependencies (about 16 KB of commented source, 6 KB gzipped), and works with any framework. If the project already animates with a library (Motion's `layout` and `<AnimatePresence mode="popLayout">`, Vue's `<TransitionGroup>`, Svelte's `animate:flip`), you may keep it, but set the timings and easings from this file and keep the accessibility rules.

```js
import { flip, enter, exit, keepScroll, reorder, announce } from "./lib/list-motion.js";

flip(list, () => list.prepend(newRow), { announce: "Task added" });
exit(doneRow);                                                   // fade, then the gap closes
flip(list, () => list.append(...rows.sort(byName)), { announce: "Sorted by name" });
flip(list, () => rows.forEach(r => r.hidden = r.dataset.tag !== "work"));
enter(list.children);                                            // first render only

keepScroll(feed, () => feed.prepend(...newPosts), { pill: newPill, label: n => `${n} new posts` });
reorder(list, { handle: ".grip", onDrop: (from, to) => save(from, to) });
```

`flip` takes a function that changes the DOM synchronously: insert, remove, re-order, toggle `hidden`. Everything else (which rows moved, entered or left, the list's height, interruptions) it works out by measuring.

### 4. Wire it in React (and other frameworks)

Two ways, both tested with React 19. Rows need stable keys in both.

```jsx
// A. You cause the change (a click, a submit): flip around a synchronous render
const toggle = id => flip(listRef.current, () => flushSync(() => setTasks(ts => ts.filter(t => t.id !== id))), { announce: "Task checked off" });

// B. The change comes from elsewhere (props, a query, a socket): flip after every render of the list
useLayoutEffect(() => { flip(listRef.current); }, [tasks]);    // first run records positions only

// Drag and keyboard reordering: let React move the rows, synchronously
useLayoutEffect(() => reorder(listRef.current, {
  move: (from, to) => flushSync(() => setTasks(ts => { const n = [...ts]; n.splice(to, 0, ...n.splice(from, 1)); return n; })),
  onDrop: (from, to) => saveOrder(),
}).destroy, []);

return <ul ref={listRef}>{tasks.map(t => <li key={t.id} className="relative">…</li>)}</ul>;
```

- **Mode B remembers the last positions.** `flip(list)` with no function compares the rows to where the previous call left them, plus wherever an interrupted move has them now. Removed rows leave a fading copy inside the list; React keeps reconciling around it (tested: later inserts, removals and re-orders render correctly). StrictMode's double effect is harmless: the second call finds nothing moved.
- **A and B together are fine.** A `flip(list)` from an effect that runs inside another `flip`'s function does nothing; the outer call animates.
- **Keep the list element itself stable.** Don't key the `<ul>` by filter or sort state, or React replaces it and there is nothing to compare.
- **Motion (framer-motion) projects:** `layout` on each row with `transition={{ duration: .4, ease: [.65, 0, .25, 1] }}`, `<AnimatePresence mode="popLayout">` so a leaving row is lifted out of the flow like the runtime's copy, `exit={{ opacity: 0, scale: .98, transition: { duration: .18, ease: [.4, 0, 1, 1] } }}`, and `<MotionConfig reducedMotion="user">`.
- **Vue:** `<TransitionGroup tag="ul" name="row">` with `.row-move { transition: transform 400ms cubic-bezier(.65,0,.25,1) }` and `.row-leave-active { position: absolute }`, or call `flip(listEl)` in `onUpdated`. **Svelte:** keyed `{#each items as item (item.id)}` with `animate:flip={{ duration: 400 }}` and an `out:` fade, or `flip(listEl)` in `$effect`/`afterUpdate`.

### 5. Verify

- **Scrub it.** Every call returns its `Animation` objects. Pause them and step `currentTime`: `anims.forEach(a => { a.pause(); a.currentTime = 0; })`. At 0, every row must be exactly where it was before the change (read `getBoundingClientRect().top` before and after: identical). At the end, every row is in its layout slot and no copies are left in the list.
- **Interrupt it.** Start a sort and change it again 200 ms in: no row may jump at the moment of the second change.
- **Check the order of events:** a removed row fades before the gap closes; a new row appears only once the gap is half open; a row crossing others stays visible the whole way.
- **Keyboard:** Tab to a row, Space, arrows, Space; Escape puts it back. Focus stays on the moved row and each step is announced.
- **Feed:** scroll halfway down, insert rows at the top: the row you were reading doesn't move by a pixel, the pill counts, clicking it goes to the top and the pill hides.
- **Reduced motion:** emulate it (DevTools → Rendering) and confirm nothing moves and the list ends in the right state.
- **Screen reader:** with VoiceOver or NVDA, each change is announced once, in words, and focus never lands on `<body>`.
- **Run the checker again** and report what is fixed and what is left as `?` on purpose.

State what you could not check (for example a real screen reader, touch dragging on a phone, or Safari), rather than implying it was.

## Edge cases

- **Tables.** `<tr>` rows move fine with transforms, but a fading copy of a `<tr>` out of the flow loses its column widths. Pass `ghost: false` and fade the row yourself first: `await row.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 180, fill: "forwards" }).finished; flip(tbody, () => row.remove(), { ghost: false })`.
- **Rows that change size** (list ↔ grid view, a row expanding while it moves): only the position animates; the size snaps. For a layout switch, crossfade or use a view transition instead.
- **Grids.** Cards that reflow across lines move diagonally; that's correct. Use `reorder(grid, { axis: "both" })` for dragging in two dimensions.
- **Long and virtualized lists.** `flip` measures every child (for 1,000 rows, about 15 ms on top of the DOM change itself, in Chrome) and animates only rows on screen. For virtualized lists, call it on data changes only, never on scroll, and expect only mounted rows to move.
- **Filtering with `hidden`** works the same as removing nodes: hidden rows leave a fading copy, shown rows enter.
- **A row put back while it is still fading** (a filter toggled twice quickly) enters again at its slot while its copy fades; the two crossfade.
- **Rows with `:last-child` styles** (no bottom border on the last row): the fading copy is appended at the end, so it may pick up the last-row style. Draw separators inside each row and clip the last one with the list's container.
- **Scroll containers.** Positions are measured on screen, so if a removal clamps the scroll position, rows still move from where they were seen.
- **Feeds in Safari.** `overflow-anchor` (native scroll anchoring) shipped in Safari 27 (September 2026); older Safari, virtualized lists and `overflow-anchor: none` still jump. `keepScroll` corrects the position itself and turns native anchoring off for that one frame so the two never add up. The pill must float (sticky or absolute); if it takes space, `keepScroll` corrects for it too.
- **Chats** whose newest message is at the bottom: loading older messages above is `keepScroll`; new messages at the bottom are not a prepend (stick to the bottom only while the reader is there).
- **Touch dragging** needs `touch-action: none` on the handle (or the row), or the page scrolls instead. Edge auto-scroll while dragging is not built in; long lists need a handle and a keyboard path more than they need auto-scroll.
- **Old browsers:** the runtime needs the Web Animations API with `composite`, and the individual `translate` and `scale` properties (Chrome 112+, Safari 16+, Firefox 104+). Below that, change the DOM directly.

## Runtime reference

```
flip(list, mutate?, opts) → Animation[]
  mutate     function that changes the DOM synchronously; omit it after a framework render
  duration   400 (moves and the list's height)   easing "cubic-bezier(.65,0,.25,1)"
  exit       180 (fade of removed rows; the gap closes after ⅔ of it)
  enter      { duration 300, y -8, stagger 30, cap 240 } for rows that arrive
  size       false: don't animate the list's height     ghost  false: removed rows just go
  skip       an element to leave alone (reorder uses it for the dragged row)
  announce   text for the polite status region

enter(el | els, { duration 300, delay 0, y -8, stagger 30, cap 240 }) → Animation[]
exit(row, opts) → Animation[]                       flip(row.parentElement, () => row.remove(), opts)
keepScroll(list, insert, { pill, label: n => `${n} new`, threshold 24, scroller }) → Animation[] & { kept, added }
reorder(list, { handle, axis "y" | "both", move(from, to, el), onDrop(from, to, el) }) → { destroy() }
announce(text)                                      one shared role="status" region
T, EASE, OUT, IN                                    the default timings and easings

duration: 0 on flip changes in place. Under reduced motion nothing moves; entering rows fade 150 ms.
CSS hooks: [data-lm-lifted] (the dragged row: add the shadow here), [data-lm-ghost] (fading copies).
```

## Checker reference

```
node scripts/check-list-motion.mjs [dirs…] [options]
  --only <rules>   comma separated: index-key, no-exit, height-snap, scroll-jump,
                   transition-all, drag-keyboard, reduced-motion
  --json           machine-readable output
  --check          exit 1 when there are ✗ findings (CI, pre-commit)
```

It reads JS/TS, JSX/TSX, Vue, Svelte, Astro, HTML and CSS/SCSS/Less, and skips `node_modules`, `bower_components`, build folders, dot-folders, test folders, tests, stories, minified bundles and files with a license banner. Index keys are `✗` when that same array is sorted, filtered or spliced in the file and `?` otherwise (a static list keyed by index is harmless); skeleton placeholders (`Array(n).map`) and text fragments (`.split().map`) are ignored. Prepends are `✗` when the file also receives live data (sockets, polling, subscriptions) and keeps no scroll position; other prepends in feed-like files are `?`, and stay quiet when the project already preserves scroll somewhere (`getSnapshotBeforeUpdate`, `scrollHeight -`, `keepScroll`). It knows `AnimatePresence`, `TransitionGroup`, `animate:flip`, auto-animate, view transitions and this runtime as exits, and dnd-kit's `KeyboardSensor` as a keyboard path. It is a regex heuristic, not a parser: it misses rows rendered far from where they are removed and sometimes flags a list that never changes. Confirm each finding in context.
