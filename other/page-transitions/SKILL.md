---
name: page-transitions
description: "Route and page transitions"
license: MIT
metadata:
  reviewed: "2026-12-21"
  sources: "Batuhan Karasakal, batuhankarasakal/Skills @ 13b8cc03768e03fa30c6b4f65ff233ab5667dac5, skills/page-transitions"
---

# Page transitions

Most apps change pages in one frame. You click a person and the list is replaced by their profile, the sidebar blinks as it re-renders, and nothing says where you went. Someone adds the View Transitions API and now every navigation crossfades for half a second, Back slides the same way as forward, and the header slides off with the page. The avatar was meant to fly into the profile, but every row has `view-transition-name: avatar`, so the browser aborts and nothing animates at all. The update callback awaits the API, so the page freezes for 800 ms after the click, then slides in late. The list comes back at the top instead of where you were, or jumps there after the slide ends. Focus stays on a link that no longer exists. None of it shows in a screenshot. In use, it feels like a deck of slides instead of one product.

This skill decides how each navigation moves: **only the page moves, in the direction you are going, in under 300 ms; the chrome stays put and alive, the one item you opened travels with you, and a page that isn't ready in 100 ms doesn't slide at all.**

## The transitions

| Navigation | What moves | Timing | Function |
| --- | --- | --- | --- |
| Forward (a link, a row, Next) | The page slides on one axis: the old page moves 40 px left and is gone in the first 35%; then the new one fades in, arriving from 40 px right | **280 ms** `cubic-bezier(.2,0,0,1)`; out fade `cubic-bezier(.4,0,1,1)`, in fade `cubic-bezier(0,0,.2,1)` | `go(update)` |
| Back (browser Back, a back button, a breadcrumb or link up the hierarchy) | The same slide, mirrored: the old page leaves to the right, the new one comes from the left | 280 ms, same curves | `go(update, { direction: "back" })`, `track()` |
| Tab to tab | Only the panel moves, 24 px, left when the new tab is to the right of the old one and right when it's to the left; the tab bar and the page header stay | **240 ms**, same curves | `go(update, { kind: "tab", from, to })` |
| Into a nested page (settings › integrations › Slack, a thread, a mobile stack) | Push: the new page covers the old one from the page's right edge with a soft shadow; the old page moves 25% of its width under it and dims to 96% | **300 ms** `cubic-bezier(.32,.72,0,1)` | `go(update, { kind: "push" })` |
| Out of a nested page | The top page slides off to the right, the one under it comes back from −25% | 300 ms, same curve | `go(update, { kind: "push", direction: "back" })` |
| List item → detail and back | The item's parts (`data-pt-share`: avatar, title, cover) travel from their box to their counterpart's; the rest of the page slides | the page's duration and curve | `go(update, { key })` |
| Unrelated sections (Inbox → Settings in the sidebar) | A crossfade in place, no direction | **150 ms** | `go(update, { kind: "fade" })` |
| A page that took longer than 100 ms to be ready | No slide: the old page stays live until the new one is ready, then the new one fades in | fade **160 ms** `cubic-bezier(0,0,.2,1)` | `go(update, { load })`, `pending()` |
| Header, sidebar, tab bar | Nothing. Each has its own name, its old picture is dropped and the live element shows, so a nav item that becomes current eases on its own CSS transition | — | `data-pt-chrome` |

