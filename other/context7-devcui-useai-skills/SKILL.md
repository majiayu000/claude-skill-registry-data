---
name: context7
description: "Use the complete bundled Context7 suite to fetch current library documentation through the Context7 MCP server or CLI and verify API usage from live docs."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Context7 complete upstream suite

This directory is a complete upstream Context7 repository at commit `98a38b71cfd5867f424f9f485d66212d86d90155`, not a rewritten guide. All upstream files keep their original contents; the only local additions are this root entry file and [UPSTREAM.md](UPSTREAM.md).

The upstream repository includes three task guides: [Context7 MCP](skills/context7-mcp/SKILL.md), [Context7 CLI](skills/context7-cli/SKILL.md), and [Find Docs](skills/find-docs/SKILL.md). Read the upstream [README](README.md) for MCP setup, client configuration, and CLI installation.

- Use the MCP or CLI route to resolve a library name and fetch version-specific documentation before writing code against an external API; do not rely on remembered APIs.
- The upstream README documents the current setup commands and remote MCP endpoint. API keys are optional for basic use and raise rate limits when configured.
- License: MIT. See [LICENSE](LICENSE).

## Related skills

- `github-mcp-server` for repository work after checking current library documentation.
- `graphify` for mapping an unfamiliar codebase.
- `evidence-and-troubleshooting` for verifying conclusions against sources.
