---
name: materialcraft
description: >-
  MaterialCraft is the ArtCraft team's open-source pure-Rust node-based procedural material designer:
  build tileable PBR materials from primitives and a 549-package SBS library in a node graph, preview in
  2D and on a CPU-rendered 3D model, and export maps, MaterialX OpenPBR or a procedural `.mcmat`. Native
  documents are `.sbs` packages and self-contained `.mcraft` archives; `.mcmat` materials are procedural
  recipes TextureCraft paints and re-cooks. Trigger whenever the user mentions MaterialCraft — or an
  `.sbs`, `.mcraft` or `.mcmat` material — asks what it does, how to script, automate or headlessly
  drive it (`materialcraft-cli`, MCP, the JSON control channel), wants a material built or exported,
  MaterialX baked, a material published, or the app troubleshot — and when the job is "make me a
  tileable brick material" or "export base color/normal/roughness maps". Not for painting textures onto
  a mesh (that is TextureCraft). Read this first.
---

Matches MaterialCraft 0.5.0.

# MaterialCraft

**Start here.** Node-graph procedural PBR material designer: `.sbs`/`.mcraft` documents, `.mcmat` procedural materials, map and MaterialX OpenPBR export.
- Route: headless `materialcraft-cli` (12 subcommands) → `materialcraft-cli mcp` (21 tools) → `--control <port>` JSON channel → GUI.
- Version check: `"/Applications/MaterialCraft.app/Contents/MacOS/materialcraft-cli" --version` must print `materialcraft-cli 0.5.0 (...)`; the bundle CLI is not on `PATH` by default.
- First move: `materialcraft-cli info <file>` to inspect a package, or `commands --filter <text>` before scripting an id.
- Biggest limit: no GPU renderer and no in-app mesh-map baker; the 3D view is CPU-only (BVH ray casts, CPU displacement).

## Overview

MaterialCraft is an open-source (MIT OR Apache-2.0), pure-Rust **node-based material designer** for
procedural, tileable PBR materials — the ArtCraft suite's material-authoring app, modelled on the
professional node-graph material workflow. It is SBS-first: the document is SBS XML (`.sbs`)
or a self-contained MaterialCraft Project (`.mcraft`), and Rust implements only native primitives,
while SBS library graphs — 549 packages including 954 reusable functions — load from the library
folder. It is in active development: `ROADMAP.md` records 494 exact cases out of 546 measured roots
and states that full numerical compatibility, reference-application reopen and arbitrary SBS round
trips are **not** established. It runs on macOS, Windows, Linux and FreeBSD and in the browser
through WebAssembly. Source: GitHub `storytold/materialcraft`.

The governing idea matches the suite: **every user-visible action is an engine command with a stable
id** (`graph.wire.insertDot`, `graph.instance.add`, `material.cook`, `file.saveAll`, … —
`crates/engine/src/commands.rs`), and the UI, `materialcraft-cli`, the JSON control channel, the
JSON-lines server and the MCP server all run commands through that one registry. A cook is
content-addressed and cached, only nodes downstream of an edit re-cook, and a superseded background
cook is cancelled.

## Capabilities

### One command registry, several ways in

- **137 engine command ids over 43 registry modules** (`crates/engine/src/commands.rs`
  `command_specs()`; 137 unique `cmd!` literals, and the bundled CLI prints the same set):
  `graph.*` 66, `view.*` 20, `file.*` 14, `edit.*` 13, `library.*` 8, `folder.*` 5, `package.*` 3,
  `explorer.*` 3, `session.*` 3, `material.*` 2. Also in the set: `file.saveAll`,
  `graph.grid.size`, `library.cache.clear`/`configure`, `material.cook`/`info`,
  `view.2d.copyImage` and eleven `view.3d.*` camera/light/state/render ids. Read
  `references/commands.md` for the full index; `materialcraft-cli commands --filter <text>` prints
  params, menu paths, shortcuts and enabled state.
