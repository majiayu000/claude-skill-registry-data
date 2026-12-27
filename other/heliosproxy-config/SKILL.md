---
name: heliosproxy-config
description: Author, edit, or validate `proxy.toml` (`heliosdb-proxy check -c proxy.toml`). Walk through every block (top-level keys, nodes, pool_mode, switchover, batch, auth, cache, rate_limit, circuit_breaker, analytics, schema_routing, graphql_gateway, mcp, plugins, anomaly, edge, multi_tenancy, runtime, observability). Use when the user asks "how do I configure X", "where do I put Y in proxy.toml", or pastes a TOML snippet that doesn't load.
allowed-tools: Read, Grep, Glob, Bash(heliosdb-proxy *), Bash(curl *)
related: [heliosproxy-overview, heliosproxy-start, heliosproxy-install]
---

# Configure HeliosProxy

`proxy.toml` is the single source of truth. Reference configs ship in
the repo: `config/proxy.minimal.toml` (smallest valid file),
`config/proxy.example.toml` (commented starter), `config/proxy.postgres.toml`,
and `config/proxy.full.toml` (every section, commented). The authoritative
key reference is `docs/configuration.md`; the parser is `ProxyConfig` in
`src/config.rs`.

## When to use

- Authoring or validating a deployment's `proxy.toml`
- Configuring identity auth (`jwt`, `oauth`, `api_key`, `ldap`, `cert`), rate limiting, adaptive circuit breakers, analytics, schema/vector routing, or gateways
- Diagnosing "feature returns 503" → inspect `GET /capabilities` or run `heliosdb-proxy check -c proxy.toml --strict`
- Reloading config live with `SIGHUP`

🔵 Read-only — editing a file; `heliosdb-proxy check` opens zero sockets; `SIGHUP` applies live-reloadable settings

## Top-level keys and sections

There is **no `[server]` table**: `listen_address` (default `"0.0.0.0:5432"`),
`admin_address` (default `"127.0.0.1:9090"`), `admin_token`,
`admin_allow_insecure`, `strict_config`, `tr_enabled`, `tr_mode`,
`tr_read_functions`, `write_timeout_secs`, `optimize_unnamed_parse`,
`function_call`, and `shutdown_drain_timeout_secs` sit at the document root.
Logging is `--log-level` / `--json-logs` / `RUST_LOG`, not TOML.

