---
name: house-plan-designer
description: "Turn floor-plan images, black-background CAD screenshots, vector PDFs, DXFs, or multi-drawing sets into a single-file offline HTML interior designer with 2D and 3D views, furniture, ceiling, MEP, flooring and demolition layers, automatic electrical and plumbing routing, estimates, and construction drawings; use for floor-plan to 3D, CAD/DXF/PDF plan conversion, plan restoration, or electrical and plumbing layout."
metadata:
  author: "ZWD11"
  version: "0.0.0+snapshot.dd5a610"
  license: "MIT"
  source: "https://github.com/ZWD11/house-plan-designer"
  source_commit: "dd5a61070ea0a251fb13a141cd9a282be36fd292"
---

# Floor Plan to Interior Designer Web Page

Produce a single-file HTML file that opens offline with a double-click. Its interface and features are the complete floor-plan interior designer, except that the sample floor plan is replaced by the user's drawing.
The template `assets/template.html` is packaged from the designer project (source and this skill repository: <https://github.com/ZWD11/house-plan-designer>). **Do not modify the template.**
You have only one task: write an accurate **HouseSpec (floor-plan description JSON)**; see `reference/spec-format.md` (**read it before starting**).

## Environment (first-time setup)

- Python: `pip install numpy pillow opencv-python scipy pymupdf ezdxf pypdf` (scipy is used by rectify.py for perspective fitting). Node: run `npm install` inside `scripts/` (it installs only puppeteer-core).
- Works on Windows, macOS, Linux, and cloud containers. The browser is found automatically by `scripts/browser.mjs` (`CHROME_PATH`, then system Chrome / Edge / Chromium, then the Playwright cache). Root and container environments automatically use `--no-sandbox`. Without a GPU, QA automatically enters slow mode. See `reference/env-cloud.md` for details, npm registry settings, and how to run acceptance without a GPU.

## 0. Clarify before starting (make a confirmation checklist and present it again at delivery)

1. **One-to-one reproduction** of everything in the drawing (furniture, cabinets, sanitary fixtures, symbols, electrical panels) followed by adding what is missing, or placing only the major furniture shown and filling in the rest with the best matching set? Default: one-to-one.
2. **Common areas** (elevator lobby, stairwell, strong- and weak-current shafts, air shafts, pipe shafts): reproduce them or not? Default: reproduce walls and equipment, and do not place furniture.
3. Parameters not marked in the drawing: **floor height, slab thickness, and glass or windows with unknown sill height**. If you cannot ask the user, estimate them using common practice, write `heightFrom: "estimated"`, and mark openings `unsure`. The designer's Annotations page reminds the user.
4. With two drawings (original drawing plus design drawing): which drawing governs the structure? Default: walls from the original drawing and furniture from the design drawing; see `route-dual.md`.
5. List any **symbols you do not recognize** and ask the user instead of silently skipping them.

## 1. Choose the recognition route

| Input | Route (read the corresponding file) |
| --- | --- |
| Floor plan, screenshot, scan, or bitmap-only PDF (render at 200 dpi to PNG with `fitz`) | `reference/route-image.md`: **first straighten it with rectify.py using dimension chains** (removes phone-camera and screen-photo perspective, scan skew, and uneven scale in the drawing), then recognize it with analyze.py |
| **Black-background CAD screenshot** (model-space screenshot with colored lines) | `route-image.md`, section "Black-background CAD screenshot": cadshot.py separates colors and finds the grid to set the scale, then `analyze.py --wall-color cyan`; read dimension digits with `dimocr.py` |
| CAD vector PDF (stays sharp when zoomed, `get_drawings()` contains thousands of entities) or DXF | `reference/route-cad.md`: cadvec.py; dimensions follow the dimension labels exactly to the millimeter |
| cadvec reports "wall thickness not recognized", recognizes only half the walls, shatters numbers into lines, or the PDF has one layer per page | `route-cad.md`, section "Fallback": cadpair.py (separates layers by line color and width, pairs parallel lines into walls, recognizes columns as gray blocks, and shares the origin across pages) |
| Several layers side by side on one page, or outlined walls break at every junction (measurement software) | `reference/route-building.md`: cadsplit.py |
| A decoration company's complete "furniture layout drawing" DXF set (several sheets, nested blocks, garbled text) | `reference/route-dxf-layout.md`: dxf_prepare, dxfinventory, and dxfaudit |
| **Original drawing plus decoration furniture layout drawing as two images** (walls from the original drawing, furniture from the design drawing) | `reference/route-dual.md`: dimticks.py and align2.py align them automatically |
| DWG | Ask the user to save it as DXF or export SVG (most accurate), then take the CAD or whole-building route above |

Residential-complex additions: multi-story homes, duplexes, and stairs use `route-building.md`; office buildings, training centers, and core tubes use `route-office.md`; detached villas with garages, courtyards, double-height spaces, and elevators use `route-villa.md`.
Read `reference/cad-conventions.md` for CAD drawing conventions, the **furniture layout drawing legend** (30 symbols misread three times in real projects), and structural systems and load-bearing determination. **Read it whenever you take the CAD route or the drawing contains furniture.**

## 2. Read the drawing: first produce a "drawing symbol to model" list

Zoom in block by block and inspect the entire drawing (zoom 4x when unsure). Record the overall dimensions and **every** segment of each dimension chain, room names, doors (swing direction, hinge, and whether the space outside the door is inside the dwelling), window types, load-bearing walls, columns, smoke flues, pipe shafts, risers, floor drains, electrical panels and meter boxes, air-conditioner louvers, the north arrow, labeled areas, and every furniture and equipment symbol.
Organize these into a table with columns for symbol, position, quantity, and corresponding key or treatment, and attach it at delivery (see `reference/furnishing.md`). If the drawing has no dimensions at all, ask the user for one known dimension and state at delivery that the scale is estimated.

## 3. Write HouseSpec

Write it with a Python generator script (see `reference/example-gen*.py`); do not hand-write JSON. Read the recognition script's `draft.json` or `building_draft.json` and amend it instead of rewriting the walls.
- Preserve runtime-matched Chinese values. Room names, built-in site cities, common-area labels, and DXF layer names are matched against Chinese keywords or names by the bundled scripts. When a HouseSpec must stay ASCII, write the Chinese text with JSON Unicode escapes (for example a room name as `"\u5ba2\u9910\u5385"`); JSON decoding restores the original characters. Do not replace these values with English translations: English-only room names are treated as other by `autoElec` and do not trigger the automatic finish defaults. See "Runtime names and keywords" in `reference/spec-format.md`.
- Convert pixels to millimeters with `axismap.Axis`, anchored by dimension labels; do not multiply everything by one scale factor (`route-image.md`).
- Write every dimension chain into the spec's `dims` and `expectDims`; check reconciles each tick automatically (`workflow-check.md`).
- When the drawing labels room areas, write `area` (square meters) for every room; check reports "area mismatch" and "rooms merged" (`spec-format.md`, section "Rooms").
- Determine load-bearing status from the structural system. For inferred walls, write `bearingFrom: "inferred"`; when unsure, add `comments` (`spec-format.md`, section "Comments and items to confirm").
- **Every comment in a generator script must occupy its own line; never use end-of-line comments.** When a script replaces code, inserting a comment into the middle of a line swallows the rest of that line (this silently dropped a wall in real work). build.py emits `[warn]` if the wall count is lower than in the previous run.

## 4. Build and self-check (loop until 0 errors and 0 warnings)

```bash
python scripts/build.py <workdir>/spec.json -o <workdir>/check.html
node scripts/check.mjs <workdir>/check.html <workdir>/check
```

Review every item in `report.json` (dangling wall ends, swallowed walls, angled walls, lost doors and windows, room areas, `dimIssues` dimension-chain deviations, `dimConflicts` contradictions in the drawing itself, and `issues`), and always look at `overlay.png`, `plan2d.png`, and `view3d.png`. See `reference/workflow-check.md` for details.
**Always run five reconciliations before delivery**: the forward wall audit `wallaudit.py` (misread glass, openings, or columns), the **reverse wall audit `coverage.py`** (walls present in the original drawing but missing from the model, wall-face offsets, and consistency at least 98%), the dimension chain `dims`, **door swing direction `doorcheck.py`**, and the furniture overlay `furnoverlay.py` plus the designer's own placement checks (curtain clearance, sliding-door tracks, and tall cabinets blocking windows). Write each room's labeled area into `area` and reconcile every room. When the user says "recheck the whole building", run the full set rather than fixing only the point they mentioned.
When the user points out an incorrect 3D detail, capture a close-up first with `node scripts/closeup.mjs designer.html x y direction out.png`, then fix it.

## 5. Furnish with furniture, appliances, and MEP (do this by default)

Reproduce what the original drawing shows one-to-one (type, position, size, orientation), while keeping door leaves operable and giving every door a passage of at least 700. For items not drawn, add a complete set of furniture and appliances appropriate to each room's function. `autoElec: true` lays out MEP points and routes automatically.
For drawing-reading tips, the furniture library (including the added risers, outdoor air-conditioner units, louvers, meter boxes, angled open shelves, modular sofas, bay-window benches, ornaments, U-shaped cabinets `kit.d2`, doorless hanging areas `hangOpen`, and fan-shaped double-flight stairs `stairDogleg`), realistic renovation placement, and MEP rules, read `reference/furnishing.md` and `reference/mep-rules.md`.
Ceilings: write `ceil` for each room (flat ceiling, perimeter drop, coffered tiers, floating ceiling, aluminum panels, or wood finish; light troughs automatically add LED strips; curtain boxes and plaster crown moldings are supported); use `ceilZone*` for local ceiling features.
Write LED strips, magnetic tracks, and linear lights as `elec` entries with `pts`. See `reference/spec-format.md` for newer furniture keys such as central air conditioning, fresh air, and courtyard features (lawn, gravel, water feature, and flower border).
For non-rectangular furniture or cabinets (one end cut at an angle inside an acute wall corner, or a trapezoidal countertop), use `quad` for deformable geometry. If the drawing shows a downlight array or the user gives light spacing or distance from the wall, write `lighting` for the room (see `spec-format.md`).
For special shapes present in the drawing but absent from the library, assemble them with `free*` free-form models, or tell the user at delivery to build them in the designer's Shapes workbench (sketch, then extrude, revolve, loft, or boolean).
**`[error]` and `[warn]` must be cleared before delivery** because the user treats orange markers on the Check page as errors. For items that genuinely cannot be fixed because the original drawing is drawn that way, explain each one at delivery.

## 6. Deliver

```bash
python scripts/build.py <workdir>/spec.json -o <folder containing the image>/<plan-name>-interior-designer.html --zip
node scripts/qa.mjs <plan-name>-interior-designer.html <workdir>/qa --lite --quick
python scripts/qa_files.py <workdir>/qa
node scripts/elecaudit.mjs <plan-name>-interior-designer.html
```

- The second command runs full functional QA and automatically uses slow mode without a GPU. The third checks whether the exported files can be opened (0 files means failure). The fourth audits MEP room by room: lights, switches, outlets, associations, heights, and position near doors; every failed check must be cleared.
- Deliver only after all QA passes (manually inspect screenshots for every unverified item marked with a warning), and **always review `qa/shots/` manually**. QA options, pass/fail rules, and the rule against running QA while rendering are in `reference/delivery.md`.
- Deliverables to the user: the HTML path and zip (HTML, original image, generator script, spec, and screenshots; give the user the zip when they ask how to download), `plan2d.png`, `view3d.png`, the **confirmation checklist**, the five reconciliation results (including coverage consistency), the "drawing symbol to model" table, places that may differ from the original drawing, whether the scale is estimated, and the basis for load-bearing decisions. Usage notes are in `delivery.md`.

## Recognition regression benchmark

After changing recognition or reconciliation scripts (analyze, rectify, wallfit, coverage, or doorcheck), run:
`python scripts/bench.py --root <directory containing *_design cases> --out <same directory>/_bench`
Use accepted floor plans as ground truth, measure wall recall, precision, centerline error, consistency, and door-arc recognition rate, and compare the direction of change (up or down) with the previous run. Do not deliver changes that regress.

## Updating the template

After the designer project changes features, run `npm run skill:sync` in the project directory. It packages and copies the template to this skill's `assets/template.html` and updates `reference/catalog-sizes.json`.
The code that loads preset floor plans is in project `src/model/spec.ts` (`planFromSpec` and `window.__PRESET__`) and `src/app.ts` (`initApp` and `samplePlan`). Self-check rules are in `src/checks.ts`, and automatic MEP routing is in `src/model/autoelec.ts`.

## Related skills

- `delivery-and-review-workflow` for scope, acceptance, and handoff when converting a floor plan.
- `testing-strategy` and `ui-evidence-and-recheck` when changing this skill's scripts or verifying rendered output.
- `code-change-practices` when adapting the generator or reconciliation scripts.
