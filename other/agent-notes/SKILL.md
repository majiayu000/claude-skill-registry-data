---
name: agent-notes
description: Format token-dense Markdown working files for agents.
disable-model-invocation: true
---

- Keep each working Markdown file under 20 KB (~5,000 tokens).
- Open with a compact metadata block (`topic`, `date`, `scope`, `status`: `complete`, `blocked`, or `partial`).
- Prefer compact tables, key-value lines, and short telegraphic bullets over prose; omit conversational openers, filler, decorative GFM alerts, and ASCII diagrams.
- Cite tracked files with repo-relative `path:line` anchors instead of absolute paths or `file://` URIs, and reference existing specs, plans, ADRs, issues, commits, or `.scratch/` files by path or URL instead of copying content.
- When a target path includes `<timestamp>`, format it as UTC `YYYY-MM-DDTHH-MM-SSZ`.
