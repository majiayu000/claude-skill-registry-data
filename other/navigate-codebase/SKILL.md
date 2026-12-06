---
name: navigate-codebase
description: Finds where things live in this repo using the docs/llm file map and the graphify knowledge graph in graphify-out/. Use for any question about architecture, what calls what, where a behaviour is implemented, or what a change might affect, before reading files one by one.
---

# Navigate the codebase

Three maps, cheapest first.

## 1. The file map (seconds)

`docs/llm/INDEX.md` → `docs/llm/FILEMAP.md` lists every module with its job. `docs/llm/SYSTEM.md`
holds the invariants. Read the `_domain.md` file for the folder you are about to change.

The packages:

| Folder | Job |
|---|---|
| `chessreader/` | Camera → board → moves. `session.py` is the core, `play.py` the windows |
| `engines/` | The engine socket: contract, UCI adapter, example, `my_engine.py` |
| `ai/` | Optional: one chat client for the tier-3 tie-break |

## 2. The graph (structure questions)

`graphify-out/GRAPH_REPORT.md` lists the god nodes (most connected), the communities and
surprising cross-module links. `graphify-out/graph.html` is the same graph, clickable.

```bash
graphify query "how does a move read by the camera reach the Board window"
graphify path "GameSession" "EngineWorker" --undirected
graphify explain "MoveMatcher"
```

Use the graph for "what depends on X", "what is the path from A to B", "what would this touch".
Use `grep` for "where is this exact string".

## 3. Refresh the graph after structural changes

The graph is code-only (see `.graphifyignore`), so rebuilding needs no AI and costs nothing:

```bash
graphify update .
```

Commit `graph.json`, `graph.html`, `GRAPH_REPORT.md` and `manifest.json`. The cache and
`.graphify_*` files are git-ignored.

## Landmarks

- A move's journey: `stream.FrameGrabber` → `session.GameSession.process` → `matcher.MoveMatcher` →
  `confirm` tiers → `storage.GameRecord` → hooks → `engine.EngineWorker` → `engines.Engine.analyse` →
  `play.render_board`. With `coach.url` set, also `coach_bridge.CoachBridge` → HTTP.
- Every command starts in `chessreader/main.py`.
- Every setting is a pydantic model in `chessreader/settings.py`, mirrored in `config.yaml`.