- **CLI `materialcraft-cli` — 12 subcommands** (`apps/materialcraft-cli/src/main.rs` `SUBCOMMANDS`):
  `info`, `publish`, `commands [--filter]`, `nodes [--filter] [--category]`, `run <input>
  <command-id> [params] [-o out]`, `batch <script.json>`, `new <template> <out> [--size --name]`,
  `cook [--graph --graph-path --set --size --input --preset --full]`, `export <input> <dir> [--graph
  --graph-path --set --format --depth --size --pattern --profile --input --preset --out
  --displacement-scale --normal-format]`, `render <input> <out.png> [--size --view 3d|2d --scene
  --node --yaw --pitch --graph --graph-path --set --tiling --displacement --full --hq]`,
  `mcp [--headless --when-closed launch|headless|error --read-root --write-root --automation-*-root
  --bridge --token]`, `serve [--port --read-root --write-root …]`.
- **Control channel** `materialcraft --control <port>` — loopback TCP, one JSON object per line,
  `{"id","method","params"}` → `{"id","ok":true,"result"}`. **The first request must authenticate**,
  directly (`auth` with the token) or through the framework's challenge handshake (`auth.challenge`,
  then `auth` with the proof), which never sends the token. The desktop app accepts **only a 64-hex
  token** (`MATERIALCRAFT_CONTROL_TOKEN`, e.g. `openssl rand -hex 32`) or the per-launch token file
  `<temp>/materialcraft-control-<port>.token`; the file is created owner-only (0600) after bind and
  refused when it is a symlink, not a regular file, foreign-owned or group/other readable. One auth
  attempt in 10 s; 16 connections; 30 s idle close; 60 s reply timeout; 1 MiB request line
  (`docs/control-protocol.md`, `apps/materialcraft/src/control_server.rs`,
  `crates/automation/src/security.rs`). The token grants full command authority, including host
  file access.
- **JSON-lines server** `materialcraft-cli serve` — **12 methods** (`crates/automation/src/rpc.rs`
  `METHODS`): `ping`, `methods`, `session.inspect`, `command.list`, `command.run`, `command.batch`,
  `package.open`, `package.save`, `bitmap.import`, `outputs.export`, `material.export`, `render`.
  On `--port` it takes 16–1024 printable-ASCII tokens; its headless transport caps a line at 8 MiB.
- **MCP server** `materialcraft-cli mcp` — **21 tools**
  (`crates/automation/src/server/material_craft_mcp.rs`): `session_inspect`, `command_list`,
  `command_run`, `command_batch`, `library_list`, `graph_new`, `node_add`, `node_connect`,
  `node_param`, `package_open`, `package_save`, `bitmap_import`, `outputs_export`, `material_export`,
  `view_render`, `view_screenshot`, `ui_screenshot`, `ui_inspect`, `ui_menu_invoke`, `ui_input`, and
  **`agent_folders`**. **Two modes**: plain `mcp` follows the open window while *Preferences
  ▸ AI Agents ▸ Let AI agents use this window* is on (the CLI reads the window's
  `agent-connection.json`, so the client config holds no port/token; files are confined to the agent
  folders, default `Documents/ArtCraft/Agents/MaterialCraft`); `mcp --headless --read-root <dir>
  --write-root <dir>` runs without a window, and without roots has no file access. `--bridge <port>`
  is **deprecated** (`docs/control-protocol.md` “Set up MCP”).
- **The app's control table** adds 10 methods beyond the framework's transport
  (`crates/ui-egui/src/control.rs` `dispatch` + `handle_inner`): `command.run`, `command.list`,
  `session.inspect`, `ui.inspect`, `ui.menu.list`, `ui.menu.invoke`, `ui.set`, `ui.input`,
  `view.screenshot`, `ui.resize`; the framework supplies `auth`/`auth.challenge`, the
  `ui.click`/`focus`/`move`/`wheel`/`key`/`type`/`release`/`drop` input methods, `ui.dialog.*` and
  `ui.screenshot`. `ui.input` sends synthetic mouse/keyboard events frame by frame — the fallback
  when no command fits.

### Packages, Explorer, linked graphs

- **Native `.sbs`** — SBS XML with functions, pattern graphs, typed value ports, frames, comments,
  pins, parameters, and bitmaps/SVGs embedded or under an adjacent `resources/` directory
  (`crates/formats/src/sbs/`); saving writes XML plus resources atomically.
