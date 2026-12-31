---
name: graphify
description: "Use the complete bundled Graphify suite to turn code, documents, papers, images, and videos into a queryable knowledge graph with HTML maps, reports, and MCP access."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Graphify complete upstream suite

This directory is a complete upstream Graphify v0.9.139 repository at commit `ceb04c798b4043608bfa890b1eb2483cd0abc16f`, not a rewritten guide. All upstream files keep their original contents; the only local additions are this root entry file and [UPSTREAM.md](UPSTREAM.md).

Start with the upstream [Graphify skill](skills/graphify/SKILL.md) for the workflow, the upstream [plugin skill](graphify/skill.md), and the upstream [README](README.md) for installation, CLI usage, and optional MCP setup. The bundled Python package metadata is in [pyproject.toml](pyproject.toml).

- Use it to map a repository, documentation folder, papers folder, or media collection into a graph and generated reports.
- Follow the upstream skill and README for the exact install command, the graph output location, and MCP flags; do not rely on commands remembered from another version.
- License: Apache-2.0. See [LICENSE](LICENSE).

## Related skills

- `github-mcp-server` for repository issues, pull requests, and GitHub workflows.
- `context7` for current third-party library documentation.
- `codebase-design` for repository architecture and change planning.
