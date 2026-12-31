---
name: maiyulao-cad
description: "Use the complete bundled Maiyulao CAD suite for local native DWG, DXF, DST, DWS, and DWT files, including drawing, inspection, measurement, audit, diff, PDF conversion, and the cad_eval MCP tool."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Maiyulao CAD complete upstream suite

This directory is a complete upstream Maiyulao CAD v14.0.0 repository at commit `60e78eaa4d46b808a717ba169669bab25aaa4957`, not a rewritten guide. All upstream files keep their original contents; the only local additions are this root entry file and [UPSTREAM.md](UPSTREAM.md).

Start with the upstream [CAD skill](skills/maiyulao-cad/SKILL.md), its [quantity-takeoff workflow](skills/maiyulao-cad/references/qto-workflow.md), and the upstream [README](README.md) for installation and command examples. The upstream [MCP configuration](.mcp.json) documents the server entry point (`maiyulao-cad mcp`, exposing `cad_eval`).

- Native CAD work uses a pure Rust engine without AutoCAD, ODA, or a Python runtime; supported native formats include DWG, DXF, DST, DWS, and DWT.
- The upstream installer advertises `irm https://raw.githubusercontent.com/daugf2527/maiyulao-cad/main/install.ps1 | iex`; verify installation with the upstream health check before editing drawings.
- Version 14.0.0 unifies the `view`, `draw`, `pdf`, and `qa` APIs and makes PDF-to-DWG conversion an explicit `import-pdf` command; review the upstream [CHANGELOG](CHANGELOG.md) before upgrading v13 callers.
- License: AGPL-3.0-only from v12.0.0 onward; earlier releases were MIT. See [LICENSE](LICENSE).

## Related skills

- `house-plan-designer` for floor-plan images, PDF or DXF layouts, and offline HTML interior design.
- `sculta-3d-modeling` for parametric 3D modeling, renders, and exports.
- `evidence-and-troubleshooting` for verification and diagnosis habits.
