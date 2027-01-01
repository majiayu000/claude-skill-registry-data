---
name: supply-chain-3d-sim
description: Build a 3D discrete-event simulation of a business's supply chain (suppliers, plants, warehouses, customers) from its source material (call or meeting transcripts, planning spreadsheets, MRP, ERP, WMS or TMS exports, process maps). The result is one simulated week replayed on a toy-board world (trucks, docks, yards, forklifts, lines, stock piles, shift crews), with the planning files in 2D beside it, plan-vs-floor gaps, Monday moves compared, and one self-contained page that opens on the result and works offline. Use when asked to simulate, model, visualize, replay or "make a 3D model / digital twin" of a supply chain, plant network or operations week.
---

# 3D week simulation of a supply chain

The deliverable is one page that replays one simulated week of a business's supply chain. Below, that business is "the client": a customer, your own company, or a team you support. Goods move in 3D: trucks on roads, forklifts in aisles, pallets on piles, products on lines. Information stays in 2D: the planning files are a side panel. The page shows where the client's own files say "fine" while the floor runs out, and it replays the same week with one planner move.

The `scaffold/` folder next to this file is a working starter kit with a fictional client. Every build starts by copying it, then replacing the example piece by piece.

## When it fits, and what to ask first

It fits when the client's problem is flow over time: shortages, late orders, dock queues, a plan that the floor contradicts. It is not a network optimizer or a forecast. If the user only wants a static diagram, use a diagram instead. The board has one network shape today: suppliers, plants, warehouses and customers. Another shape, such as parcel hubs, needs a new site template first.

You need some of the following:
- a call transcript or notes;
- planning files (MRP or ERP exports, a production plan, a demand plan);
- a process map or site list;
- the story the user wants to show, if any.

Missing numbers are fine: they become marked assumptions. If you were told to build without asking, assume and list everything at the end.

## Non-negotiables

1. **Every number is tagged.** `C` = stated in the call or notes, `W` = read from the client's files, `A` = assumed. Tags live in `scenario.js` comments and on the page (cards, assumptions panel). Never present an `A` as a `C`. When two sources contradict each other, pick one and record the pick as `A`, naming the alternative. A `W` tag goes on a mechanism from the files, never on assumed quantities, and invented IDs read "(example)" (`exampleIds` in `core.js` marks PO numbers in viewer text; set `CLIENT.idsAreExamples: false` when the IDs are the client's own).
2. **Client data stays in the client's project folder.** It never goes into this skill folder, a shared template or another client's build. Before reusing a past build, grep it for the old client's names.
3. **Goods in 3D, information in 2D.** Plans, MRP runs and POs are cards in the files panel. A blue ring on a site is the only 3D trace of information. Don't build a "planning department" on the board.
4. **Only problems get words.** Green badges are quiet dots. Labels appear for amber or red only, and only past a threshold (a line stop under 30 minutes is routine). `tools/audit.mjs` flags zones that are not green for most of the week. "What matters now" lists at most 3 items.
5. **The renderer never simulates.** `model.js` runs the whole week first (seeded, event-driven) and returns a log. The 3D view is a pure function of (log, t), so seeking, speeds and the what-if comparison are exact.
6. **Same seed, same week.** Each process draws from its own named random stream. No run may write state onto the scenario or layout objects, because the baseline and the what-if share them. `tools/audit.mjs` checks the result: the baseline must be identical when run twice.
7. **The what-if compares two or three moves a planner could make on Monday; each must be allowed, and each has a cost marked assumed.** For example, a PO already on a truck is locked. The replay plays one move at a time. Verify every outcome in the model before writing any sentence about it.
8. **Open on the result, and say it is simulated.** The result card opens first, built from the run's own numbers, and the end of the week lists every late order. The banner "Simulated week · events assumed · logic from your files" stays on the main view. The page loads offline (three.js is bundled). What makes a replay valuable and what costs trust is in `references/client-value.md`.
9. **Verify before you claim.** Check the Blender previews and the browser at 1440×900, 1024×768 and phone size. Check the what-if toggle, the strict-CSP copy, and that the console has no errors. Report what you checked and what you couldn't check.

## Workflow

Each phase ends with its gate. Don't start the next phase until the gate passes.

### 0. Set up (5 minutes)
```
rsync -a --exclude build --exclude dist --exclude preview --exclude node_modules <this skill>/scaffold/ <client project>/sim/
cd <client project>/sim && python3 tools/layout.py && node tools/audit.mjs
```
The project folder lives with the client's other files (for example `<client folder>/sim`), not in this skill. Don't copy the generated `build/`, `dist/`, `preview/` or `node_modules/` folders.