Every timing above is the runtime's default (`T`, `DISTANCE`) and the CSS file's. Out of scope here, and owned by sibling skills: a card that expands into its detail, or any surface opening from its trigger (surface-morph: its `viewMorph` is the card→detail morph; this skill moves whole pages and lets a few small parts travel), keeping the old page and dimming it while a slow route loads, skeletons and the route progress line (perceived-speed: this skill only decides that a late page doesn't slide), where focus goes and how it's announced in general (focus-flow), restoring inner scrollers and scroll-to (scroll-craft), list items entering and leaving (list-motion), and the sliding indicator under the active tab (smooth-state).

### Display sizes

On a cover video, a slide or a large-screen demo, slow every duration by about 1.5× and hold still for a second between navigations. Keep the curves and distances (the runtime scales distances with the page's zoom). A forward slide at display size takes ~420 ms, a push ~450 ms.

## The style

- **One thing moves.** The page region slides (`data-pt-page`, usually `<main>`); everything around it is either chrome or the live root, and doesn't animate. A navigation where the header, the sidebar and the page all move at once reads as a page reload with extra steps.
- **Direction comes from where you're going, not from history.** Forward, deeper, next: from the right. Back, up, previous: from the left. Browser Back is back (the Navigation API's entry index, or an index you keep in `history.state`); a breadcrumb or "All people" link is back too, although it pushes a new entry (`hierarchy()`: fewer path segments is back); tabs go by their index, never by history. A link at the same depth (the next person) slides forward; unrelated sections (sidebar to sidebar) crossfade with `kind: "fade"`.
- **Short and on one axis.** 40 px for pages, 24 px for tabs, never the full width for peers. The old page is gone in the first 35% of the time and only then does the new one fade in, so the two pages never show through each other at half opacity. No scale, no blur, no bounce. 200–300 ms: navigation is the most repeated motion in an app, and anything longer is felt as waiting.
- **Push only for depth.** A nested page (Settings › Integrations › Slack, an email in a thread, any screen with a back button and no sidebar entry of its own) covers the old one from the page's right edge. Both pages are opaque, so it's not a crossfade: the new page carries a hairline and a soft shadow on its leading edge, the old one parallaxes 25% and dims to 96%. Coming out reverses it, with the top page drawn above.
- **The page is clipped to its own box.** `::view-transition-image-pair(pt-page) { overflow: clip; border-radius: var(--pt-radius) }` (the runtime reads the page's own radius), so a slide never passes over the sidebar, out of the window or past a rounded corner. Without it, the outgoing page draws over the chrome for 40 px.
- **Chrome is named and left alone.** Header, sidebar, bottom tab bar and a section's tab bar each get a unique `view-transition-name` (`pt-chrome-<id>`) and `view-transition-class: pt-chrome`. Their group gets `animation: none`, their old image `display: none`, their new image `animation: none`: the new image is the live element, so it's not a snapshot and not a crossfade, and a sidebar item that becomes current eases on its own transition. A tab bar inside the page stays only between its own tabs; when you leave the section, it travels with its page.
- **The root stays live.** What isn't named isn't animated: `::view-transition-old(root) { display: none }`, `::view-transition-new(root) { animation: none }`. On a multi-page site with no page element, the root is the page and slides instead (`data-pt-root`).
- **Shared parts, one item at a time.** Mark the parts that exist on both pages (`data-pt-share="avatar"`, `"title"`) inside the item (`data-pt-key="mira"` on the row and on the detail page's article). The runtime names only the opened item's parts, just before the old page is captured, frees those names inside the update, names the new page's parts after it renders, and clears them when the transition ends. A name on every row, in CSS or in a `.map()`, puts the same name on the page twice: the browser throws `InvalidStateError` and nothing animates.
- **Share small, matching shapes.** An avatar into a bigger avatar, a title into a heading, a cover into a cover. Give text parts `width: fit-content` and the same line-height ratio on both pages, so the snapshot scales without stretching. Share at most three parts per navigation; the whole card into the whole page is surface-morph's morph.
- **Ready in 100 ms, or no slide.** Load the data first, with the old page live and usable, then start the transition with the data in hand. If that took more than 100 ms, the click is too far in the past for motion to read as its answer: render and fade the new page in over 160 ms instead. Never `await` a fetch inside the update callback: the browser stops painting while it waits (the page freezes, clicks do nothing), and gives up after 4 s. If a router loads inside the update, `go()` skips the transition at the budget, so the old page comes back to life while it waits.
- **Interruptions skip, they don't stack.** A new navigation skips the running transition (its DOM change lands at once), then starts its own. A navigation whose data is still loading when a newer one starts never renders. A second click on the same link does nothing new.
- **Scroll is restored before the capture.** Save the scroll position per history entry while the user scrolls (under the entry on screen, not the URL's: on Back the URL has already changed when `popstate` fires). Inside the update callback, after rendering and before the new page is captured: Back restores the saved position, everything else goes to the top. Never restore after the transition (a jump at the end) and never with a smooth scroll. Set `history.scrollRestoration = "manual"` when you own the router.
- **Focus follows the navigation.** After the new page renders, focus moves to its `h1` (`tabindex="-1"`, `preventScroll`, no ring: it isn't a control), so screen readers announce the page; on Back, to the item that was opened. Tab changes keep focus on the tab. Update `document.title` in the same render.
- **Reduced motion is a crossfade.** Under `prefers-reduced-motion: reduce` every navigation crossfades the page in 150 ms in place; nothing slides, pushes, parallaxes or travels (the runtime doesn't name the shared parts at all). Navigation still has a visible change, so a crossfade is the right default; `setup({ reduce: "none" })` cuts instead.
- **Without the API, the new page arrives alone.** Where `startViewTransition` doesn't exist, render, then slide the new page in from 40 px while it fades in (200 ms, Web Animations). There is no old page to animate, and no shared parts.

## Frameworks

Each recipe puts the same three things in place: chrome and page names, a direction before the transition starts, and a budget. Copy the CSS file in either way; the attributes it reads (`data-pt-dir`, `data-pt-kind`, `data-pt-late`) default to a forward slide.

- **Next.js (App Router).** Wrap `router.push` in `go()` and resolve the update when the new pathname has committed:

  ```jsx
  "use client";
  const Push = createContext(null);
  export function Transitions({ children }) {
    const router = useRouter(), pathname = usePathname(), done = useRef(null);
    useLayoutEffect(() => { done.current?.(); done.current = null; }, [pathname]);   // the new page is in the DOM
    const push = useCallback((href, opts) => go(() => new Promise(r => { done.current = r; router.push(href, { scroll: false }); }), opts), [router]);
    return <Push.Provider value={push}>{children}</Push.Provider>;
  }
  // <a href={`/people/${p.id}`} onClick={e => { e.preventDefault(); push(`/people/${p.id}`, { key: p.id }); }} onPointerEnter={() => router.prefetch(`/people/${p.id}`)}>
  ```

  Prefetch on intent so the push lands inside the budget; past 100 ms the runtime skips the transition and the page stays live. `scroll: false` leaves scrolling to the runtime. Browser Back is handled by Next itself and swaps without a slide; for that, use React's `<ViewTransition>` where your Next version supports it and keep this CSS.
- **React Router (7, data or framework mode).** `<Link to={…} viewTransition>` (or `navigate(to, { viewTransition: true })`) runs the transition after the loaders. Call `track()` once in the entry, so Back sets `data-pt-dir="back"` before the transition starts; name the opened item with `useViewTransitionState(href)` (`style={{ viewTransitionName: isTransitioning ? "pt-share-avatar" : undefined }}`), and name the page and chrome in CSS (below). Add `prefetch="intent"` to the links, and call `pending(navigation.state === "loading")` from `useNavigation()` in the root layout: a navigation whose loaders ran past the budget gets `data-pt-late`, and the CSS crossfades it.
- **SvelteKit.** `onNavigate` runs after the load functions, so the data is ready:

  ```js
  let started = 0;
  beforeNavigate(() => { started = performance.now(); });
  onNavigate(nav => {
    if (!document.startViewTransition || performance.now() - started > 100) return;      // late: no slide
    const direction = nav.type === "popstate" ? (nav.delta < 0 ? "back" : "forward") : hierarchy(nav.to.url.href, nav.from.url.href);
    return new Promise(resolve => go(async () => { resolve(); await nav.complete; }, { direction, key: nav.to.params?.id, scroll: false }));
  });
  ```

  `scroll: false`: SvelteKit restores and resets scroll itself, inside the navigation, before `complete` resolves.
- **Astro.** For a multi-page site, use the browser's cross-document transitions (below) rather than a client router. With `<ClientRouter />`: `transition:name="pt-page"` on `<main>`, `transition:name="pt-chrome-header"` and `transition:animate="none"` on the header and nav (or `transition:persist` where they hold state), and set the direction on the incoming document: `document.addEventListener("astro:before-swap", e => { e.newDocument.documentElement.dataset.ptDir = e.direction === "back" ? "back" : "forward"; })`. Name shared parts with `transition:name` built from the item's id (`transition:name={"pt-share-avatar-" + id}` on both pages) or from the runtime.
- **Plain History API.** `route()` intercepts same-origin link clicks (not ⌘/Ctrl/Shift-clicks, `target`, `download` or `data-pt-skip`), fetches the next document, swaps `[data-pt-page]` and the title inside the transition, pushes an entry with an index, turns Back and Forward into reversed and forward slides, restores scroll by entry and focuses the new heading. Pass `load` and `render` to use your own data and templates instead of fetched HTML.
- **Multi-page sites (cross-document).** On every page:

  ```css
  @media (prefers-reduced-motion: no-preference) { @view-transition { navigation: auto; } }
  header { view-transition-name: pt-chrome-header; view-transition-class: pt-chrome; }
  nav    { view-transition-name: pt-chrome-sidebar; view-transition-class: pt-chrome; }
  main   { view-transition-name: pt-page; }
  ```

  and `<script type="module" blocking="render">import { crossDocument } from "/lib/page-transitions.js"; crossDocument();</script>` in `<head>` (render-blocking, or `pagereveal` fires before it loads). It reads `navigation.activation` for the direction, names the shared parts of the item that links to the other page, skips the slide when the new page took more than 1 s to reveal, and clears stale names when a page comes back from the back/forward cache. Same-origin navigations only.

## Workflow

### 1. Find what moves wrong

```bash
node <this-skill>/scripts/check-page-transitions.mjs src
```

It lists `view-transition-name` values that can be on the page twice (a class or a list item, a constant name inside a `.map()`, `v-for` or `{#each}`), `startViewTransition` and `@view-transition` with no reduced-motion guard, update callbacks that await the network and router hooks that transition every navigation however long it took, headers, sidebars and tab bars that slide with the page or have an animation of their own, slides with no direction for Back, multi-page sites with no `@view-transition` (and the obsolete `<meta name="view-transition">`), and transitions over 300 ms. `✗` is almost certainly a problem; `?` needs a look in context. `?` findings fold per file; `--all` lists each one. Read every finding before changing anything.

### 2. Draw the navigation map

Before touching code, list the app's navigations, one line each: from, to, kind (slide, tab, push, fade, none), direction rule, the shared parts if any, where focus lands and how scroll behaves. Then list the chrome (header, sidebar, each tab bar) and the one page region. A product usually needs six to ten lines:

```
people → person            slide forward   share avatar, title   focus h1   top
person → people (Back, ←)  slide back      share avatar, title   focus row  restore
person tabs                tab by index    —                     tab        keep
settings → integrations    push            —                     focus h1   top
sidebar sections           fade            —                     focus h1   top
chrome: header, sidebar, person tab bar     page: main
```

### 3. Bring in the runtime and the CSS

Copy `scripts/page-transitions.js` and `scripts/page-transitions.css` into the project (e.g. `src/lib/`) so it doesn't depend on this skill being installed. The JS is one ES module with no dependencies (about 24 KB of commented source, 8 KB gzipped). Mark the markup:

```html
<header data-pt-chrome="header">…</header>
<nav data-pt-chrome="sidebar">…</nav>
<main data-pt-page>
  <li data-pt-key="mira"><img data-pt-share="avatar" …><a href="/people/mira" data-pt-share="title">Mira Sol</a></li>
</main>
<!-- the detail page -->
<main data-pt-page><article data-pt-key="mira"><img data-pt-share="avatar" …><h1 data-pt-share="title">Mira Sol</h1>
  <div role="tablist" data-pt-chrome="tabs">…</div><section role="tabpanel">…</section></article></main>
```

```js
import { setup, track, go } from "./lib/page-transitions.js";

setup({ scroller: "main" });                     // the element that scrolls, if not the window
track();                                         // data-pt-dir before every navigation, for Back
openRow.onclick = () => go(person => renderPerson(person), { key: "mira", load: () => api.person("mira") });
backButton.onclick = () => go(() => renderPeople(), { direction: "back", key: "mira" });
tabs.onchange = (from, to) => go(() => showTab(to), { kind: "tab", from, to });
integrations.onclick = () => go(() => renderIntegrations(), { kind: "push" });
```

In a project with its own tokens, keep the CSS as it is (it has no colours) and override the custom properties (`--pt-dur`, `--pt-x`, the easings) only if the navigation map asks for it.

### 4. Wire it in the framework

Use the recipe under Frameworks. Two rules hold everywhere: the DOM change happens inside the update callback, synchronously or with `flushSync` in React (so the new page is in the DOM when the callback resolves), and nothing in that callback waits for the network.

### 5. Verify

- **Directions.** Open a row, press Back, click a breadcrumb, switch tabs left and right, go two levels into settings and out again. Each one moves the way the map says. Scrub with DevTools → Animations (or pause `document.getAnimations()` and set `currentTime`): at half time the old page is gone and the new one is arriving from the right side; nothing has moved over the sidebar.
- **Chrome.** During every transition the header, sidebar and tab bar are pixel-still and not a snapshot (hover one mid-transition: it answers). `document.getAnimations()` has no animation on any `pt-chrome` pseudo-element.
- **Shared parts.** In a list of fifty rows, open the 37th: its avatar and title travel; no console error about a duplicate name. After the transition, no element has an inline `view-transition-name`.
- **Speed.** Throttle to Slow 4G: the old page stays live (it scrolls, its hover works), the new page fades in without sliding. Unthrottled, the slide starts on the click's next frame.
- **Rapid clicks.** Click four tabs in under a second, and click Back mid-transition: the last one wins, the end state is right, no errors, no names left behind.
- **Scroll and focus.** Scroll a long list, open an item, press Back: the list is where you left it on the first frame of the slide, not after it. After every navigation `document.activeElement` is the new `h1`, or the opened row after Back; the screen reader reads the new page's heading.
- **Reduced motion and no API.** Emulate `prefers-reduced-motion: reduce`: every navigation is a short crossfade, nothing travels. Delete `document.startViewTransition` in the console: navigation still works and the new page slides in alone.
- **Multi-page.** Click between two pages, then press Back: both directions slide the right way, the header stays still, and a slow server response (over 1 s) crossfades.
- **Run the checker again** and report what is fixed and what is left as `?` on purpose.

State what you could not check (Safari, Firefox, a real phone, a screen reader, the framework recipes in a real app), rather than implying it was.

## Edge cases

- **Browser support.** Same-document transitions: Chrome and Edge 111, Safari 18, Firefox 144. Cross-document `@view-transition`: Chrome and Edge 126, Safari 18.2; elsewhere the navigation is a plain cut. `view-transition-class` (Chrome 125, Safari 18.2) is used for styling, with the conventional names as a fallback. `:active-view-transition-type()` works too, but the runtime uses attributes on `<html>` so one stylesheet serves every browser and every router.
- **The update callback throws.** The transition is skipped, the DOM stays as the callback left it and nothing is left named; the returned transition's `updateCallbackDone` rejects with the error (a `load` that throws rejects `go()` itself). Show the error on the old page (perceived-speed), don't navigate.
- **A list that's still on the page after "navigation"** (a master-detail split view). There is no page change, so there is no page transition: animate the detail panel's content with `kind: "tab"` and its own `page`, or with surface-morph.
- **Padding around the sliding region.** The clip is the region's border box, so a tab panel inside the page's padding cuts its content off 20 px before the window's edge while it slides. Let the sliding region span its container edge to edge and put the padding inside it.
- **Chrome inside a rounded window.** A named element is drawn on its own, outside its parent's `overflow` clip, so a header or sidebar with square corners pokes out of the window's rounded corners for the length of the transition. Give the chrome the window's radius on its outer corners.
- **Scrolled lists and shared parts.** A row scrolled out of view can't travel: it has no box on screen. The runtime names it anyway and the browser animates from where it is; if that's off screen, set `key` only when the row is visible (`getBoundingClientRect()` inside the scroller).
- **Images that aren't loaded yet** on the new page are captured empty. Use the same image URL on both pages (the list's thumbnail is already cached), or give the detail image the thumbnail as a placeholder.
- **Very tall pages.** Chrome clips the snapshot of an element much taller than the viewport to roughly what's on screen, so long pages don't cost much more; but when the window is the page's scroller, the restored position decides what is captured. Restore the scroll inside the update (the runtime does), never after.
- **Modals and drawers over a route** (a photo opened in a dialog with its own URL) are surfaces, not pages: surface-morph opens and closes them, and Back closes the dialog without a page slide.
- **iOS Safari swipe back.** The edge swipe already animates the old page into place; running a slide after it plays the motion twice. A `popstate` or `navigate` event with `hasUAVisualTransition` true came from that gesture: `route()` skips its transition then; in your own router, `go(update, { kind: "none" })`.
- **Server-rendered first loads** never transition. `pagereveal` without a `viewTransition` (a fresh load, a reload) does nothing.

## Runtime reference

```
go(update, opts) → Promise<ViewTransition | stand-in | null>     one navigation (null: a newer one won while loading)
  update     renders the new page (data) → void | Promise; DOM change inside, nothing that waits for the network
  kind       "slide" (default) | "tab" | "push" | "fade" | "none"
  direction  "forward" | "back"     default: from from/to, else the last tracked navigation, else forward
  from, to   tab indexes                        key       the item opened or returned to: its [data-pt-share] parts travel
  load       async work before anything moves   budget    100 ms; past it: no slide, the new page fades in
  page, panel, scroll ("top" | "restore" | number | false), focus (true | false)
setup({ page, panel, chrome, scroller, budget, late: "fade" | "none", reduce: "fade" | "none", focus, scroll }) → config
skip() → Promise                 skip the running transition and wait for its clean-up
track() → { destroy }            html[data-pt-dir] before every navigation (Navigation API, else history.state)
route({ load, render, kind, direction, links }) → { navigate(url, opts), current, index, destroy }
fetchPage(url) → Document · swapPage(doc)        the default load and render for route()
crossDocument({ budget: 1000, kind }) → { destroy }    pageswap / pagereveal for @view-transition sites
pending(isLoading)               mark router navigations that loaded longer than the budget (html[data-pt-late])
hierarchy(to, from) · byIndex(from, to) → "forward" | "back"
focusNew(page, direction, key) · remember() · restore(key)
constants   EASE cubic-bezier(.2,0,0,1) · PUSH cubic-bezier(.32,.72,0,1) · IN cubic-bezier(.4,0,1,1) · OUT cubic-bezier(0,0,.2,1)
            T { slide: 280, tab: 240, push: 300, fade: 150, late: 160, fallback: 200, budget: 100, mpaBudget: 1000 }
            DISTANCE { slide: 40, tab: 24, parallax: .25 }
markup      [data-pt-page] [data-pt-panel] / [role=tabpanel] [data-pt-chrome="id"] [data-pt-key="id"] [data-pt-share="part"] [data-pt-focus]
names       pt-page · pt-chrome-<id> (class pt-chrome) · pt-share-<part> (class pt-shared)
CSS hooks   html[data-pt-dir="forward|back"] [data-pt-kind="slide|tab|push|fade"] [data-pt-late] [data-pt-root]
            --pt-dur --pt-x --pt-w --pt-under --pt-radius --pt-s --pt-ease --pt-push-ease --pt-in --pt-out
            keyframes pt-leave pt-enter pt-fade-out pt-fade-in pt-cover pt-uncover pt-under pt-over
```

## Checker reference

```
node scripts/check-page-transitions.mjs [dirs…] [options]
  --only <rules>   comma separated: duplicate-name, reduced-motion, long-load, chrome, direction, mpa, duration
  --json           machine-readable output
  --check          exit 1 when there are ✗ findings (CI, pre-commit)
  --all            list every ? finding instead of folding them per file
```

It reads JS/TS, JSX/TSX, Vue, Svelte, Astro, HTML and CSS/SCSS/Less, `<style>` blocks and styled-components, and looks at server templates (ERB, Nunjucks, Liquid, Handlebars, Twig, PHP, Jinja) only to tell a multi-page site from an app. It skips `node_modules`, build folders, dot-folders, tests, fixtures, stories and minified bundles. Project facts (a reduced-motion rule for `::view-transition`, a direction mechanism, the runtime in use) are per package, so one good example in a monorepo doesn't excuse the rest. It knows `startViewTransition`, `@view-transition`, `::view-transition-*` rules and their keyframes, React Router's `viewTransition` and loaders, SvelteKit's `onNavigate`, Astro's `ClientRouter`, `transition:name` and `transition:animate`, Next.js `router.push`, and this runtime. It is a regex heuristic, not a parser: it can't see names a library assigns at runtime, it can't tell that a list only ever renders one item, and it reads a whole file as one page. Confirm each finding in context.
