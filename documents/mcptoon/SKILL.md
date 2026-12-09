---
name: mcptoon
description: Compress MCP tool discovery, filter tool schemas, and index documentation using the mcptoon CLI to save tokens in Antigravity sessions.
---

# mcptoon — MCP Tool Catalog & Context Compression

Use this skill to drastically reduce token consumption from MCP tools and large documentation catalogs.

## CLI Usage & Commands

```bash
# Verify CLI installation
mcptoon --version

# Select the top relevant MCP tools for a specific task (prevents tool-bloat)
mcptoon select "<task description>"

# Manage tool exposure level (compact vs full)
mcptoon config set exposure compact
mcptoon config set exposure full

# Toggle tool output compression
mcptoon config set compress on
mcptoon config set compress off

# Retrieve original uncompressed output if truncated
mcptoon_retrieve handle=<id>

# Index large documentation folders offline (no LLM tokens spent)
mcptoon docs index <path/to/docs>

# Query the indexed documentation to get only relevant files
mcptoon docs resolve "<user question>"

# Manage skill catalog
mcptoon skills list
mcptoon skills doctor
```

## Best Practices
1. **Tool Overload Mitigation**: When more than 20 MCP tools are present, use `mcptoon select "<task>"` to isolate the exact tools needed.
2. **Offline Doc Indexing**: Never pass entire documentation trees into the prompt. Run `mcptoon docs index` and retrieve only the target section with `mcptoon docs resolve`.