Check that the tools exist:
- Python 3;
- Node 20.10+ or 18.20+ (`node -v`; `scenario.js` imports JSON with `with { type: 'json' }`). If an older node comes first on PATH, run `PATH="$NODE_DIR:$PATH" node ...` and set `NODE_DIR` for `build_web.py`;
- Blender (`blender --version`; on macOS `brew install --cask blender`).
**Gate:** the example builds and the audit passes on this machine.

### 1. Intake: the fact ledger (`references/intake-and-fact-ledger.md`)
- Read everything once. Then build the ledger (`templates/fact-ledger.md`): one row per fact, with its tag (C/W/A), the source line, and the step of the client's process map it belongs to.
- Extract the network: suppliers, plants (own and co-manufacturer), repack or kitting sites, warehouses and 3PLs, customers and channels. Record which lanes the materials confirm.
- Extract the planning chain: who or what produces which file, when, and what it hands to whom.
- List the contradictions and your pick for each one.

**Gate:** every site, lane, line and planning step on the board traces to a ledger row.

### 2. Board (`references/board-and-layout.md`)
- Set the client's name, title, tagline and brand colours in `config/client.json`. Otherwise the page ships as "Example Co.".
- Columns follow the flow left to right, and their titles are the client's own process steps: procure, make, (repack), distribute, sell.
- Use the templates in `tools/layout_lib.py`. `Plant` lays out docks, material piles, lines and staging, `Warehouse` lays out racks and staging, and `Depot` and `Endpoint` are compact. Keep suppliers and customers compact: merge minor suppliers into one depot, and draw customers as end points with no interiors.
- Run `python3 tools/layout.py` and look at `build/layout_top.svg`.

**Gate:** the aisle graphs build (the library refuses disconnected ones), and the top view reads left to right.

### 3. Scenario (`references/scenario-and-model.md`)
Fill `web/src/scenario.js` field by field from the ledger:
- SKUs with BOMs, materials, nodes and calendars;
- lines (rates, runs, destination splits) and lanes with their evidence;
- the stock policy, warehouse stock and orders;
- the planning cycle and the files panel;
- site facts and assumptions.

Keep ids in sync with `layout.py`. Before simulating, `validate()` checks every cross-reference (pile materials, BOM materials per line node, staging destinations, calendars, suppliers, files, issues, orders) and names the bad id.

Kitting at a warehouse is built in (`S.KITTING` plus `Warehouse(..., work_tables=n)`). Other client processes follow the same pattern (`references/scenario-and-model.md`).

**Gate:** `node tools/run_model.mjs` runs, every line makes product, and orders mostly ship.

### 4. Story (`references/story-and-what-if.md`, `references/plan-vs-floor.md`)
- Pick the bottleneck the materials point to. Put it where the file says "fine" and the floor runs out: pooled locations, holds, 3PL rows, re-dated past-due POs.
- Add one midweek demand event (an `EVENTS` entry: orders confirmed late, plus a replan) and two or three imperfect inbounds (`ISSUES`: short, late, pastDue).
- Write the what-if: the default Monday move (`WHAT_IF.actions`: a material transfer, or the expedite of a past-due PO), one or two `alternatives` the model plays, and `considered` moves it can't, each with a cost marked assumed. Set `RESULT` (the stock and line the story turns on, and the move in plain words).
- Tune with `node tools/audit.mjs` until the baseline shows the problem, the what-if fixes it, and something else becomes the next constraint. Then write `EXPECT` so later edits can't silently break the story.

**Gate:** the audit passes. You can explain every late order in one sentence.

### 5. Assets (`references/assets-blender.md`)
`blender -b --factory-startup --python blender/build_world.py`. Look at all four previews: the overview, the close-up and the two asset sheets. Add a load prototype or a line recipe only when the client's goods need one.

**Gate:** you looked at the previews. There are no z-fighting stripes, no floating props, and line lengths match the layout.

### 6. Page (`references/renderer-and-ui.md`, `references/verification.md`)
- Run `python3 tools/build_web.py` and serve the folder (for example `python3 -m http.server 8791`).
- Open `dist/dev.html` and run the checklist in `references/verification.md`:
  - three window sizes, then night and day;
  - the what-if toggle, cards, lanes and the hover leader line;
  - the chips row and the console;
  - `dist/csp_test.html`;
  - the client-value checks (§5): no build words, the banner, the result card and late list, every end point named, offline, the loading guard.

**Gate:** the checklist is green, `grep -c -i "Example Co\|Plant A\|can lid" web/src/scenario.js config/client.json build/layout.json` (grep the inputs, not the page: the page also bundles three.js) finds no leftovers from the example, and you have screenshots for the claims you will make.

