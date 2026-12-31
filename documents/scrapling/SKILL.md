---
name: scrapling
description: "Use the complete bundled Scrapling suite for web scraping and crawling, including HTTP fetching, stealth browsers, adaptive selectors, and its MCP server."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Scrapling complete upstream suite

This directory is a complete upstream Scrapling repository at commit `5ada7ab81b4e82423b78b95f71a716182730f8b8`, not a rewritten guide. All upstream files keep their original contents; the only local additions are this root entry file and [UPSTREAM.md](UPSTREAM.md).

Start with the upstream [Scrapling agent skill](agent-skill/Scrapling-Skill/SKILL.md), its [MCP server reference](agent-skill/Scrapling-Skill/references/mcp-server.md), and the upstream [README](README.md) for installation and Python usage.

- Use it for fetching, parsing, crawling, and browser-backed scraping with HTTP, stealth browser, and adaptive selector workflows; the MCP server is included in the Python package.
- Follow the upstream skill for Python 3.10+, optional browser dependencies, MCP installation, and session/auth handling. Respect target-site terms and rate limits.
- License: BSD-3-Clause. See [LICENSE](LICENSE).

## Related skills

- `last30days` for synthesized recent research rather than raw scraping.
- `context7` for official library documentation instead of scraping docs pages ad hoc.
- `evidence-and-troubleshooting` for source and verification discipline.
