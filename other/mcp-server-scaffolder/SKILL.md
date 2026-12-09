---
name: mcp-server-scaffolder
description: End-to-end scaffolding methodology for Model Context Protocol (MCP) servers in Python and TypeScript with stdio/SSE transports and schema validation.
---

# MCP Server Scaffolder

## Objective
Bootstrap production-grade Model Context Protocol (MCP) servers that connect LLMs seamlessly to external tools, databases, and filesystem resources with typed schemas and resilient error handling.

## Standards

1. **Protocol Compliance**:
   - Adhere strictly to Anthropic/MCP Specification (JSON-RPC 2.0).
   - Support `tools/list` and `tools/call` endpoints.
   - Return errors using standard MCP error codes: `-32600` (Invalid Request), `-32601` (Method Not Found), `-32602` (Invalid Params).

2. **Transport Strategy**:
   - Default: `stdio` (fastest, secure, ideal for local agent orchestration).
   - Alternative: `SSE` (Server-Sent Events) for distributed network microservices.

3. **Input Validation**:
   - Enforce schema contracts using Pydantic (Python) or Zod (TypeScript).
   - Reject unvalidated parameters before execution.

## Scaffolding Architecture

```mermaid
flowchart LR
    A[LLM Agent Client] <-->|JSON-RPC 2.0 over Stdio| B[MCP Server Process]
    B --> C[Router / Dispatcher]
    C --> D[Tool Handlers]
    C --> E[Resource Providers]
    C --> F[Prompt Templates]
```

## Quickstart Template (Python)

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("demo-server")

@mcp.tool()
def execute_query(query: str) -> str:
    """Execute read-only database query."""
    return f"Results for: {query}"

if __name__ == "__main__":
    mcp.run()
```

