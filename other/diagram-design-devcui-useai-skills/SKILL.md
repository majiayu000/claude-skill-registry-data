---
name: diagram-design
description: "Use the complete bundled Diagram Design suite for HTML, SVG, PNG, and PDF diagrams, including brand-grounded visual systems, 54 diagram types, and its bundled MCP server."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Diagram Design complete upstream suite

This directory is a complete upstream Diagram Design repository at commit `faa9d4fdd6a57736fa5061c33e97e0e6ce86b16f`, not a rewritten guide. All upstream files keep their original contents; the only local additions are this root entry file and [UPSTREAM.md](UPSTREAM.md).

Start with the upstream [Diagram Design skill](skills/diagram-design/SKILL.md), the upstream [README](README.md), and the bundled [MCP server](skills/diagram-design/scripts/mcp_server.py). The skill directory also contains the upstream helper scripts for rendering, exporting, checking, and style work. The repository also includes an upstream maintainer-facing [security report validation skill](.agents/skills/security-report-validation/SKILL.md) for checking suspected Diagram Design security findings.

- The upstream skill covers diagram selection, visual systems, interactive HTML output, SVG/PNG/PDF export, and checks; the MCP server operates on existing diagram HTML rather than generating the design from scratch.
- Follow the upstream skill's first-run style-guide gate and its rendering requirements; the MCP server requires Python 3.9+ and its declared dependencies.
- License: MIT. See [LICENSE](LICENSE).

## Related skills

- `tob-visual-review` for reviewing enterprise visual output.
- `codebase-design` for choosing what a software architecture diagram should show.
