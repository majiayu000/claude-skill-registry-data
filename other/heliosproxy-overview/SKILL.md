---
name: heliosproxy-overview
description: Top-level navigation for HeliosProxy. Auto-loads when the user mentions "heliosproxy", "helios proxy", or pastes its admin REST output / config / log lines. Routes to one of 24 domain skills (install, start, config, shutdown, connect, rls-pooling, sharding, mcp, topology, health, chaos, switchover, time-travel, shadow-execute, anomaly, plugin-{pack,load,kv,catalog}, edge, demo-{up,down}, release, iac). Use this skill to find the right skill before going deep.
allowed-tools: Bash(curl *), Bash(psql *), Bash(heliosdb-proxy *), Read, Grep, Glob
related: [heliosproxy-install, heliosproxy-start, heliosproxy-config]
---

# HeliosProxy — Operational Overview

## When to use

Any task involving HeliosProxy. This skill is the index — it answers
"which skill should I read?" and gives a one-shot orientation.
After picking a domain skill, follow that skill's recipes.

🔵 Read-only (just navigation)

## What is HeliosProxy

PostgreSQL-wire-protocol connection router and intelligent query proxy.
Sits between applications/agents and a PG-compatible cluster
(PostgreSQL ≥12, HeliosDB-Lite/Nano/Full, and PG-wire backends).
Crate name: `heliosdb-proxy`. Binaries: `heliosdb-proxy` and
`helios-plugin`. Repo: `HeliosDatabase/HeliosDB-Proxy`. Default listen
addresses: PG `0.0.0.0:5432`, admin `127.0.0.1:9090`.

Key daemon capabilities:
- **Pooling**: Session, Transaction, and Statement modes with prepared-statement tracking (`prepared_statement_mode = "track"`) and SHA-256 session GUC / RLS multiplexing (`multiplex_session_settings = true`).
- **HA & Cutover**: Transaction Replay (`tr_enabled`), Switchover Hold Gate (`[switchover]` + `/api/switchover`), opt-in autocommit `INSERT` coalescing (`[batch]`), PostgreSQL / Patroni topology tracking (`[topology]`), and single-proxy `[auto_promote]`.
- **Caching & Freshness**: L1/L2/L3 Query Cache with catalog dependency resolution (`pg_rewrite` / `pg_depend` / `pg_policy` / `pg_inherits`), single-flight miss coalescing, extended-protocol L1, logical invalidation, and Causal LSN Read-Your-Writes (`[lag_routing] causal_lsn = true`).
- **Zero-Trust Auth & Policies**: `[auth]` (`passthrough`, `scram`, `jwt`, `oauth`, `api_key`, `ldap`, `cert`, `[[auth.role_map]]`, `tenant_binding`), `[rate_limit]` (`key_by = "tenant"`, `[rate_limit.costs]`, `on_limit = "queue"|"throttle"`), adaptive `[circuit_breaker]` (`trip_on_sqlstates`), `[multi_tenancy]`, `[analytics]` (`/slow`, `/patterns`, `/intents`), and `[anomaly]`.
- **Routing, Plugins & Gateways**: `[schema_routing]` catalog discovery + `[[nodes]] tags` + `/*helios:route=vector*/`, `[sharding]` key/scatter/2PC/handover routing (`EXPLAIN SHARD`, `/api/sharding/*`), `[fleet]` multi-proxy coordination & CLI (`heliosdb-proxy cluster`), `/api/upgrade`, signed WASM `[plugins]` with hot-reload, HTTP SQL (`[http_gateway]`), GraphQL (`[graphql_gateway]` with catalog introspection, `$variables`, mutations, and shared cache), MCP (`[mcp]` with `explain_route`, agent memory, and branch sandbox tools), in-proxy `EXPLAIN (HELIOS)` (`/api/route/explain`), and offline `heliosdb-proxy check -c proxy.toml`.
- **Several proxies, HeliosDB nodes**: `[cache] peer_mesh_*` shares cache entries between proxies (`distribcache` feature), `[topology] provider = "heliosdb"` tracks the primary of HeliosDB nodes (`heliosdb-topology` feature).
- **Runtime & Traces (since 3.5.0)**: `[runtime] mode = "thread_per_core"` (opt-in; one worker thread per CPU, `GET /runtime`) and `[observability]` (OpenTelemetry traces of HTTP SQL, GraphQL and MCP requests; PostgreSQL-wire traffic is not traced).

## Pick a skill

