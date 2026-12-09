---
name: mcp-request-id-tracing
description: Distributed tracing and W3C trace-context propagation across multi-agent Model Context Protocol tool chains.
---

# MCP Request ID Tracing

## Objective
Correlate cascading tool calls across agent swarms and microservices by injecting structured traceparent and request identifiers into JSON-RPC meta fields.

## Protocol Schema
```json
{
  "jsonrpc": "2.0",
  "method": "tools/call",
  "params": {
    "name": "search_code",
    "arguments": { "query": "auth" },
    "_meta": {
      "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01",
      "agent_id": "orchestrator-main"
    }
  },
  "id": "req-9901"
}
```