- **Native `.mcraft`** — a MaterialCraft Project ZIP holding exactly one root SBS (`package.sbs`)
  and `resources/`, no manifest and no private graph payload; cross-package references become
  `mcraft://<identity>!/…` inside the archive (`crates/formats/src/project.rs`). `file.save`/
  `saveAs`/`saveCopyAs` pick the container from the path; autosaves are `.mcraft`, kept as numbered
  versions (`crates/ui-egui/src/autosave_versions.rs`). Archives validate traversal, duplicate
  entries, symlinks and malformed data; limits are 100 000 entries, 256 MiB per member and 1 GiB of
  expanded bytes.
- **Several packages open at once** — `package.activate` switches without losing selection, views or
  undo; `package.close`/`closeAll` refuse modified packages unless `discard: true`; `file.saveAll`
  saves every modified package; `session.inspect.documents` lists each package's id, path,
  active/modified state and graphs (`crates/engine/src/{package_commands,save_all_commands,inspect}.rs`).
- **Explorer** — graph and folder trees, resources and context menus:
  `folder.create/rename/remove/attributes/properties`, `explorer.copy/paste/move`; empty folders
  persist as SBS groups; the root Resources name is reserved; copies retarget references between
  copied graphs. Enter/F2/Delete act on the hovered Explorer selection
  (`crates/engine/src/{folder_commands,explorer_clipboard_commands}.rs`,
  `crates/formats/tests/explorer_folders.rs`).
- **Linked graph instances** — `graph.instance.add {document, graph, at?}` instances a compatible
  graph from another open package (it must have an output); cycles are rejected and the target
  stores a file reference plus connector metadata, not a copy. `graph.instance.reference` resolves a
  source without editing; a missing source keeps cached connectors and reports a cook error
  (`crates/engine/src/{graph_instance_commands,linked_packages}.rs`).
- **Undo is configurable** — `session.history {undoLimit?}` sets retained steps per package,
  1–10 000, default 200; `edit.undo`/`redo` take `{document?}`; multi-command gestures merge into
  one undo entry (`crates/engine/src/{history_prefs,document_history_commands}.rs`).

### Nodes, functions, patterns, library

- **Primitive catalog — 29 entries**: 24 `Atomic nodes` + five `Graph items`
  (`crates/nodes/src/atomic/catalog.rs::defs()`; live split from `materialcraft-cli nodes`).
  Atomic: bitmap, blend, blur, channels shuffle, curve, directional blur/warp, distance, emboss,
  FX-Map (`fx_map`), gradient (dynamic), gradient map, grayscale conversion, HSL, levels, normal,
  pixel processor, sharpen, SVG, text, transformation 2D, uniform color, value processor, warp.
  Graph items: Dot (reroute), input color, input grayscale, input value, output. Repo docs count Dot
  as a primitive (25 + 4); the registry and CLI put it under Graph items (24 + 5).
- **Functions — 85 operations** (`crates/nodes/src/function/catalog.rs`): constants/variables by
  type, vectors/swizzles, samplers, casts, operators, logical/comparison, 18 math functions and
  control (`sequence`, `ifelse`, `while`, `passthrough`). Function graphs are package items with a
  flat operation menu, editable constants and a designated output node
  (`crates/core/src/function_graph.rs`, `crates/nodes/src/function/`).
- **Bundled SBS library — 549 packages, 954 functions, 869 entries.** Every `.sbs` under
  `assets/sbs` (or `MATERIALCRAFT_SBS_DIR`) loads once per process
  (`crates/engine/src/node_library.rs`); `library.functions` returns **954** function definitions
  and `library.tree` lists **869** addable entries across 14 top-level categories (Filters 197,
  Functions 184, Texture generators 154, Function nodes 84, MCF functions 47, Mesh-based generators
  43, Material filters 38, Spline & Path tools 36, PBR materials 26, 3D view 16, Values 9, Atomic
  nodes 28, Graph items 4, FxMap nodes 3 — the tree's UI grouping differs from the node catalog:
  Dot, comment, frame and pin sit under Graph items there). The converted `functions.sbs` holds
  **171 functions / 2 334 function nodes** (`crates/formats/tests/function_library.rs`). Discover
  with `library.functions`/`library.tree`; insert with `library.function.add` (default
  `sbs://functions.sbs`) or `library.add {entry}`. Function instances are capped at 8 levels /
  4 096 nodes per graph / 8 192 across expanded calls
  (`crates/engine/src/function_library.rs`, `crates/nodes/src/function/resolve_instances.rs`).
