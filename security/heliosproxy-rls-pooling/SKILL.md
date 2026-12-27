---
name: heliosproxy-rls-pooling
description: Multiplex PostgreSQL Row-Level Security (`SET app.tenant_id`, `SET ROLE`), track prepared statements in transaction pooling (SHA-256 `guc_digest`), and configure causal WAL LSN read-your-writes + JWT `from_claim` tenant binding. Use when the user asks about "RLS pooling", "PgBouncer SET ROLE", "multiplex_session_settings", "guc_digest", or "tenant_binding from_claim".
allowed-tools: Bash(psql *), Bash(curl *), Bash(heliosdb-proxy *), Read
related: [heliosproxy-overview, heliosproxy-connect, heliosproxy-config, heliosproxy-sharding]
---

# RLS Pooling, GUC Multiplexing & Multi-Tenancy

Multiplex thousands of RLS tenant connections and `SET ROLE` sessions over a small backend pool in Transaction mode without connection pinning.

## When to use

- Replacing PgBouncer session mode when Postgres RLS uses `SET app.tenant_id` or `SET ROLE`
- Sharing pooled sockets safely with Prisma, Drizzle, `pgx`, `psycopg`, or `node-postgres` prepared statements
- Enforcing JWT / OAuth / API-key `tenant_binding = "from_claim"` and `[multi_tenancy]` quotas alongside causal LSN reads

🔵 Read-only for inspecting `/api/stats`, `/pools`, and `EXPLAIN (HELIOS)`

## Recipes

### Recipe 1: Enable GUC digest matching + clean-reset elision + causal LSNs

```toml
listen_address = "127.0.0.1:6432"
admin_address = "127.0.0.1:9090"

[pool_mode]
mode = "transaction"
max_pool_size = 64
min_idle = 8
prepared_statement_mode = "track"
multiplex_session_settings = true
skip_clean_reset = true

[load_balancer]
read_strategy = "least_connections"
read_write_split = true

[lag_routing]
enabled = true
causal_lsn = true

[health]
user = "postgres"

[[nodes]]
host = "127.0.0.1"
port = 5432
role = "primary"

[[nodes]]
host = "127.0.0.1"
port = 5433
role = "standby"
```

### Recipe 2: Validate and observe pool reuse in `heliosdb-proxy top`

```bash
heliosdb-proxy check --strict -c proxy.toml
heliosdb-proxy top --admin http://127.0.0.1:9090 --once --json | jq '{pools, stats}'
```

## Pitfalls

- **Never put pooling keys under `[pool]`:** Pooling mode (`mode = "transaction"`), `prepared_statement_mode`, `multiplex_session_settings`, and `skip_clean_reset` all belong under `[pool_mode]`.
- **Pass-through authentication limits this mode:** With `[auth] mode = "passthrough"` (the default) the proxy holds no passwords, so in transaction pooling it can open a new connection for a session only if the backend asks for none; otherwise the request waits for one that another session of the same user releases, for one `[health] check_interval_secs` at most, and then the session ends with an error. Use `mode = "scram"` with an `auth_file` that holds the passwords in plain text, or a backend that trusts the proxy's address.
- **Missing `[health] user` hides WAL LSNs:** Always configure `[health] user` when using `[lag_routing] causal_lsn = true` or HTTP `X-Helios-Commit-LSN`.
- **Row-isolation defense-in-depth:** `[multi_tenancy]` SQL rewriting protects simple/extended statements; always pair it with native PostgreSQL RLS (`CREATE POLICY`) or restricted tenant roles as your hard boundary.

## See also

- `heliosproxy-overview` — pick another domain skill
- `heliosproxy-sharding` — `SET helios.tenant` sharded read+write pinning
- Starter: [`examples/builders/nextjs-jwt-rls-pooling/`](../../../examples/builders/nextjs-jwt-rls-pooling/README.md)
