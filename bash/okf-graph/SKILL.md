---
name: okf-graph
description: >
  Export an OKF knowledge graph for 2D/3D frontend visualization (okf-graph
  Pure HTML5 Canvas 2D/3D, ECharts, D3), render a Mermaid preview, or run N-hop
  impact and backlink analysis on a concept node. Use for 知识图谱, 导出图谱,
  影响分析, 反向链接, blast radius, or when the user invokes /okf-graph.
argument-hint: "[export|impact] [okf_root] [node_id] [--format json|mermaid] [--hops 2]"
license: MIT
compatibility: >
  Works with Claude Code, Codex, Antigravity, WorkBuddy, CodeBuddy, and ZCode.
metadata:
  version: "0.4.0"
  author: "okf-ecosystem"
---

# OKF Graph — 2D/3D Export & Impact Analysis

Turn explicit OKF links (`[[wiki-links]]` and relative `[text](path.md)`), directory hierarchy, and citations into structured graph data or blast-radius reports. See `<abs-skills-root>/okf/references/graph-schema.md` for the exact JSON schema.

## 1. Export Graph for 2D / 3D Frontends or Mermaid

Prefer `okf graph` if `okf` CLI (from `okf-memory`) is installed; otherwise use the bundled script via its **absolute path** resolved from this `SKILL.md`'s parent directory (`<abs-skills-root>/okf/scripts/okf_check.py`):

```bash
# Standard 2D/3D Graph JSON (curated concepts only by default)
python3 "<abs-skills-root>/okf/scripts/okf_check.py" graph <okf_root> --format json --output graph.json

# Include sources/ and journals/ if requested
python3 "<abs-skills-root>/okf/scripts/okf_check.py" graph <okf_root> --format json --include-sources --include-journals

# Quick Mermaid diagram for docs or chat preview
python3 "<abs-skills-root>/okf/scripts/okf_check.py" graph <okf_root> --format mermaid
```

## 2. Blast-Radius / Impact Analysis (Backlinks)

When modifying a schema, metric, API, or shared module, trace who depends on it before making changes:

```bash
python3 "<abs-skills-root>/okf/scripts/okf_check.py" impact <okf_root> <node_id> --hops 2
```

## 3. Summarize Results

- For `export`: report node count, edge count, top hub nodes (highest `in_degree`), and output file path.
- For `impact`: list direct (1-hop) and transitive (2..N-hop) dependents with their `owner` and file paths so the user knows exactly what must be updated or notified.