- **Patterns (FX-Map) — 4 kinds**: Quadrant (`paramset`), Switch (`markov2`), Iterate (`addnode`),
  Dot (`passthrough`), with iterative traversal, cycle detection and node/execution budgets
  (`crates/nodes/src/pattern/`, `crates/core/src/pattern_node_kind.rs`).
- **Graph editing** — wires, reroute dots, frames, comments, navigation pins, node enable/disable,
  base parameters (size, format, seed, tiling), duplicate/paste with or without links, align,
  rename, upstream/downstream selection, `graph.createFromSelection` and presets. Wires are
  first-class: click/Shift-click/Ctrl-click to select, Delete to remove, `X` to swap two, drag or
  double-click to insert a reroute dot, right-click wire menu (`graph.wire.insertDot`/`swap`/
  `delete`, `crates/engine/src/wire_cmds.rs`, `docs/wires-and-alpha.md`).
- **Exposed inputs and parameter functions** — `graph.exposed.add/set/delete` build typed inputs,
  `graph.exposed.prepare` previews without changing the graph; `graph.node.function`/`bind` attach
  an owned function or typed input driver to a parameter, `graph.node.reset` removes it; `graph.function.variables` suggests typed system
  variables; `session.environment` supplies time, UV tile and normal-format values without editing;
  `graph.context` edits physical size, pixel ratio and tiling
  (`crates/engine/src/{exposed_input,parameter_function,evaluation_environment,graph_property}_commands.rs`).

### Cook, export, portable materials

- **Cook** (`graph.cook`, `material.cook`, `cook`, `command.run`) with per-node timings and errors, a
  content-addressed cache across all cores, scheduling only downstream nodes, and cancellation of
  stale cooks (`crates/eval/src/cache.rs`, `crates/engine/src/preview_cook.rs`). Cook-worker panics
  are caught; the desktop UI cooks on a worker thread and keeps drawing the last results.
- **Map export** — `outputs.export`/`file.export` cooks at full size and writes selected outputs:
  **7 formats** — PNG, JPEG, TGA, BMP, WebP, EXR, HDR — at **8/16/32 bit** (`EXPORT_FORMATS`;
  `encode` in `crates/formats/src/image.rs`; 16-bit is PNG, EXR/HDR float). TIFF is **import-only**.
  `size` is the larger side or `[width, height]` (powers of two, clamped 1..8192; proportions kept
  for the larger-side form); `outputs` picks identifiers; `colorSpaces` maps them to `srgb`,
  `linear` or `raw`; `normalFormat` is `opengl` or `directx`; colliding and pre-existing names are
  rejected (`crates/engine/src/{export_request,export_size,color_space,file_cmds}.rs`).
- **MaterialX OpenPBR export** — `export --profile materialx` (or `file.export` with
  `profile: "materialx"`) bakes the graph and writes `material.mtlx` plus textures, honouring
  `displacementScale` and the source normal convention; it refuses when no selected output maps to
  OpenPBR (`crates/engine/src/material_bake.rs`, `craft-materialx`).
- **Portable materials `.mcmat` — version 3, procedural.** `publish <project.sbs|project.mcraft>
  <out.mcmat> --graph <path|index>` (also `file.exportMaterial` in the app and `material.export` over
  MCP/JSON-lines) copies the selected material graph, its reachable graph/function dependencies and
  resources into a ZIP: `material.json` `{"version":3}`, DEFLATE `source.sbs`, and `resources/`.
  **No cooked maps** — a consumer re-cooks at its own resolution, values and input images. `info`
  prints the published interface; `cook`/`export`/`render` accept a `.mcmat` directly. v1/v2
  archives are rejected — republish from the authoring project
  (`crates/formats/src/material/{archive,snapshot_builder}.rs`, `docs/control-protocol.md` “MCMAT”).
  `file.sendToTextureCraft` remains an app command.
