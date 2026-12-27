---
name: heliosproxy-connect
description: Connect PostgreSQL clients or AI agents to HeliosProxy. Use `/*helios:route=primary|standby|vector*/` hints, causal LSN read-your-writes, `EXPLAIN (HELIOS)`, `POST /api/route/explain`, and MCP `explain_route` / branch tools. Use when the user says "connect to the proxy", "psql -h proxy", "explain route", "EXPLAIN (HELIOS)", or "force read to primary/vector".
allowed-tools: Bash(psql *), Bash(curl *), Read
related: [heliosproxy-overview, heliosproxy-topology, heliosproxy-health, heliosproxy-config]
---

# Connect & Inspect Routing on HeliosProxy

The proxy speaks the PostgreSQL wire protocol (`0.0.0.0:5432` by default)
plus optional HTTP SQL (`127.0.0.1:9093`), GraphQL (`0.0.0.0:9091`), and
MCP JSON-RPC (`127.0.0.1:9092`) gateways.

## When to use

- First SQL round-trip after `heliosproxy-start`
- Inspecting how the proxy classifies, routes, caches, or tenant-filters a statement (`EXPLAIN (HELIOS)` / `/api/route/explain` / MCP `explain_route`)
- Directing queries via `/*helios:...*/` routing hints (`primary`, `standby`, `vector`, `node=...`, `min_lsn=...`, `branch=...`)
- Verifying Transaction-mode prepared statements and session GUC / RLS multiplexing

🔵 Read-only for `EXPLAIN (HELIOS)` and `/api/route/explain` (zero backend sockets touched); `SELECT 1` opens a normal client session.

## Surfaces

| Surface | Notes |
|---|---|
| `psql`, `pgx`, `asyncpg`, `tokio-postgres`, JDBC | Standard PG wire (`5432` default). In Transaction mode prepared statements work by default; session `SET` GUCs need `[pool_mode] multiplex_session_settings = true` |
| `EXPLAIN (HELIOS) <sql>` | In-proxy SQL diagnostic (`FORMAT TEXT` or `FORMAT JSON`), answered directly on PG wire without touching a backend |
| `POST /api/route/explain` | Admin HTTP dry-run route, cache, cost, and tenant-isolation explainer |
| `POST /api/sql` | Admin HTTP SQL execution returning `{query_type, routed_to, node_role, result}` |
| MCP (`POST` JSON-RPC) | Tools `query`, `list_tables`, `explain`, `explain_route`, plus opt-in `memory_*` and `branch_*` |

## Recipes

### Recipe 1: Round-trip with `psql`

```bash
psql -h 127.0.0.1 -p 5432 -U postgres -d demo -c "SELECT 1"
```

### Recipe 2: Dry-run routing & policy inspection with `EXPLAIN (HELIOS)`

Ask the proxy how it will handle any statement without executing it on PostgreSQL:

```bash
psql -h 127.0.0.1 -p 5432 -U postgres -d demo \
  -c "EXPLAIN (HELIOS, FORMAT JSON) SELECT * FROM orders WHERE tenant_id = 42"
```

Or via the Admin HTTP API (simulating tenant, user, transaction state, or causal `min_lsn`):

```bash
curl -s -X POST http://127.0.0.1:9090/api/route/explain \
  -H 'Content-Type: application/json' \
  -d '{
    "sql": "/*helios:route=vector*/ SELECT id FROM items ORDER BY embedding <=> '\''[1,2,3]'\'' LIMIT 5",
    "tenant": "acme",
    "min_lsn": "0/16B3748"
  }' | jq .
```

Returns `{classification, target_node, route_reason, rate_limit_cost, tenant_isolation, cache}`.
AI agents connected to `[mcp]` can call the `explain_route` tool for the exact same report, and (when `[mcp] branch_tools_enabled = true`) create isolated database branches with `branch_create`, `branch_switch`, `branch_list`, and `branch_drop`.

### Recipe 3: Route hints (`primary`, `standby`, `vector`, `min_lsn`, `node`)

```sql
/*helios:route=primary*/ SELECT current_setting('server_version');
/*helios:route=standby*/ SELECT * FROM reporting_summary LIMIT 10;
/*helios:route=vector*/ SELECT id FROM embeddings ORDER BY vec <=> '[0.1,0.2]' LIMIT 10;
/*helios:min_lsn=0/16B3748*/ SELECT * FROM orders WHERE id = 99;
/*helios:node=replica-1*/ SELECT 1;
```

Requires `--features routing-hints` and `[routing_hints] enabled = true`.
`route=vector` selects healthy read-eligible nodes carrying `"vector"` in
`[[nodes]] tags` (governed by `[routing_hints] vector_fallback`).

### Recipe 4: Causal LSN Read-Your-Writes across sessions and gateways

When `[lag_routing] enabled = true` and `causal_lsn = true` (default):
- Within a PG-wire session, writes automatically advance the session's causal watermark; subsequent reads route to a standby as soon as `standby.replay_lsn >= watermark` (or stay on the primary until standbys catch up).
- Across sessions or microservices, set `SET helios.min_lsn = '0/16B3748'` on PG wire, or pass `X-Helios-Commit-LSN` / `X-Helios-Min-LSN` headers on the HTTP and GraphQL gateways (optionally HMAC-signed via `[lag_routing] causal_token_secret`).

### Recipe 5: Transaction pooling with prepared statements and RLS GUCs

Two `[pool_mode]` settings matter here:
- `prepared_statement_mode = "track"`, the default in Transaction/Statement modes (tracks both protocol-level named `Parse` and SQL `PREPARE`, transparently re-preparing on any pooled backend connection that lacks the statement), and
- `multiplex_session_settings = true`, off by default (tracks session-level `SET`/`RESET`, including custom RLS settings like `SET app.tenant_id = '42'`, matching pooled backends by 256-bit SHA-256 digest).

```bash
psql "host=127.0.0.1 port=5432 user=app dbname=app_db sslmode=require" \
  -c "SET app.tenant_id = 'acme'; SELECT count(*) FROM invoices;"
```

### Recipe 6: Inspect live routing execution via `POST /api/sql`

```bash
curl -s -X POST http://127.0.0.1:9090/api/sql \
  -H 'Content-Type: application/json' \
  -d '{"query":"SELECT 1"}' | jq .
```

## Pitfalls

- **`FATAL: TLS required for proxy authentication`** — `[auth] require_tls = true` is active (default for `jwt`/`oauth`/`api_key`/`ldap`); connect with `sslmode=require` (or `verify-full`).
- **A transaction stays on one connection** — once `BEGIN` runs, all statements inside that transaction execute on the connection chosen at transaction start; place routing hints before or outside explicit transactions.
- **A routing hint in a prepared statement counts only for the request that parses it** — when the statement is executed again without a `Parse`, `route`, `node`, `consistency`, `max_lag`, `min_lsn` and `branch` are not looked at. Send the statement unprepared to choose the node of every execution.
- **`POST /api/sql` is an administrative endpoint** — protect non-loopback admin ports with `admin_token` and use PG wire or `[http_gateway]` for application traffic.

## See also

- `heliosproxy-topology` — inspect `/topology`, `/nodes`, and `/api/schema_routing`
- `heliosproxy-health` — verify `/health/ready`, `/capabilities`, and `/api/stats`
- `heliosproxy-config` — `[tls]`, `[auth]`, `[pool_mode]`, `[routing_hints]`, `[lag_routing]`
- Code: [`src/server/explain_helios.rs`](../../../src/server/explain_helios.rs), [`src/server/mod.rs`](../../../src/server/mod.rs)