| Section | Purpose | Cargo feature |
|---|---|---|
| `[[nodes]]` | Backend nodes: `host`, `port`, `role` (`primary` / `standby` / `replica`), `weight`, `enabled`, `name`, `max_connections`, `synchronous`, `tags` | core |
| `[pool]`, `[pool_mode]` | Node bounds, timeouts (`acquire_timeout_secs` default `30`), `mode` (`session` / `transaction` / `statement`, default `"session"`), `prepared_statement_mode`, `multiplex_session_settings` | `pool-modes` (default) |
| `[load_balancer]`, `[health]` | Read strategy, `standby_reads`, latency gate; health/LSN probes | core |
| `[lag_routing]` | Replica lag ceiling + causal LSN read-your-writes (`causal_lsn = true`, `causal_token_secret`) | `lag-routing` |
| `[routing_hints]` | SQL-comment hints (`/*helios:route=primary\|standby\|vector*/`, `vector_fallback`) | `routing-hints` |
| `[tr]` | Temporary tables and `WITH HOLD` cursors after a failover (`restore_temp_tables`, `restore_cursors`, both off) | core |
| `[runtime]` | Threads for client connections: `mode = "work_stealing"` (default) or `"thread_per_core"` (opt-in, since 3.5.0), `workers`, `pin_cores`. Startup only | core |
| `[topology]`, `[auto_promote]` | `static` (default), `postgres`, `patroni`, `heliosdb`; opt-in standby promotion, in one proxy only | `postgres-topology` / `heliosdb-topology` |
| `[fleet]`, `[sharding]` | Signed requests between proxies, promotion votes (not a fence); `hdb_slot_v1`/`pg_hash` sharding, scatter-gather, 2PC, slot-range handovers | core |
| `[switchover]`, `[batch]` | Switchover hold gate (`/api/switchover`) + reconnect backoffs; opt-in autocommit `INSERT` coalescing | core |
| `[tls]` | Client TLS termination + outbound `backend_tls_mode` / `backend_ca_path` | core |
| `[auth]`, `[[hba]]` | `mode = "passthrough" \| "scram" \| "jwt" \| "oauth" \| "api_key" \| "ldap" \| "cert"`, `[[auth.role_map]]`, `tenant_binding`; HBA rules | core (`scram`), `auth-proxy`, `ldap-auth` |
| `[cache]` | L1/L2/L3 result cache, catalog `dependency_resolution`, `single_flight`, `extended_protocol`, `logical` invalidation, `peer_mesh_*` | `query-cache`, `distribcache` |
| `[rate_limit]` | `key_by` (`user`/`client_ip`/`database`/`global`/`tenant`), `[rate_limit.costs]`, `[rate_limit.priority]`, `on_limit` (`reject`/`queue`/`throttle`), `[[rate_limit.overrides]]` | `rate-limiting` |
| `[circuit_breaker]` | Sliding-window breaker, `trip_on_sqlstates`, `adaptive_*`, `[[circuit_breaker.nodes]]` | `circuit-breaker` |
| `[analytics]` | Query fingerprinting, `[analytics.slow_query]`, `[analytics.patterns]`, `[analytics.sampling]` | `query-analytics` |
| `[schema_routing]` | Background catalog discovery (`discover`), `[[nodes]] tags`, `route_vector`, `[[schema_routing.tables]]`, `[[schema_routing.rules]]` | `schema-routing` |
| `[multi_tenancy]` | `row`/`schema`/`database`/`branch` isolation, per-tenant pools & budgets | `multi-tenancy` |
| `[query_rewrite]` | SQL table, `WHERE`, and `LIMIT` rewrite rules (`[[query_rewrite.rules]]`) | `query-rewriting` |
| `[plugins]` | Signed WASM artefacts, `trust_root`, `hot_reload` | `wasm-plugins` |
| `[anomaly]` | SQLi heuristics, auth bursts, rate spikes, novel fingerprints | `anomaly-detection` |
| `[edge]` | `role = "home" \| "edge"` geo cache + SSE invalidation | `edge-proxy` |
| `[http_gateway]`, `[graphql_gateway]`, `[mcp]`, `[[agent_contracts]]` | Serverless `/sql`, GraphQL (`introspect`, `read_only`, `cache_enabled`), MCP (`explain_route`, memory, `branch_tools_enabled`), `use_proxy_auth` | core (`graphql-gateway` for GraphQL) |
| `[observability]` | OpenTelemetry traces of HTTP `/sql`, GraphQL and MCP requests; exports only with `otlp_endpoint` (full URL with `/v1/traces`). Startup only | `observability` |
| `[oads]` | Open Agent Data Standards hooks. Startup only | `oads` |
| `[branch]`, `[mirror]`, `[limits]`, `[journal]`, `[admin]` | Branch databases, traffic mirroring, wire bounds, recovery journal, `/api/stats` cap | core |

`[ha]` is **rejected** at startup (promotion is external or via opt-in
`[auto_promote]`). Unknown keys log startup warnings and are rejected when
`strict_config = true` or `heliosdb-proxy check --strict` is used.

## Recipes

### Recipe 1: Minimal production starter + offline pre-flight check