- **Bitmap and vector import** — 16 bitmap extensions (DDS, WebP, GIF, HDR, EXR, JPEG/JIF/JPE, PGM,
  PNG, TIFF, TGA/TARGA, BMP) plus SVG (`BITMAP_EXTENSIONS`, `VECTOR_EXTENSIONS`;
  `crates/formats/src/image.rs`, DDS in `crates/formats/src/dds_image.rs`). GIF takes its first
  frame, DDS its first surface at the largest mip. Import creates a resource; dragging it onto the
  canvas creates the matching bitmap or SVG node. Mesh files (`obj`, `glb`, `gltf`) load only into
  the 3D view's `custom` scene (`crates/formats/src/mesh.rs`).
- **Render for review** — `render --size 1024x1024 --view 3d --scene material_ball` writes a PNG
  with no GPU, or `--view 2d --node <id>` renders one node; `--hq` is a beauty render (finer
  displaced mesh, ray-traced AO, shadowed key light, 3×3 supersampling) and `--displacement` sets
  its depth in scene radii. Headless/MCP renders are capped at 2048 px a side; local CLI renders at
  4096 (`crates/automation/src/{render_options,budgets}.rs`).
- **3D view** — **13 scenes** (`cube` … `torus`, plus `custom` after `view.3d.loadMesh`; the scene
  list and library/format tables are in `references/library.md`), 4 environments (`studio`,
  `sunset`, `overcast`, `night`),
  **two point lights plus ambient**, 9 shaders (`openPbr`, `blinn`, `lambert`, `meshInfo`,
  `metallicRoughness`, `metallicRoughnessCoated`, `metallicRoughnessSss`, `specularGlossiness`,
  `unlit`), tessellation/parallax height, AO rays, shadows, transparency, alpha view, DirectX
  normal maps, viewpoints, saved state and OBJ geometry export. Exposure/rotation,
  `heightScale`/`heightLevel`, and `view.3d.assign`/`outputs`/`clear` map image outputs to PBR
  channels (`crates/engine/src/{view_cmds,view3d_commands,material_preview_commands}.rs`,
  `crates/geom/src/view/{view3d,shader}.rs`). **CPU only**: the height output subdivides the mesh
  and moves vertices along normals (`crates/render/src/preview.rs`) — real geometry, no GPU
  tessellation.
- **2D view and Levels** — `view.2d` shows any node/port, channel (rgba/r/g/b/a), tiling,
  checkerboard, histogram with selection, UV overlay, pixel sampler and background image. The Levels
  node has a histogram editor with range handles and a transfer curve (`docs/levels-editor.md`,
  `crates/ui-egui/src/levels_editor.rs`).
- **Templates, locales, shell** — 3 templates, `empty`, `pbr`, `atomics`
  (`crates/engine/src/samples.rs`); 2 locales, English and Arabic RTL (`crates/ui-egui/src/i18n.rs`);
  eight dockable panels (Graph, Explorer, Library, 3D, 2D, Properties, Console, History), Home,
  preferences (including node-creation shortcuts), an AI Agents page and Help → Check for updates…
  (`crates/ui-egui/src/docking.rs`, `crates/ui-egui/src/menus.rs`,
  `crates/ui-egui/src/shortcuts_list.rs`, `crates/ui-egui/src/preference/`).

## Known limitations and not-implemented

Do not claim any of these:

- **No GPU renderer** — the 3D view is CPU-only (BVH ray casts, CPU displacement); no GPU
  tessellation, no path tracer, and large/fine views cost tens of milliseconds a frame
  (`docs/gaps.md` #2).
- **No mesh-map baker inside the app** — MaterialCraft does not derive curvature, AO or position
  maps from a mesh. Bundled mesh-based generator graphs take those maps as image inputs (bind input
  previews, e.g. baked in TextureCraft); without them they cook empty masks.
- **SBS import is not lossless for arbitrary files**: some native parameter variants and
  package/editor metadata are unsupported and reported as warnings; missing nodes stay as
  placeholders (`docs/atomic-workflow.md` “Current limits”).
- **Reference parity is unverified** — 494 exact cases out of 546 measured roots; reference reopen,
  arbitrary SBS interoperability and numerical parity (pattern shapes, blending, sampling, random
  sequences) are not established (`ROADMAP.md`, `docs/gaps.md`). Corrected SBS conventions can
  change renders of documents authored against earlier behavior; keep originals.
- **`.mcmat` is version 3 only** — v1/v2 archives are rejected, and v3 carries no cooked maps, so a
  consumer must know how to re-cook the embedded `source.sbs` (TextureCraft is the intended
  consumer).
- **Export is narrower than import**: TIFF, DDS, GIF and PGM are import-only; the Export window
  lists DDS as planned (`crates/ui-egui/src/export/export_format.rs`).
- **No visibility conditions** on graph inputs; **one graph in the canvas at a time** (packages
  switch, graphs do not tab), no minimap. The Shortcuts list is read-only; only node-creation keys
  are remappable in Preferences ▸ Shortcuts (`docs/gaps.md` #6/#9,
  `crates/ui-egui/src/preference/shortcuts_page.rs`).
- **Text renders the built-in stroke font**; external font references load as resources but the
  Text cook does not rasterize them and errors. SVG supports vector geometry only — no external
  images or fonts (`docs/architecture.md`, `crates/nodes/src/atomic/text.rs`).
- **The Explorer's dependency tools are incomplete**: `Link ▸ Bitmap/Vector graphics`,
  `Export with dependencies…` and `Dependency manager…` are disabled menu rows; `Export material…`,
  `Send to TextureCraft`, `Open dependencies`, `Export outputs`, `Compute outputs` and
  `Show in folder…` work (`crates/ui-egui/src/menus.rs` `EXPLORER_*`).
- **Function authoring is SBS-graph-bound**: reusable functions come from SBS graphs rather than a
  separate function-library editor; library aliases are read-only save destinations, an edited
  library must be saved to a local path, and redistribution rights for the converted standard
  library are not established (`ROADMAP.md`).
- **`ui.screenshot` may time out**: `docs/gaps.md` #7 reports the window-capture callback never
  firing on its test machine (not retested here); `view.screenshot` is the safer capture.
- **Doc drift to ignore**: `docs/atomic-workflow.md` says `.mcraft` support was removed and `.mcmat`
  uses manifest version 2 (both wrong); `ROADMAP.md` and `docs/node-catalog-parity.md` count 25
  primitives + 4 items (registry/CLI: 24 + 5); export help says sizes start at 16 (code clamps
  1..8192); `docs/gaps.md` still says English only, 227 nodes and no signed release;
  `docs/file-format-parity.md` describes `.mcmat` as cooked maps plus a manifest. Code wins.
- **Programmatic calls never open dialogs**: every command runs with defaults; only
  `ui.menu.invoke` behaves like a menu click (and errors while a dialog or prompt is open). Headless
  `command.run` refuses **every** `file.*` command and any host path; use the file tools
  (`package_open`, `package_save`, `bitmap_import`, `outputs_export`, `material_export`).

## How to operate

- **Launch on macOS**: `open -a "MaterialCraft"` (GUI only — never from an agent that cannot see the
  screen). The binary accepts `[package.sbs] [--control <port>] [--empty]`; `--version` and
  `--help` print and exit (`apps/materialcraft/src/main.rs`). A Nightly build refuses `--control`.
- **One-shot headless build**: `materialcraft-cli new atomics out.sbs --size 2048` →
  `cook out.sbs` → `export out.sbs maps --format png --depth 8 --size 2048` →
  `render out.sbs preview.png --size 1024x1024 --scene rounded_cube --hq`.
- **Save a container deliberately**: `file.save {"path":"out.sbs"}` writes SBS + adjacent
  `resources/`; `file.save {"path":"out.mcraft"}` writes the self-contained ZIP. A new package has
  no path, so `file.save` without `path` errors. Prefer `.mcraft` to hand one file to another
  machine or app; prefer `.sbs` when resources should stay browsable/diffable.
- **Publish and consume a portable material**: `publish out.sbs out.mcmat --graph <graph path or
  index>`; inspect with `info out.mcmat`; cook a variation at your size with `cook out.mcmat --size
  1024 --set wear=0.4`; bake labeled maps or MaterialX with `export out.mcmat build --profile
  materialx --size 2048`. The graph must have connected outputs and no missing nodes, and its
  dependencies must be reachable, or publication refuses it.
- **Script a package and set inputs**: `materialcraft-cli run out.sbs graph.exposed.set
  '{"id":"roughness","value":0.4}' -o out.sbs` (for a package that exposes `roughness`), or a batch:
  `materialcraft-cli batch steps.json` with `[{"id","params"}]` or `{"open": <input>, "steps": [...],
  "save": <out.sbs>}`. `cook out.sbs --set roughness=0.4 --set tint="#aa7744"` and
  `--input slope=slope.png` set exposed and image inputs without opening a graph (`--set` values are
  JSON, else strings). Per-output colour spaces are only through `file.export`'s `colorSpaces` (CLI
  `run` or MCP), not a CLI flag.