### 7. Publish and report (`references/packaging-and-publishing.md`, `templates/report.md`)
- Publish only when the user asked for a shareable page. Artifacts start private; republishing the same file path keeps the URL.
- Sharing routes, best first: a live screen-share; the still image from `node tools/snapshot.mjs` for email and slides; the link, only after the client agrees that their data can sit on the host.
- Report briefly:
  - what the week shows (baseline vs what-if, with numbers);
  - the next constraint;
  - the assumptions grouped by the client's process steps, each marked C, W or A;
  - what you could not verify.

## Commands

| Command | Does |
|---|---|
| `python3 tools/layout.py` | board → `build/layout.json`, `build/layout_top.svg` |
| `node tools/run_model.mjs [--whatif]` | the week headless: lines, stocks, orders, the MRP view, key moments |
| `node tools/audit.mjs` | story, determinism, badge noise and `EXPECT` checks (exits 1 on failure) |
| `blender -b --factory-startup --python blender/build_world.py [-- --no-render]` | `build/world.glb` + `preview/*.png` |
| `python3 tools/build_web.py` | `dist/week_replay.html` (to publish), `dist/dev.html`, `dist/csp_test.html`; bundles three.js (installed into `node_modules/` on the first run) |
| `node tools/snapshot.mjs` | `dist/week_result.png`: the end-of-week board with the result card, for email and slides |

In the browser console, `SIM_API.seek(SIM_API.T(d, h, m))` jumps to a time (minutes from Monday 00:00), and `SIM_API.scenario('whatif')` switches runs and refreshes the panels (`SIM_API.scenario('whatif', '<move id>')` plays another move). `SIM_STATE` exposes the logs, the selection and per-frame timings.

## Reference docs: read the one for the phase you are in

| Doc | Read it for |
|---|---|
| `references/intake-and-fact-ledger.md` | reading the materials, tagging facts, contradictions, what to ask vs assume, confidentiality |
| `references/board-and-layout.md` | columns, templates, what to show and leave out, aisle errors, z-layers |
| `references/scenario-and-model.md` | every scenario field, the process library, adding a custom process, the log contract |
| `references/plan-vs-floor.md` | the file view vs the floor runway, ① ② tags, colours, how to make the gap honest |
| `references/story-and-what-if.md` | designing the week, demand events, issues, the move, tuning with the audit |
| `references/assets-blender.md` | the headless Blender pipeline, prototypes, line recipes, previews |
| `references/renderer-and-ui.md` | three.js structure, panels, badges, label placement, phone rules, theming |
| `references/packaging-and-publishing.md` | the single-file page, CSP, size, publishing and sharing |
| `references/verification.md` | the full checklist and the evidence to collect |
| `references/client-value.md` | design rules: what makes a replay valuable, what costs trust, how it gets shared, the roadmap |
| `references/pitfalls.md` | symptom → cause → fix for every failure met so far |

## The ten pitfalls that cost the most time
1. **Orders due when their warehouse is closed** never ship; the model refuses them. Saturday DCs often close at 14:00.
2. **The floor runway drained at the 7-day average** hides stock-outs at 2-shift sites. It must drain on the production calendar (the scaffold does).
3. **Daily-delivered inputs read as permanently amber.** Flag them only when a scheduled truck is overdue (`metric: 'hours'`).
4. **An old node earlier on PATH** breaks `npx esbuild` and the JSON import in `scenario.js`. Use Node 20.10+ (or 18.20+): set `NODE_DIR`, and run the tools with `PATH="$NODE_DIR:$PATH"`.
5. **Coplanar faces flicker.** Keep the layer heights in `build_world.py`: grass 0, campus 0.08, roads 0.12, yards 0.16, markings 0.2-0.26, slab 0.3.
6. **A low `controls.maxDistance` silently caps the wide fit** and the board spills under the panels.
7. **1 px WebGL lines vanish** at overview distance. Lanes use `Line2` at 2-3 px.
8. **Hidden browser tabs throttle `requestAnimationFrame`.** Boot yields with `setTimeout`, and screenshots of a hidden pane can be stale, so re-read state with `SIM_STATE` instead.
9. **Labels collide on mid-size screens.** The four-way placement and the phone rule (red only) handle it; don't add more labels to fix noise.
10. **Run state written onto scenario objects** (`x._used = true`) leaks from the baseline into the what-if. Keep per-run state in local Sets and Maps.

## Roadmap (not built; details in `references/client-value.md`)
- **More network shapes.** The board is one template: plants, warehouses, customers. Still to build:
  - multi-site retail (many small sites, a site × day heat grid);
  - a cold-chain network (temperature-controlled stock over several weeks, expiry, packing);
  - an import business on a longer clock (the ocean leg, 3PL and marketplace stock).
- **A real past week from the client's data**, ending in dollars, instead of invented events. This needs data access and a confidentiality decision first.
