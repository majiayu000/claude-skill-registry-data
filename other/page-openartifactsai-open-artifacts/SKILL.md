---
name: page
description: >-
  Make a free page: one complete HTML document you write yourself, kept as index.html in the artifact's folder
  with any files it needs beside it, opened as a live local page the person can use and comment on. The page can
  keep a small shared database, store files people add, hand the viewer a file to save, know who is viewing and
  talk to other open views, through the runtime capabilities you declare with the capabilities argument of
  Artifact publish. Use for a small interactive thing no other type fits: a widget or tool, a calculator, a mini
  game, an explainer page, a poll, checklist or sign-up sheet that remembers what people do on it. Not for a
  slide deck, a design to iterate on, a dashboard from data, a document, a spreadsheet or a film: those have types
  of their own.
---

# Page

A page artifact is a folder, `<root>`, whose `index.html` is the page: a whole HTML document, written by you. Files
next to it (`app.js`, `style.css`, `images/logo.svg`) are served beside it, by relative URL. Nothing else is needed:
no build step, no framework, no template. Open Artifacts injects its runtime first in the page's `<head>`, so the page
finds `window.openArtifacts` ready when its own scripts run (`window.claude` is the same object, for a page written for
claude.ai, and so is `window.openArtifact`, the name before the rename).

Say "your page" to the person (or the word they use: tool, game, widget), and refer to it by its title, never by ids
or folders.

## Make one

1. **Create it**, declaring what the page will use:

   ```json
   Artifact {"action": "publish", "type_url": "open-artifacts://type/page", "title": "Team lunch poll",
             "capabilities": {"db": true}, "open": "after_first_write"}
   ```

   The result gives the folder (`root`). Until `index.html` exists, the page shows a quiet empty state.

2. **Write `index.html`** (and any files beside it) into `root`, with your own file tools, or with
   `Artifact {"action": "publish", "url": "<url>", "files": {"index.html": "<!doctype html>…"}}`. Open views reload
   when the file changes, and keep their place (see "When the files change").

3. **Give it a `<title>`, and a description after it.** Choose a short, specific title ("Team lunch poll").
   The library uses it until the person renames the artifact. Keep the same `<title>` when editing the body so
   their chosen name survives. Changing the title itself also updates the library name. Right after it
   put `<meta name="description" content="…">`: what the page is, what someone does on it, how it looks, and the
   other names people would search for (its genre, a familiar thing it is like), in two to four plain sentences of
   at most 600 characters. The library's search and `Artifact` `list`'s `query` match it, so a page is found by
   what it does, not only by its title. Anyone who opens the page can read it: name nobody, and nothing the page
   does not show itself, and never anyone's saved data. Whenever you change `index.html`, add it if it is missing
   and fix what your change made untrue.

4. **Look at it once, then hand it over.** When you can look at images, take a picture of the page as it draws:

   ```json
   Artifact {"action": "call", "url": "<url>", "name": "snapshot", "args": {"width": 400, "height": 900, "scheme": "dark"}}
   ```

   The answer's `image` is the path of a PNG. `width` (320 to 3840, default 1440), `height` (240 to 2160, default
   900) and `scheme` (`light`, the default, or `dark`) are all optional: one narrow picture and one in the other
   scheme catch most of what goes wrong (clipped text, a sideways scroll, a colour that vanishes). With the picture
   come `outline`, the page's landmarks in that view (place, size, type style, words), and `problems`, what a person
   would see is wrong: script errors, sideways scrolling, text cut off by its box. Fix every problem it lists. The snapshot only
   reads: a page that writes when it loads shows that write refused in the picture, and nothing is stored. A page
   that has not drawn within 8 seconds is pictured with its "did not start" card. It needs Chrome, Chromium or Edge
   on this computer (`unsupported` otherwise: then ask the person to look).

   A page that stores things: read back once what it wrote (`ArtifactData` `list`).
   `Artifact {"action": "call", "url": "<url>", "name": "info"}` lists the files the page has and what it declares.
   Fix what is visibly broken, in one pass, not a loop. A page that charts real numbers: spend the look on the
   chart. A page whose point is a calculation (dates, money, scores) may also run that calculation once, as a pure
   function, on a case you can check by hand. Then stop: no second picture, no scripts that poke at the page, no
   running again a check that passed. Tell the person in a line what you tried and what you could not; further
   polish is theirs to ask for.

## Design it

Nothing styles a page for you: what you leave undecided shows as a browser default. Before you write `index.html`,
read `artifact-type/reference/design.md`. The short form:

- The person's words first, then a design system or styles already in their project, then your own choices.
- Start from the subject, with its real content. Never placeholder text; examples are marked as examples.
- Put the design at the top of `<style>` as tokens on `:root` (colours, type, spacing), with a dark set under
  `@media (prefers-color-scheme: dark)`, and build every rule from them. Give `body` an explicit background.