- **Discover before scripting**: `nodes --category "Atomic nodes"`, `commands --filter material`,
  `library.tree {canvas?}`, `library.functions {filter?}`, then `run` the id you found.
  `graph.node.info` describes a node and `graph.node.parameterInfo` reports a parameter's type,
  value, driver and warnings without editing. Parameters are typed — numbers, `[x,y]`,
  `"#rrggbb"`, enum index, curves `[[x,y],…]`, gradients `[[pos,color],…]`, typed function values.
- **Use the bundled library**: `library.tree` lists native nodes, graph items, SBS function graphs
  and SBS material/material-filter graphs with their canvas; `library.add {"entry": "<id>"}` inserts
  the entry (SBS graphs arrive as graph instances), and `library.function.add` inserts a function
  into a Function or processor canvas. Bundled PBR materials cook as-is; `library.reload` rereads
  the folder after adding packages.
- **Work with several packages**: open both (`file.open`), then `package.activate {"document": <id>}`;
  `session.inspect` lists documents. Link a graph with `graph.instance.add {"document": <source id>,
  "graph": "<name>"}` — save the source first. The Explorer tree takes `folder.create {"parent": "",
  "name": "Materials"}`, `explorer.copy {"graph": 0}`, `explorer.paste {"folder": "Materials"}` and
  `folder.rename {"folder": "Materials", "name": "Surfaces"}`.
- **Drive the live app or an agent**: launch `materialcraft --control <port>`, authenticate first with
  a 64-hex token from `MATERIALCRAFT_CONTROL_TOKEN` or the token file (or the challenge handshake),
  then `command.run`/`session.inspect`/`view.screenshot`; set `MATERIALCRAFT_NO_PREFS=1` for scripted
  runs so the user's layout is untouched. For MCP, turn on *Preferences ▸ AI Agents ▸ Let AI agents
  use this window* and register `materialcraft-cli mcp` with no arguments — the CLI finds the window
  and `agent_folders` names the folders it may use; `mcp --headless --read-root . --write-root .` is
  the no-window alternative. Then `library_list` → `graph_new` → `node_add`/`node_connect`/
  `node_param` → `view_render` → `outputs_export` → `material_export` → `package_save`.

### Getting the CLI (the app bundle ships it)

The launcher installs `MaterialCraft.app`, whose bundle **contains**
`materialcraft-cli` at `Contents/MacOS/materialcraft-cli`, so a launcher install needs no separate
download. It is not on `PATH`. Find it in this order:

1. **On `PATH`** — `command -v materialcraft-cli`. If it answers, `--version` must report 0.5.0; a
   different version means the CLI and the app have drifted.
2. **Inside the bundle** — copy it out (user-local, no `sudo`):

```sh
BUNDLE="/Applications/MaterialCraft.app/Contents/MacOS/materialcraft-cli"
mkdir -p "$HOME/.local/bin"
install -m 0755 "$BUNDLE" "$HOME/.local/bin/materialcraft-cli"
"$HOME/.local/bin/materialcraft-cli" --version
```

3. **From the release** (if the bundle copy is missing) — the asset for the pinned version is
   `materialcraft-cli-0.5.0-macos-universal.zip`:

```sh
APP_VER=0.5.0
REL="https://github.com/storytold/materialcraft/releases/download/v$APP_VER"
ASSET="materialcraft-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/materialcraft-cli" && cd "$HOME/Downloads/materialcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "materialcraft-cli-$APP_VER-macos-universal/materialcraft-cli" "$HOME/.local/bin/materialcraft-cli"
"$HOME/.local/bin/materialcraft-cli" --version
```

