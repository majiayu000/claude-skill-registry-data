---
name: create-workbench
description: "Build: use when a page fed with the project's real data would help work on something with the person (compare model answers, walk an agent call by call), or one must change. Produces the page and its skill."
---

**The tool**: `T="npx -y swarmstorm@2"`, then `$T <tool> …`; Node 22.5 or later.

**A workbench keeps how a recurring kind of work is done with the person, as a dev tool fed the project's real data**, so the next session does not align from scratch. It has two users: the person, who needs a clear page opening on what is being tried now, and the agent, who needs it cheap to read, change and check. It is judged by the time from "what if…" to the result seen.

- **Mid-session, propose it in one line at a pause** when the session spent turns aligning on how to do a kind of work, that work recurs, and real data could show it; one no ends it for that work.
- **Two things are produced**: the page, in the data home, and the project's `workbench-<bench>` skill holding the feed and the steps to operate it. **The agent operating the bench owns it**, keeping page, feed and scripts true and fast as the project moves.
- **A bench is never tested**: it changes with every idea; it is checked by running (the feed's loud failures, `check.mjs`, the screenshot, the person).
- **The person sees every change** in the watched browser before the next question; a bench described in chat was not seen.

## Before building

- **A `workbench-<bench>` skill whose scope covers the question**: add it there as a view or a mode, never a second bench.
- **Read the sources first**: the files the project produces that the bench shows, where they live, their exact shape, the code that writes them.
- **The watched browser**: the project's own when its local skills name one; else Playwright's Chromium, headed, `--remote-debugging-port=9222`, said and stopped at the end.

## Define, through the `interview` skill

Each answer written into the bench skill's head as it lands: **the scope** (a kind of work on a part of the product, as wide as its sources allow) and the label; **the sources**; **the feed's kind**, *derived* (rebuilt from the sources each run) or *log* (appended, never rewritten, for data that cannot be produced again); **what the person does on it** (compare, judge, pick, measure), which the controls follow; **the steps operating it takes**, each a script.

## Build, live

1. **The page**: `$T workbench-page <path> --label "<label>"` at the path aiview gives for `YYYY-MM-DD-<bench>.workbench.html`, through the `aiview` skill (kind `workbench`, tag the bench and `trace` for a walk, the work's group), opened in the watched browser. The bench's code goes between its `<!-- bench-code -->` markers, put on by `code.mjs`. One page per run: the page's code lives in the skill, the feed's `init` makes each page and `refresh` replaces the code block as `page.mjs --replace` does.
2. **The feed**: `$T workbench-data-folder --copy-to <the skill's scripts/>`, then `feed.mjs` over it, writing the sidecar `YYYY-MM-DD-<bench>.workbench/` beside the page; derived feeds call `writeDerived` and take `--watch`, log feeds take verbs calling `appendEntry` and `annotate`. Read `references/sidecar.md` before the feed or a view.
3. **Then one change at a time**: write, read the screenshot, show the person, ask the next question.

## The page

- **The bar opens on the label**; the rest is whatever the bench needs.
- **Controls are Basecoat** (`btn`, `card`, `tabs`, `badge`, `input`, `select`), layout the page's own CSS, colours only through aiview's variables (`--primary`, `--muted`, `--border`, `--ok`, `--warn`, `--danger`) beyond data hues; what the bench shows of the product, in the project's design language.
- **JSON always through `jsonTree`** with its toolbar, never a `<pre>`: `references/json-data.md` when any JSON is shown.
- **It opens on the current question, each thing shown once**: a view nobody looks at leaves with its code and feed fields.
- **The data is the project's, byte for byte**, never reshaped: the page adapts to it. Only the feed writes the sidecar, and the feed lives in the skill, never the data home. No CDN; data only by relative fetch through aiview's bridge.
- **Data standards** (`references/sidecar.md` holds the API): the loader `bench` is the only reader; views load on demand, async through `bench.view` (`data-ready`, the path and status on error), never blank (`loading <run>`); large data folds; files cached by name; the person's place kept through `bench.state`.

## Ergonomic for the agent

- **Scripts built with each view or control**: open a view, set controls, screenshot, read back as text; never hand-written browser calls. **The loop is one command** (feed, reload, screenshot), named in the skill's *Iterating*.
- **One terse CLI with verbs**: a short summary by default, `--full` for everything, `--json` for machines; the agent reads summaries and diffs, never the raw files.
- **To the person's phone in one command, past the agent's context**: `shot --mobile` prints a PNG's path, `--md` writes a phone-laid-out file; the agent sends the file unread.
- **The bench's code is read by its marker**, never the whole page. The feed writes only what a view shows. `check.mjs` and `shot.mjs` load the aiview URL, never `file://`, wait on `data-ready`, fail on `data-error`.
- **A bench with its data inside the page** is reworked to this shape when next touched, in the order `references/sidecar.md` ends on.

## The bench's skill, proof, handoff

- **`workbench-<bench>/SKILL.md`** in the project's local skills, every deterministic step a script in its `scripts/`, in the shape of `references/bench-skill.md` (read first; the sentences outside its brackets carried as written).
- **Prove it**: the feed run from a clean shell, the page reloaded with real data in the watched browser, one walk with the person. A bench whose feed never ran is not handed over.
- **Handoff**: the page's URL, the skill's path, the sources and the feed's kind, what was walked.
