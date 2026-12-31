---
name: paddleocr
description: "Use the complete bundled PaddleOCR suite for OCR, document parsing, and structured extraction through local PaddleOCR models or its MCP server."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# PaddleOCR complete upstream suite

This directory is a complete upstream PaddleOCR repository at commit `5cf92330404ea5860077b488557bdce2268e980e`, not a rewritten guide. All upstream files keep their original contents; the only local additions are this root entry file and [UPSTREAM.md](UPSTREAM.md).

The upstream repository ships two skills: [document parsing](skills/paddleocr-doc-parsing/SKILL.md) and [text recognition](skills/paddleocr-text-recognition/SKILL.md). For MCP use, read the upstream [MCP server README](mcp_server/README.md) and the main [README](README.md).

- Use document parsing for layout, tables, formulas, charts, and structured Markdown/JSON output; use text recognition for plain OCR from images or PDFs.
- Installation and model downloads are substantial, and some MCP modes require model configuration or a hosted token; follow the upstream skill and MCP README instead of assuming a default backend.
- License: Apache-2.0. See [LICENSE](LICENSE).

## Related skills

- `house-plan-designer` for turning drawings or floor-plan images into an offline design workspace.
- `evidence-and-troubleshooting` for checking extracted text and diagnosing model or environment failures.
