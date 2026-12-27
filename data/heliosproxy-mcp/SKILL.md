---
name: heliosproxy-mcp
description: Configure and operate HeliosProxy's governed MCP agent gateway (`[mcp]`, `[[agent_contracts]]`, `[branch]`, `McpToolCache`, persistent `memory_*` tools, and PG/Nano branch sandboxes). Use when the user asks about "MCP server", "agent contracts", "branch_create", "agent memory", or "Claude/Cursor database gateway".
allowed-tools: Bash(curl *), Bash(heliosdb-proxy *), Read, Grep
related: [heliosproxy-overview, heliosproxy-connect, heliosproxy-config, heliosproxy-health]
---

# Governed MCP Agent Gateway & Branch Sandboxes

Expose a policy-enforced 13-tool Model Context Protocol server (`query`, `list_tables`, `explain`, `explain_route`, `branch_{create,list,switch,drop}`, `memory_{put,get,list,search,delete}`) over PostgreSQL or HeliosDB-Nano via JSON-RPC 2.0 HTTP `POST`.

## When to use

- Granting AI coding agents or workflow bots read-only or contract-bounded SQL access without raw database credentials
- Giving each agent an isolated Postgres `TEMPLATE` database or HeliosDB-Nano branch sandbox
- Enabling per-principal `memory_*` persistence or caching of tool results (`McpToolCache`)

🔵 Read-only for `tools/list`, `explain_route`, and read-only `[[agent_contracts]]` calls
🟠 Mutating for `memory_put`, `branch_create`, and `branch_drop`

## Surfaces

| Surface | When to use |
|---|---|
| `POST http://127.0.0.1:9092/` | JSON-RPC 2.0 MCP client calls (`initialize`, `tools/list`, `tools/call`) |
| `GET /api/mcp/cache` & `POST /api/mcp/cache/clear` | Inspect or flush `McpToolCache` on admin port `:9090` |
| `GET/POST/DELETE /api/branch` | Inspect or manage branch sandboxes over admin REST |

## Recipes

### Recipe 1: Contract-governed MCP with branch sandboxes & memory

```toml
listen_address = "127.0.0.1:6432"

[mcp]
enabled = true
listen_address = "127.0.0.1:9092"
backend_host = "127.0.0.1"
backend_port = 5432
backend_user = "postgres"
read_only = true
contract = "sandbox-agent"
tool_cache_enabled = true
branch_tools_enabled = true
memory_enabled = true
memory_auto_create = true
memory_backend_user = "helios_memory"
memory_backend_password = "${MCP_MEMORY_PASSWORD:-memory-dev-pw}"

[[mcp.principals]]
id = "builder-agent"
token = "${MCP_AGENT_TOKEN:-dev-agent-token}"

[[agent_contracts]]
id = "sandbox-agent"
read_only = true
allowed_verbs = ["SELECT"]
allowed_tables = ["orders", "customers"]
require_limit = true
max_rows = 500
allow_branch_tools = true

[branch]
enabled = true
backend_host = "127.0.0.1"
backend_port = 5432
admin_user = "postgres"
base_database = "postgres"
base_branch = "main"
route_enabled = true
route_mode = "database"

[[nodes]]
host = "127.0.0.1"
port = 5432
role = "primary"
```

### Recipe 2: Call `tools/list` and `branch_create` over JSON-RPC

```bash
curl -s http://127.0.0.1:9092/ \
  -H "Authorization: Bearer ${MCP_AGENT_TOKEN:-dev-agent-token}" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | jq .

curl -s http://127.0.0.1:9092/ \
  -H "Authorization: Bearer ${MCP_AGENT_TOKEN:-dev-agent-token}" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"branch_create","arguments":{"name":"sandbox_1"}}}' | jq .
```

## Pitfalls

- **Non-loopback `[mcp]` listen addresses refuse open access:** Configure `auth_token`, `[[mcp.principals]]`, or `use_proxy_auth = true` (or explicit `allow_insecure = true` in lab environments).
- **Separate `memory_backend_user` required under `strict_config`:** Set `memory_backend_user` to a distinct role from `backend_user` when `memory_enabled = true`.
- **HeliosDB-Nano parent branch:** Set `[branch] base_branch = "main"` (default) and `route_mode = "nano"` (Nano is also detected automatically) so `branch_create` emits unquoted `CREATE DATABASE BRANCH <name> FROM main`.

## See also

- `heliosproxy-overview` — pick another domain skill
- `heliosproxy-connect` — `EXPLAIN (HELIOS)` and `/api/route/explain`
- Starter: [`examples/builders/ai-agent-mcp-sandbox/`](../../../examples/builders/ai-agent-mcp-sandbox/README.md)
