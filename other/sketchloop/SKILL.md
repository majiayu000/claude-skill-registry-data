---
name: sketchloop
description: 'Draws hand-drawn whiteboard or chalkboard diagrams (PNG, SVG) and step-by-step animated explainer GIFs from a description or .d2 file. Use when the user asks to draw, sketch, diagram, visualize, or whiteboard an architecture, flow, sequence, state machine, or ER schema, wants an animated explainer GIF of how a system works, or wants a .d2 file rendered in sketch style. Not for inline Markdown Mermaid or PlantUML blocks, editable .excalidraw files, numeric data charts, UI mockups, or CSS animation.'
---

# sketchloop

`render.sh` and `examples/` live beside this `SKILL.md`. Write generated `.d2`, `.png`, `.gif`, and `.svg` files to `sketches/<topic>.*` in the user's working directory unless the user named another location or you are already inside a docs or diagrams folder.

## Workflow

### 1. Author the `.d2`

List the actors, steps, and branches the user named so Step 3 can verify every one. Pick a layout shape that mirrors the idea (left-to-right flow, fan-out, cycle, hierarchy, or step-by-step walkthrough) instead of a uniform grid of boxes.

Read the matching example beside this `SKILL.md` before authoring a branch (they carry the palette, animation, and split-flow patterns):

- [examples/web-architecture.d2](examples/web-architecture.d2) (light whiteboard)
- [examples/dark-chalkboard-api.d2](examples/dark-chalkboard-api.d2) (dark chalkboard slate `theme-overrides` + stroke accents)
- [examples/cache-coalescing-animated.d2](examples/cache-coalescing-animated.d2) (animated explainer GIF with `steps`, `annotation`, and pacing)
- [examples/checkout-1-payment.d2](examples/checkout-1-payment.d2) (split multi-part flow)

Layout and style rules:

- **Keep every listed fact.** Never drop a named actor, step, or branch to improve aspect ratio. Regroup or split instead.
- **Keep diagrams compact.** Aim for ~3:2 (or portrait ~2:3 for top-down flows), at most 5 nodes per axis, and at most 9 boxes per diagram. To fix >3:1 strips (flipping `direction` alone only rotates a strip), merge minor stages, wrap unordered peers with `grid-columns` (never grid an ordered sequence), align phase containers under `tala`, or split into linked files (`<topic>-1.d2`, `<topic>-2.d2`) and state the reading order.
- **Pick the layout engine.** Use `dagre` (default) for flat flows and reveal animations (declare all nodes upfront with `style.opacity: 0` and flip to `1` per step so coordinates stay locked), `tala` (`D2_LAYOUT=tala` or `vars.d2-config.layout-engine: tala`, pinning `top`/`left` if animated steps shift) for nested containers with per-container `direction`, and `elk` when dense or symmetric graphs come out lopsided.
- **Themes and labels.** Light whiteboard (default) keeps most boxes near-white with 1-2 focal nodes using a light fill and darker stroke. Dark chalkboard uses `D2_THEME=200` or the slate `theme-overrides` in [examples/dark-chalkboard-api.d2](examples/dark-chalkboard-api.d2) with bright strokes only (`#fbbf24`, `#38bdf8`, `#34d399`). Keep labels to 3-5 words, breaking with `\n` when needed.

### 2. Render

Resolve the directory containing this `SKILL.md` into `SKILL_DIR` and run `render.sh`:

```bash
bash "$SKILL_DIR/render.sh" sketches/<topic>.d2
```

Stdout prints the delivered `.png` or `.gif` path. Stderr prints dimensions, aspect ratio, storyboard path (in animated mode), and any `WARN`, `d2 validate`, or `d2 lint --motion` diagnostics. Pass an explicit `.gif` path only to force animated mode without `animate-interval`.

For 4+ board animations where storyboard tiles look small, render one step with the same font and theme via `D2_SKETCH_TARGET`:

```bash
D2_SKETCH_TARGET=steps.<name> bash "$SKILL_DIR/render.sh" sketches/<topic>.d2 sketches/<topic>-step.png
```

### 3. Inspect and fix (max 3 renders)

Load `<topic>.png` (or `<topic>-storyboard.png` for animated explainers) into context as an image. Treat every `WARN` on stderr as a defect and fix stderr warnings first.

Stop when every box passes on the latest render:

- [ ] Zero `WARN`, `d2 validate`, or `d2 lint --motion` diagnostics on stderr
- [ ] Aspect ratio at or under 3:1 with legible labels and no overlaps or clipping
- [ ] Every actor, step, and branch listed in Step 1 is present and accurate
- [ ] Clear contrast on the active theme, and for animations every node stays anchored across steps with captions fitting cleanly

Cap at 3 renders (light hand-drawn wobble is intentional). If any box still fails at render 3, deliver the best render and explicitly name each remaining defect.

If your harness cannot view images, fix every stderr diagnostic, inspect topology with `d2 --stdout-format ascii sketches/<topic>.d2 -`, and tell the user that topology was checked while visual contrast and clipping remain unverified.

### 4. Deliver

Display the finished PNG or GIF inline when supported; otherwise return absolute paths to `<topic>.png`/`.gif`, `<topic>.svg`, and `<topic>.d2`. In a git repo, mention once that `sketches/` is untracked (never edit `.gitignore`).

## D2 gotchas

- Quote keys or labels containing `.`, `:`, `{`, `#`, `<`, or `;` (`"main.go"`, not `main.go`, which nests containers).
- Quote or alias D2 keywords when used as shape keys (`style`, `shape`, `label`, `near`, `icon`, `class`, `font`, `top`, `left`).
- Restyle an existing edge by index (`(a -> b)[0].style.stroke: ...`, or `(c.a -> c.b)[0]` inside container `c`); repeating `a -> b` draws a second arrow.
- Use D2 v0.10+ hyphenated shapes (`sequence-diagram`, `sql-table`, `stored-data`, `edge-group`, plus `class` and `|md ... |` markdown blocks).
- Invisible wrapper containers still print their key as a title unless you set `label: ""`.
- Use ASCII (`->`, `<=`, `!=`) in animated diagrams (Excalifont lacks Unicode arrows/symbols, which can trip D2's 128 MB GIF fallback-font cap), and avoid emoji everywhere.

## Runtime and tuning

Requires `bash` and `d2 >= 0.10.0` (`render.sh` checks the version and prints install hints if missing). Tuning knobs use D2's native env vars (`D2_THEME=200`, `D2_DARK_THEME=200`, `D2_LAYOUT=tala`, `D2_PAD=24`) plus `D2_SKETCH_TARGET` and `D2_SKETCH_SCALE` (see `bash "$SKILL_DIR/render.sh" --help`).