- System font stacks, or font files beside the page. It works from about 360px wide and never scrolls sideways.
- Everything is visible when the page has loaded. A tool opens ready to work, with designed loading, empty and
  cannot-save states.
- Quiet by default: one bold idea at most, and only where the request calls for it.

Before a flow, an architecture or a comparison drawn in the page, read `artifact-type/reference/diagrams.md`.
Before a chart or a number tile, read `artifact-type/reference/charts.md`.

## Declare capabilities, then use them

Capabilities are never written in the page. You declare them with the `capabilities` argument of `Artifact`
`publish`, on create or on a later write (a write may carry `capabilities` alone, with no files):

| `capabilities` | Means |
| --- | --- |
| left out | Keep the current declaration. |
| `{}` | Declare none: the page keeps only `artifact` and `permissions`. |
| `{"db": true, "assets": true}` | This is the whole set from now on (it replaces the previous one). |

A value is `true` or an object of options. Open views reload with the new set. The declaration lives in the
artifact's record and its `.artifact.json`; a page cannot change it, not even by replacing its own `index.html`.

In the page, ask for each one with `use`, and handle `null` (not declared, or not available here):

```html
<script>
  (async () => {
    const db = await window.openArtifacts.use('db');
    if (!db) return showOffline();
    const votes = db.collection('votes');
    votes.onSnapshot((snap) => render(snap.docs.map((d) => d.data())));
    document.querySelector('form').onsubmit = (e) => {
      e.preventDefault();
      votes.add({ choice: e.target.choice.value, at: Date.now() });
    };
  })();
</script>
```

What each capability does here, and what does not work on this computer, is in
`artifact-type/reference/capabilities.md`. Read it before you use one. In short:

- **Work here:** `db`, `artifact`, `assets`, `downloads`, `comments`, `user`, `room`, `permissions`, `network`,
  `sample` and `mcp`.
- **Sharing** can change while a page is open. Handle a refused `downloads.save` and check
  `comments.canSendToAgent()` before offering to send. When the comment is already saved, retry with its thread ID alone.
- **`sample`** asks one of the person's model sources to write (`await sample(prompt, { onText, signal })`,
  `sample.json(…)`, page `tools`, and `images` when declared as `{"sample": {"images": true}}`). The person allows each
  page first, in a dialog the first call opens; until then, or after "Not this page", calls reject `not_granted`, so the
  page must say a model is needed and still work without one. `permissions.state('sample')` tells without asking,
  `permissions.request('sample')` asks ahead of a call, `permissions.manage()` opens the person's AI models panel.
  On a site it uses each viewer's own key, so a viewer with none is asked to add one, and a site may turn it off
  (`tools_unavailable`): handle `not_granted` and an unavailable model as normal outcomes.
- **`mcp`** calls tools of the person's connectors, declared tool by tool:
  `{"mcp": {"servers": [{"server": "github", "tools": ["search_issues"]}]}}` (`host:<name>` for one an agent app
  lends; `"mcp": true` alone declares nothing, and every call answers `server_not_connected`). `mcp.callTool(server,
  tool, input)` resolves the answer with its `payload`, `mcp.server('github').search_issues(input)` the `payload`
  alone; `listTools`, `describeTool`, `watchTool` (polls, never asks) and `invalidate` are there too. The person allows
  each connector for this artifact on its first call, and confirms each call of a tool not marked read-only, so handle
  `not_granted`, `server_not_found`, `needs_reauth` and `rate_limited` as outcomes the page shows. The confirmation
  shows the whole arguments, so arguments over 64 KB reject `bad_request` (send less). `permissions.state('mcp:github')`
  tells without asking. On a site every call answers `server_not_connected`.
- **Declared, but only answer with an error here:** `tts` and `paste` (`capability_disabled`). Write the page so it
  still works without them.
- **Anything else** is unknown here: `use()` gives `null`.

## When the files change

Each write reloads the open views. Give scroll boxes and text fields stable `id`s so the page can restore scroll
positions, focus, and the draft and selection in the active text field. Sensitive fields are excluded, and a new
default or a value the page supplies takes precedence. What the page's scripts hold (a game in progress, a form
filled halfway, a chosen tab) is lost unless the page hands it over itself through `window.openArtifacts.hot`:

```html
<script>
  const hot = window.openArtifacts?.hot;
  let state = { level: 1, score: 0 };
  hot?.snapshot(() => state);                      // plain JSON, at most 256 KB
  function start(saved) {
    state = { ...state, ...saved };                // {} on a fresh load
    render();
  }
  hot ? hot.ready(start) : start({});
</script>
```

