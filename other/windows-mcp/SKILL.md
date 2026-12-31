---
name: windows-mcp
description: "Use the complete bundled Windows-MCP suite for Windows desktop screenshots, UI inspection, app control, keyboard and mouse input, PowerShell, files, registry, processes, and clipboard through its MCP server."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Windows-MCP complete upstream suite

This directory is a complete upstream Windows-MCP repository at commit `ac46422f5803fe13d9f20a05f17b20b6f80f4c86`, not a rewritten guide. All upstream files keep their original contents; the only local additions are this root entry file and [UPSTREAM.md](UPSTREAM.md).

The upstream plugin carries three skills: [Windows desktop control](plugins/windows-mcp/skills/windows-desktop-control/SKILL.md), [Windows-MCP setup](plugins/windows-mcp/skills/windows-mcp-setup/SKILL.md), and [troubleshooting](plugins/windows-mcp/skills/windows-mcp-troubleshooting/SKILL.md). Read the upstream [README](README.md) and [plugin MCP configuration](plugins/windows-mcp/.mcp.json) before launching the server.

- Requires Windows and Python 3.14+ with UV; the server exposes desktop capture, UI tree inspection, mouse and keyboard input, PowerShell, filesystem, registry, process, clipboard, notification, and status tools.
- This server has full system access with no sandbox. Use a VM or Windows Sandbox where possible, exclude tools you do not need, and review the upstream security notes before first use.
- License: MIT. See [LICENSE.md](LICENSE.md).

## Related skills

- `evidence-and-troubleshooting` for verification and diagnosis discipline.
- `delivery-and-review-workflow` for review and delivery hygiene after desktop changes.