```toml
strict_config  = true
listen_address = "0.0.0.0:5432"
admin_address  = "127.0.0.1:9090"

[pool_mode]
mode = "transaction"
multiplex_session_settings = true

[[nodes]]
name = "primary"
host = "pg-primary"
port = 5432
role = "primary"

[[nodes]]
name = "replica-1"
host = "pg-replica-1"
port = 5432
role = "standby"
tags = ["analytics", "vector"]

[health]
check_interval_secs = 5
failure_threshold   = 3
user                = "helios_monitor"
password            = "${HEALTH_PASSWORD:-monitor}"
database            = "postgres"

[lag_routing]
enabled    = true
causal_lsn = true
```

Validate offline before starting or reloading (checks TOML keys, feature
availability, `[[hba]]` CIDRs, `[auth]` files, `[tls]` PEM pairs & X.509
expiry, and `[plugins]` Ed25519 signatures with zero network sockets):

```bash
heliosdb-proxy check -c proxy.toml --strict
heliosdb-proxy check -c proxy.toml --strict --json | jq .
```

### Recipe 2: Zero-trust JWT identity auth + tenant binding

```toml
[tls]
enabled   = true
cert_path = "/etc/heliosproxy/server.crt"
key_path  = "/etc/heliosproxy/server.key"

[auth]
mode           = "jwt"
auth_file      = "/etc/heliosproxy/backend_roles.txt"
require_tls    = true
role_selection = "mapped"
tenant_claim   = "tenant_id"
tenant_binding = "from_claim"
default_role   = "app_readonly"

[auth.jwt]
issuers    = ["https://idp.example.com"]
audience   = "helios-db"
algorithms = ["RS256", "ES256"]
jwks_url   = "https://idp.example.com/.well-known/jwks.json"

[[auth.role_map]]
group = "dba"
role  = "app_admin"

[[auth.role_map]]
scope = "db:write"
role  = "app_rw"
```

Other supported `mode` values: `"passthrough"` (default), `"scram"`,
`"oauth"` (`[auth.oauth]`), `"api_key"` (`[auth.api_keys]`), `"ldap"`
(`[auth.ldap]`, requires `ldap-auth`), and `"cert"` (`[auth.cert]` with
`[tls] require_client_cert = true`). HTTP, GraphQL, and MCP gateways can
share the same verifier via `use_proxy_auth = true`.

### Recipe 3: Switchover hold gate + opt-in `INSERT` batching

```toml
[switchover]
max_hold_ms              = 5000
max_held_requests        = 10000
hold_reads               = false
auto_hold_on_leader_loss = true
release_jitter_ms        = 100

[batch]
enabled     = true
tables      = ["public.events", "public.audit_log"]
max_rows    = 500
max_wait_ms = 2
max_bytes   = 524288
```

### Recipe 4: Tenant/cost rate limiting, adaptive circuit breaker, and analytics

```toml
[rate_limit]
enabled         = true
key_by          = "tenant"
default_qps     = 500
default_burst   = 1000
cost_estimation = true
cost_hints      = "raise_only"
on_limit        = "queue"
max_wait_ms     = 2000
queue_size      = 500

[rate_limit.costs]
select        = 1
insert        = 2
update        = 3
delete        = 3
ddl           = 10
vector_search = 5

[circuit_breaker]
enabled            = true
failure_threshold  = 5
failure_window_secs = 30
open_secs          = 10
trip_on_sqlstates  = ["57P01", "57P03", "53300"]
adaptive_enabled   = true
adaptive_sigma     = 3.0

[analytics]
enabled           = true
slow_query_ms     = 250
expose_query_text = false

[analytics.patterns]
n_plus_one_detection = true
n_plus_one_threshold = 5
burst_detection      = true
```

### Recipe 5: Schema & vector routing, GraphQL introspection, and query cache