`~/.local/bin` must be on `PATH`: `export PATH="$HOME/.local/bin:$PATH"`. Never `sudo` into
`/usr/local`, never unzip into `/Applications`, and never replace an existing `materialcraft-cli` of
a different version without telling the user. macOS is the tested path; on Linux/Windows
the CLI ships inside the app package.

## Working with an AI agent

- Treat `command_list`, `library_list`, `library.tree`/`library.functions` and `nodes` as the
  discovery contract; never invent a node id, primitive name, command id or parameter name. Every
  command reports whether it is enabled in the current session.
- **Verify a cook, don't assume it**: `session.inspect` returns node cook errors, output sizes and
  mean values; `cook` prints per-node timings and errors; `render` gives a PNG you can inspect
  without a GUI. Linked instances whose source is missing report a cook error — not an empty
  material.
- **Choose the container on purpose**: `.mcraft` is one file (best for transfer, including linked
  dependencies); `.sbs` is XML plus `resources/` (best for review and version control). Both
  round-trip the same package; do not claim a lossless round trip for a file you did not save and
  reopen.
- **A `.mcmat` v3 is a procedural recipe, not a texture bake**: it holds `source.sbs` and reachable
  dependencies/resources; the consumer re-cooks at its own size/values. If you need images, export
  them yourself (`--profile maps` or `materialx`), and do not tell a user a `.mcmat` contains
  ready-made maps.
- When importing SBS, read the warnings: unsupported parameters and missing nodes become warnings
  and placeholders, not silent value changes. `library.tree` entries marked `missing` refuse to
  insert with a reason.
- Do not drive the GUI blind; the only window automation is the control channel's synthetic input
  (`ui.input`, `ui.click`, …), in the open window or through the deprecated bridge. If a command
  does not exist, say so rather than scripting a click sequence.
- Mind the sandbox: in the open window agents read/write only the agent folders (`agent_folders`
  prints them); headless MCP is confined to `--read-root`/`--write-root` (2 GiB per read,
  `crates/automation/src/workspace.rs`). `command.run` refuses host paths and every `file.*`
  command; `ui.menu.invoke` refuses File ▸ Save/Save all/Send to TextureCraft, and `ui.set` refuses
  `recent`/`export`/`exportDraft`. Use `package_open`, `package_save`, `bitmap_import`,
  `outputs_export`, `material_export`.
- The control token grants full command authority, including host files — treat it as a secret and
  never print it into a shared log. In the open-window setup there is no token in the MCP config:
  the app publishes it in a user-only file.

## Verification protocol

1. **Check the installed version first.**
   `"/Applications/MaterialCraft.app/Contents/MacOS/materialcraft-cli" --version` must print
   `materialcraft-cli 0.5.0 (...)`. If it differs, the installed app wins: re-run `commands` and
   `nodes` and re-read the ids, parameter names and counts in this skill before using them.
2. **Round-trip both containers**: `new` → edit → `cook` → `export` → `render` → save as `.sbs`,
   reopen in a fresh `info`, then save the same package as `.mcraft` and reopen that. Confirm graph,
   wire types, folders, resources and outputs survived, and re-cook to the same means. A `.mcraft`
   must contain `package.sbs` and `resources/` only.
3. **Round-trip a published material**: `publish` → `info` (version 3, expected outputs/inputs) →
   `cook --size` at two sizes → `export --profile materialx`; confirm `material.mtlx` and its texture
   files exist and the map list matches the graph's outputs. Rejecting a v1/v2 archive is expected,
   not corruption.
4. **Never trust a silent export**: check the output directory for expected usages and sizes, open
   one map, and confirm the chosen `colorSpaces` (sRGB data in a normal map is a silent bug). Export
   refuses colliding or existing names — fix the pattern or `outputs` list rather than deleting files
   blindly.
5. **Read warnings**: SBS import, linked packages and library entries report warnings/errors instead
   of silently repairing; treat a warning list as part of the result.
6. **Back up per session**: copy `.sbs`/`.mcraft` files before batch edits, keep the undo limit in
   mind (default 200 steps), and update the app only between projects.
7. **Record the versions you use**: the app version (`MaterialCraft --version` prints
   `MaterialCraft <version> (<sha> <date>)`), the CLI version, and the `.mcmat`/SBS versions you
   shipped.
