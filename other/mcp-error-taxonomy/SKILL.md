---
name: mcp-error-taxonomy
description: Standardized JSON-RPC 2.0 error taxonomy and diagnostic payloads for Model Context Protocol servers.
---

# MCP Error Taxonomy

## Objective
Standardize error payloads returned by MCP tool servers, enabling automated agent recovery without generic crash cascades.

## Taxonomy
- `-32700`: Parse error (invalid JSON).
- `-32600`: Invalid Request (malformed structure).
- `-32601`: Method not found (unsupported tool).
- `-32602`: Invalid params (parameter validation failure).
- `-32603`: Internal server error (unhandled execution exception).
