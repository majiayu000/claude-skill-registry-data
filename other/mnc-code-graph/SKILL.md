---
name: mnc-code-graph
description: 'Build a dependency graph of the repo and compute fan-in, fan-out, import cycles and the blast radius of a change, to decide between editing in place and adding an adapter. Use before changing shared code, in fast mode and above.'
---

# Code graph: edit in place or add an adapter

> Department: **Architecture** · Phase: `design` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Build or refresh the graph:
   ```bash
   python3 ~/.agents/skills/mnc-code-graph/scripts/graph.py build .
   ```
   It parses Python imports (with `ast`) and JS/TS imports and requires, resolves local files, and writes `.mnc/graph.json`. For a richer graph use the language tool if the repo has it: dependency-cruiser or madge (JS/TS), pydeps or import-linter (Python), `go list -deps` (Go), jdeps (Java).
2. Check the files you plan to change:
   ```bash
   python3 ~/.agents/skills/mnc-code-graph/scripts/graph.py impact src/payments/client.py
   ```
   It prints fan-in, fan-out, whether the file is in a cycle, and every file that depends on it directly or indirectly (the blast radius).
3. Decide with this rule:

| Signal | Decision |
|---|---|
| fan-in under 5, no cycle, not public | edit in place |
| fan-in 5 or more | adapter or extension point; keep the old interface |
| in a cycle | break the cycle first, or wrap with an adapter |
| public API or published package | new version or adapter; never break callers |

4. Write the table into the LLD's "Graph check" section.
5. List cycles across the repo with `graph.py cycles .` and add any new cycle to `.mnc/backlog.md`.

## Limits

Static parsing misses dynamic imports, reflection and dependency injection by string. Say so when it matters.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event architecture design "graph checked"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