| If the task is about… | Read |
|---|---|
| Installing the binary, building from source, picking feature flags | `heliosproxy-install` |
| Daemonizing, CLI flags, env vars, systemd, `[runtime]` worker threads | `heliosproxy-start` |
| `proxy.toml` syntax, `heliosdb-proxy check`, auth/cache/policy/gateway blocks, SIGHUP reload | `heliosproxy-config` |
| SIGTERM / SIGUSR2 drain semantics, observing shutdown | `heliosproxy-shutdown` |
| `psql` round-trip, `/*helios:...*/` hints, `EXPLAIN (HELIOS)`, `/api/route/explain` | `heliosproxy-connect` |
| Multiplexing `SET ROLE` / RLS GUCs (`guc_digest`), prepared stmts, JWT `from_claim`, causal LSNs | `heliosproxy-rls-pooling` |
| 1-hop `16,384`-slot sharding (`hdb_slot_v1` / `pg_hash`), `SHARD REFERENCE`, 2PC / `auto_1pc_nano`, `shard` CLI | `heliosproxy-sharding` |
| Governed `[mcp]` agent gateway, `[[agent_contracts]]`, `memory_*`, PG/Nano `branch_*` sandboxes | `heliosproxy-mcp` |
| `/topology`, `/nodes`, `/api/schema_routing`, enable/disable nodes | `heliosproxy-topology` |
| `/health*`, `/metrics/prometheus`, `/api/stats`, `/capabilities`, `/runtime`, `/api/rate_limit`, `/api/circuit`, `/api/analytics/*`, `[observability]` traces | `heliosproxy-health` |
| Chaos: `force_unhealthy`, `restore`, `reset`, watch failover | `heliosproxy-chaos` |
| Switchover hold gate (`/api/switchover`), failover semantics, `[auto_promote]` | `heliosproxy-switchover` |
| Replay journal window onto staging (`POST /api/replay`) | `heliosproxy-time-travel` |
| Dual-execute + diff (`POST /api/shadow`), PG-upgrade validation | `heliosproxy-shadow-execute` |
| `GET /anomalies`: SQL-injection / auth-burst / rate-spike / novel-query | `heliosproxy-anomaly` |
| `helios-plugin keygen/pack/sign/inspect/verify`, OCI artefacts, Ed25519 sigs | `heliosproxy-plugin-pack` |
| Loading a `.tar.gz` / `.wasm` plugin, hot-reload, `trust_root`, `/plugins` | `heliosproxy-plugin-load` |
| `/admin/kv/<plugin>/<key>`: per-plugin runtime config | `heliosproxy-plugin-kv` |
| First-party plugins (cost-governor / ai-classifier / token-budget / llm-guardrail / pgvector-router / column-mask / audit-chain / residency-router) | `heliosproxy-plugin-catalog` |
| Edge mode, `/api/edge/{register,subscribe,invalidate}`, last-write-wins TTL | `heliosproxy-edge` |
| Bringing up a runnable Docker demo | `heliosproxy-demo-up` |
| `demo.sh down`, port-conflict, volume cleanup | `heliosproxy-demo-down` |
| Cutting a release: bump → tag → push → workflow | `heliosproxy-release` |
| K8s operator + CRD, Terraform provider, Pulumi provider | `heliosproxy-iac` |

## Sanity-check the install (one-liners)

```bash
heliosdb-proxy --version
# heliosdb-proxy 3.5.0

heliosdb-proxy check -c proxy.toml --strict
# heliosdb-proxy check: OK (proxy.toml, strict)
```

```bash
curl -s http://127.0.0.1:9090/health
# {"status":"ok","ignored_config_keys":0}

curl -s http://127.0.0.1:9090/topology | jq .
# {"currentPrimary":"pg-primary:5432","healthyNodes":2,"unhealthyNodes":0,...}
```

If `--version` fails: see `heliosproxy-install`.
If `/health` returns nothing: see `heliosproxy-start`.
If `/topology` shows `currentPrimary: null`: see `heliosproxy-topology`
and `heliosproxy-switchover`.

## Map of operational verbs

See [`_index/verb-map.md`](../_index/verb-map.md) for a full
verb → skill table. See [`_index/feature-matrix.md`](../_index/feature-matrix.md)
for which Cargo feature flags unlock which subsystems.

## When in doubt

Runnable Docker Compose scenarios live under `demos/` (including
`demos/chaos-failover/`, `demos/lag-aware-routing/`, `demos/bank-ledger/`,
and the 22 focused demos under `demos/v0.4.0/`):

```bash
cd demos/v0.4.0/10-admin-rest && ./demo.sh        # curl tour of admin endpoints
cd demos/v0.4.0/01-anomaly-detection && ./demo.sh # SQL injection + auth burst detection
cd demos/v0.4.0/02-edge-proxy && ./demo.sh        # home + edge proxy with cache coherence
```

See `heliosproxy-demo-up` for the full demo index.

## See also

- `heliosproxy-install` — start here on a fresh machine
- `heliosproxy-start` — start here on a running build
- [`README.md`](../../../README.md) — repo-level overview
- [`CHANGELOG.md`](../../../CHANGELOG.md) — release notes
- [`docs/`](../../../docs/) — configuration and admin API guides
