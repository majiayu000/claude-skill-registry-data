---
name: render-html-observability
description: Render, live-watch, and verify both the standalone real-time `_build/index.html` observability web application (all project objects, tracked skill mixins, code modules, build/test caches, live runs, and performance/release bottlenecks with controllable filters and view types) and committed single-file provenance-bound HTML artifacts. Use when visualizing project state, diagnosing blast-radius/cache/release bottlenecks, or generating/checking HTML observability artifacts.
metadata:
  author: Literate AI maintainers <literate-ai-maintainers@users.noreply.github.com>
---

# Render HTML observability

Inherits `../SKILL.md`. Literate AI provides two complementary HTML observability
modes with strict provenance separation:

## 1. Standalone real-time `_build/index.html` web application (`litai render site`)

Turn any Literate AI project's build directory (`OBJ_DIR`, default `_build`) into a
self-contained, zero-server, zero-CDN `file://` web application:

```console
litai render site --project .
```

Pass `--open` to launch `file://.../_build/index.html` in the default browser, or
`--output DIR` to target a custom directory. Works for both installed wheels
(`wheel-attested`) and editable checkouts (`editable-dev`), always labeling its
honest provenance badge.

### Included object planes & shards (`<OBJ_DIR>/site/data/*.js`)

- `state.js` — lightweight manifest (`seq`, per-channel digests, git branch/HEAD/dirty,
  active running operations) polled safely over `file://` with zero CORS issues.
- `authority.js` — complete authority graph: Project, Parents/Lineage, Components,
  Flavors, Skills, **Tracked Skill Mixins** (ADR 0090 / `1.5.3`, including horizontal
  `mixin-provides` and `shadowed-by` override edges), MCPs, Workflows, Routing, Docs,
  and bounded verified source previews.
- `modules.js` — multi-language source/test module tree, Python import graph, and exact
  per-module test-invalidation **blast-radius fanout** hotspots.
- `cache.js` — `TestPinCache` cached test-module pins and hit/coverage ratio,
  verification gate verdicts, component lock health, and `_build/` artifacts.
- `runs.js` — active and historical `evidence_ledger` runs (`running`/`passed`/`failed`)
  with step-level trees and error excerpts, plus release plan/prepared manifests.
- `perf.js` — `PerformanceSpan` history, stage duration statistics (`p50`/`p95`/`max`),
  ADR 0089 attribution buckets (control-plane vs. toolchain/tests vs. release/CI), and
  continuous **bottleneck & release-build assessment** findings.
- `events.js` — rolling real-time mutation stream updated automatically as `litai`
  commands, performance spans, and `TestPinCache` writes execute.

### Controllable filters, 7 view types, and real-time mutation

- **Filters** (URL `#hash`-synced): search query, object-kind chips, edge-kind toggles,
  plane selector (`authority`, `mixins`, `code`, `cache`, `runs`, `perf`), and status
  filter (`ok`, `running`, `problem`, `shadowed`, `hotspot`, `changed`).
- **Views:** `Overview`, `Graph` (4 layouts: Clustered, Layered DAG, Force-Directed,
  Radial Focus), `Modules & Tree`, `Build & Test Cache`, `Performance & Bottlenecks`,
  `Live Activity`, and `Catalog Table` (with filtered JSON/CSV export) plus a persistent
  Object Inspector drawer.
- **Real-time updates:** Once `_build/index.html` exists, subsequent `litai` commands,
  `perf` span writes, and `TestPinCache.save()` atomically update the affected
  `site/data/*.js` shards (fail-soft; disable with `LITAI_LIVE_SITE=0`). Keep the browser
  tab open on `Live (1s / 2s / 5s)` to watch project state change in real time.

## 2. Committed single-file provenance-bound HTML (`litai render html`)

From a declared project using a **non-editable wheel**, read `litai help render html`.
Declare committed artifacts in `html_render_requests`.

Run `litai render html --output graph.html`, then
`litai verify --gate html-observability`. DAG requires `pinned-cdn`; `inline-only`
refuses. Multi-project iframe composition uses `litai render dashboard`, and bounded
retained-tree information cards use `litai render tree`.

Honor every typed refusal: repair its named input or stop; never bypass checks.
Never hand-edit generated HTML, commit mismatched provenance, or treat HTML as authority.