```toml
[cache]
enabled                    = true
trust_backend_read_effects = true
dependency_resolution      = "catalog"
single_flight              = true
extended_protocol          = "on"

[schema_routing]
enabled             = true
discover            = true
discovery_schemas   = ["public"]
olap_min_rows       = 1000000
route_vector        = true

[graphql_gateway]
enabled            = true
listen_address     = "127.0.0.1:9091"
backend_host       = "pg-primary"
backend_port       = 5432
backend_user       = "app_ro"
backend_database   = "app"
use_proxy_auth     = true
read_only          = true
introspect         = true
expose_all_columns = false
cache_enabled      = true

[[graphql_gateway.tables]]
name    = "orders"
columns = ["id", "customer_id", "total_cents", "status"]
```

### Recipe 6: Edge-mode proxy and anomaly detection

```toml
[anomaly]
enabled             = true
rate_window_secs    = 60
spike_z_threshold   = 3.0
auth_window_secs    = 60
auth_warning_count  = 5
auth_critical_count = 10
event_buffer_size   = 1024
max_auth_windows    = 10000

[edge]
enabled          = true
role             = "edge"
home_url         = "https://home-proxy:9090"
auth_token       = "${EDGE_HOME_TOKEN:-replace-me}"
edge_id          = "edge-eu-west"
region           = "eu-west"
default_ttl_secs = 60
max_entries      = 10000
```

### Recipe 7: Traces of gateway requests (OpenTelemetry)

```toml
[observability]
enabled       = true
otlp_endpoint = "http://otel-collector:4318/v1/traces"
service_name  = "heliosdb-proxy"
sample_ratio  = 0.1
```

One span per request to the HTTP SQL, GraphQL and MCP gateways. A request
with a `traceparent` header continues the trace of its caller. PostgreSQL-wire
traffic is not traced. Without `otlp_endpoint` nothing is exported.

### Recipe 8: Validate and apply config changes (`SIGHUP`)

```bash
heliosdb-proxy check -c /etc/heliosproxy/proxy.toml --strict
sudo systemctl reload heliosproxy   # ExecReload=/bin/kill -HUP $MAINPID
# or: kill -HUP $(pgrep -x heliosdb-proxy)
```

`SIGHUP` applies the node list, `[tls]` certificates, `[[hba]]`,
`admin_token`, the files and role mappings of `[auth]`, `[rate_limit]`
limits/costs/overrides, `[circuit_breaker]` thresholds, `[analytics]`
thresholds/sampling, `tr_mode` for new sessions and the size of per-tenant
caps, and it rescans the plugin directory. It does not apply `[runtime]`,
`[observability]`, `[oads]`, `[cache]`, `[limits]`, `[topology]`,
`[switchover]`, `[batch]`, `[journal]`, the gateways and other sections that
are read at startup: the proxy keeps the running values and, for most of
them, logs a warning. The full list is in `docs/configuration.md`, "What a
SIGHUP does not apply".

## Pitfalls

- **`[server]`, `[ha]`, and `address = "host:port"` in `[[nodes]]`** do
  not exist in `ProxyConfig`: use root keys, `host` + `port`, and
  `[topology]` / `[auto_promote]`.
- **Always run `heliosdb-proxy check -c proxy.toml --strict` in CI** to
  catch unknown keys, uncompiled features, expired certificates, or
  unsigned plugins before rollout.
- **Query cache safety contract**: `[cache]` caches only constant integer
  `SELECT`s until `[cache] trust_backend_read_effects = true` is set;
  when enabled, `dependency_resolution` defaults to `"catalog"` so views,
  RLS policies, and partitions invalidate automatically on base-table writes.

## See also

- [`config/proxy.minimal.toml`](../../../config/proxy.minimal.toml) — smallest valid file
- [`config/proxy.example.toml`](../../../config/proxy.example.toml) — commented starter
- [`config/proxy.full.toml`](../../../config/proxy.full.toml) — every section, commented
- [`docs/configuration.md`](../../../docs/configuration.md) — every key with its default
- `heliosproxy-start` — launch with the validated config
- `heliosproxy-shutdown` — drain semantics of a restart
- Code: [`src/config.rs`](../../../src/config.rs), [`src/check_cli.rs`](../../../src/check_cli.rs)