- `snapshot(fn)` runs just before the view is replaced; what it returns (or resolves to, within `timeoutMs`) is
  given to the next view as `hot.data`. `ready(start)` runs `start(hot.data)` once; when `start` returns a promise,
  the view is shown when it settles (at most 5 seconds later). `hot.from` says how the handover went (`handoff`: `ok`, `empty`,
  `snapshot_timeout`, `oversize`, …), `hot.gen` counts the reloads, `hot.signal` aborts as the view is replaced.
- A page that can take a change without reloading registers `hot.accept((update) => …)`: `update.changed` lists the
  files, `update.adopt()` keeps this view (its relative URLs now load the new files), `update.defer()` waits until the
  page calls `hot.restart()`, and `update.restart()`, or deciding nothing, reloads. `hot.restart({ required:
  "hard-reload" })` starts fresh with nothing handed over.
- `hot` is missing outside an Open Artifacts view (a file opened by hand): write it with `?.`, as above.

## Views a link can open

A plain `#name` on the page's address is the page's own: the Shell's address follows `location.hash`, and opening
the artifact with `#name` gives the page that hash. Route on it only when the page has several views worth
bookmarking or sending (a tab, a step, a region): name each with ASCII letters, digits, `.`, `_`, `~` and `-`
(`#q3-costs`), and on load and on `hashchange` show the view `location.hash` names, or the first view when it names
none. Everything else stays in the page. `#comment-…`, `#sidebar`, `#settings`, `#customize`, `#upgrade` and `#downloads` are the Shell's;
`#/path`, `#key=value`, `pushState` paths and query strings do not travel. The hash shows in history and in copied
links: never put a key, a token or a private value in it.

## Where things go

- `<root>/index.html`: the page. `<root>/<anything>`: files it loads by relative URL.
- Data over about 100 KB is a file of its own next to `index.html` (CSV, or JSON: one array, one record per line)
  that the page loads with `fetch()`: whoever changes the page next reads all of `index.html`.
- A thumbnail, only when the person asks for one: a PNG or JPEG of about 1200×630 (at most 1 MB) beside the page,
  named within the first 8 KB of the page's `index.html` by `<link rel="artifact-thumbnail" href="thumb.png">`, plus one with
  `media="(prefers-color-scheme: dark)"` for the dark scheme. The library and share previews show it in place of a
  picture of the page, until the person picks their own. Keep one the page already names.
- `<root>/db/`: the page's database (`db`), one JSON file per document. Read and write it with `ArtifactData`, or
  from the page; do not edit it by hand while the page is open.
- `<root>/_blobs/`: files people upload through `assets`.
- `<root>/comments.json`: comment threads (`comments`); answer them with `ArtifactComments`. A comment someone
  clicks onto an element says what it is on (`target`): its `id`, else a selector that finds it, its kind, its words
  and its box in page pixels (`space`: the page's width then, `at.file`). Give the elements people will talk about
  (sections, cards, buttons, headings) an `id`, and keep it when you change the page.
- `.artifact.json`, names starting with `.` or `_`, `db/`, `history/` and `comments.json` belong to Open Artifacts:
  never write them yourself.

## Rules for the page

- One self-contained document. Inline your CSS and scripts, or put them in files beside it. Scripts and fonts from a
  CDN may not load: the page runs on its own origin, a site that hosts it loads them only from the CDNs its operator
  allows, and the person may be offline.
- The page can replace itself: `(await window.openArtifacts.use('artifact')).publish(html)` writes a new `index.html`, as long
  as nobody changed the page since this view loaded it (otherwise it is refused with `conflict`). Every open view then
  reloads, this one too. `publish({"notes.txt": "…"})` writes other files and leaves the view running.
- `openArtifacts` is a taken global name: a top-level `const`, `let`, `class` or `function openArtifacts` in a classic script is a SyntaxError.
- Keep state that must last or be shared in `db`, not in `localStorage` (which stays in one browser, and can be
  empty or refuse). `localStorage` is for one reader's conveniences (a remembered tab, a draft): wrap it in
  `try`/`catch`, and let the page work without it.
- When you change a page, whatever people saved with the old one has to open in the new one, attached to the same
  things: keep the `db` collections, document shapes, `localStorage` keys and ids, or convert the old ones. A page stays open for hours: stamp a time
  when the thing is saved (unless the person edited the time), never keep the time the page loaded.
- Pages on this computer are private to the person until they share them. A page can go to a site (Node or Cloudflare) the person
  publishes it to (`open-artifacts publish`, the Share panel): there each viewer gets the level their role gives, and
  `db` rules decide who writes what. A site that does not run pages refuses it with `unsupported`: say so.
- Never make a page that impersonates a real person or organization, or one that collects passwords or payment
  details.
