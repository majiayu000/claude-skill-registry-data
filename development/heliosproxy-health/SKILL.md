---
name: heliosproxy-health
description: Liveness, readiness, capabilities, Prometheus metrics, `/api/stats`, rate limits, circuit breakers, and query analytics (`/slow`, `/patterns`, `/intents`). Use when the user says "is the proxy up", "Prometheus", "metrics", "what to alert on", "slow queries", "N+1", "circuit breaker", "rate limit", or wires up health probes.
allowed-tools: Bash(curl *), Read
related: [heliosproxy-overview, heliosproxy-topology, heliosproxy-shutdown, heliosproxy-config]
---

# Health, Metrics, Policies & Analytics

Every observability and policy-inspection endpoint on the admin HTTP
listener (default `127.0.0.1:9090`). Probe routes (`/health*`, `/livez`,
`/readyz`) are exempt from `admin_token`; all other routes require
`Authorization: Bearer <admin_token>` when `admin_token` is configured.

## When to use

- Kubernetes / Docker liveness & readiness probes
- Prometheus scraping (`/metrics/prometheus` — always compiled in, no extra feature flag required)
- Polling unified structured telemetry (`GET /api/stats`, schema version 1)
- Inspecting rate-limit buckets, per-node circuit breakers, cache heatmaps, slow queries, N+1 patterns, and workload intents

🔵 Read-only (except `POST /api/circuit` operator overrides and `POST /api/mcp/cache/clear`)

## Endpoint cheatsheet

| Endpoint | Code | Purpose |
|---|---|---|
| `GET /health` (alias `/healthz`) | 200 | `{"status":"ok","ignored_config_keys":N}` |
| `GET /health/live` (alias `/livez`) | 200 | `{"alive":true}` |
| `GET /health/ready` (alias `/readyz`) | 200/503 | `200` when the current primary is known and healthy and the proxy is not draining; `503` otherwise. Healthy standbys alone do not make it ready |
| `GET /version` | 200 | `{"version":"3.5.0","build_time":"3.5.0"}` |
| `GET /capabilities` (alias `/api/capabilities`) | 200 | Per-subsystem `{name, compiled, enabled, wired, note}` + `strict_config` |
| `GET /metrics` | 200 | JSON counters, latency histograms, auth/cache/pool/switchover/batch summaries |
| `GET /metrics/prometheus` | 200 | Raw `text/plain; version=0.0.4` Prometheus exposition (`?format=json` wraps in `{"text":"..."}`) |
| `GET /api/stats` | 200 | Versioned single-document snapshot (`schema_version: 1`, 15 sections) |
| `GET /sessions` / `GET /pools` | 200 | Active client session count / per-node pool stats |
| `GET /runtime` (alias `/api/runtime`) | 200 | Runtime mode, worker threads, pinned CPUs and connections per worker (`[runtime]`, since 3.5.0) |
| `GET /api/rate_limit` (`?key=tenant:acme`) | 200/503 | Rate-limiter summary or single-bucket snapshot (`rate-limiting`) |
| `GET /api/circuit` / `POST /api/circuit` | 200/503 | Per-node circuit state, adaptive threshold stats, and `open`/`close`/`reset` actions (`circuit-breaker`) |
| `GET /api/analytics` (`?order_by=...&limit=...`) | 200/503 | Top fingerprinted queries (`query-analytics`) |
| `GET /api/analytics/slow`, `/patterns`, `/intents` | 200/503 | Slow-query log, N+1 & burst alerts, and OLTP/OLAP/Reporting/Batch intent breakdown |
| `GET /api/cache/heatmap` | 200/503 | Per-table cache hit/invalidation heatmap + tuning recommendations (`query-cache`) |

## Recipes

### Recipe 1: Kubernetes liveness + readiness probes

```yaml
livenessProbe:
  httpGet:
    path: /livez
    port: 9090
  initialDelaySeconds: 5
  periodSeconds: 10
readinessProbe:
  httpGet:
    path: /readyz
    port: 9090
  initialDelaySeconds: 5
  periodSeconds: 5
```

Never point `livenessProbe` at `/readyz` — during graceful drain `/readyz`
returns `503` while in-flight transactions finish cleanly.

### Recipe 2: Prometheus scrape (`heliosdb_proxy_*` prefix)

```yaml
# prometheus.yml
scrape_configs:
  - job_name: heliosproxy
    static_configs:
      - targets: ['proxy:9090']
    metrics_path: /metrics/prometheus
    scrape_interval: 15s
```

`/metrics/prometheus` serves standard `text/plain; version=0.0.4; charset=utf-8`
out of the box in every build (pass `?format=json` if a caller wants
`{"text": "..."}`):

```text
# HELP heliosdb_proxy_connections_total Total connections accepted
# TYPE heliosdb_proxy_connections_total counter
heliosdb_proxy_connections_total 17234
# HELP heliosdb_proxy_queries_total Total queries processed
# TYPE heliosdb_proxy_queries_total counter
heliosdb_proxy_queries_total 982041
# HELP heliosdb_proxy_failovers_total Total failovers
# TYPE heliosdb_proxy_failovers_total counter
heliosdb_proxy_failovers_total 0
```

### Recipe 3: Inspect capabilities and unified `/api/stats`

```bash
curl -s http://127.0.0.1:9090/capabilities | jq .
curl -s http://127.0.0.1:9090/api/stats | jq '{
  schema_version,
  nodes: .nodes.data.count,
  switchover: .switchover,
  circuit_breaker: .circuit_breaker,
  rate_limit: .rate_limit
}'
```

### Recipe 4: Inspect rate limits, circuit breakers, and query analytics

```bash
# Rate-limiter summary and a specific tenant bucket
curl -s http://127.0.0.1:9090/api/rate_limit | jq .
curl -s "http://127.0.0.1:9090/api/rate_limit?key=tenant:acme" | jq .

# Per-node circuit breakers + force-reset a tripped node
curl -s http://127.0.0.1:9090/api/circuit | jq .
curl -s -X POST http://127.0.0.1:9090/api/circuit \
  -H 'Content-Type: application/json' \
  -d '{"node":"replica-1","action":"reset"}' | jq .

# Top p99 queries, slow log, N+1 patterns, and workload intents
curl -s "http://127.0.0.1:9090/api/analytics?order_by=p99&limit=20" | jq .
curl -s "http://127.0.0.1:9090/api/analytics/slow?limit=20" | jq .
curl -s "http://127.0.0.1:9090/api/analytics/patterns" | jq .
curl -s "http://127.0.0.1:9090/api/analytics/intents" | jq .
```

### Recipe 5: Failover, replay and cache wait times (since 3.5.0)

These histograms are on `/metrics/prometheus` and do not need the
`observability` feature (the last one needs `[cache] enabled = true`):

| Series | Measures |
|---|---|
| `heliosdb_proxy_failover_duration_seconds` | From a backend fault on a live session until its recovery ended, successful or not |
| `heliosdb_proxy_replay_queue_wait_seconds` | How long a transaction replay waited for a permit (`[limits] max_concurrent_replays_per_node`) |
| `heliosdb_proxy_cache_single_flight_wait_seconds` | How long a read waited for another read that was fetching the same cache entry (`[cache] single_flight`) |

```promql
histogram_quantile(0.95, sum by (le) (rate(heliosdb_proxy_failover_duration_seconds_bucket[1h])))
```

### Recipe 6: Traces of gateway requests (OpenTelemetry, since 3.5.0)

Needs the `observability` feature, which the prebuilt binaries and images have:

```toml
[observability]
enabled       = true
otlp_endpoint = "http://otel-collector:4318/v1/traces"   # the full URL
sample_ratio  = 0.1
```

One span per request to the HTTP SQL, GraphQL and MCP gateways, sent as OTLP
over HTTP with JSON. PostgreSQL-wire traffic is not traced. The section is
read at startup only. To see whether the export works:

```bash
curl -s http://127.0.0.1:9090/metrics/prometheus | grep heliosdb_proxy_otlp_
```

### Recipe 7: Recommended alert signals

| Symptom | Signal | Severity |
|---|---|---|
| `/readyz` returns `503` outside planned drain | Readiness probe | critical |
| `heliosdb_proxy_failovers_total` increases | `increase(heliosdb_proxy_failovers_total[5m]) > 0` | high |
| Node circuit breaker open | `heliosdb_proxy_circuit_state > 0` | high |
| Unknown config keys ignored at startup | `/health` `ignored_config_keys > 0` | warning |
| Rate-limit refusals spiking | `rate(heliosdb_proxy_rate_limit_decisions_total{decision="refused"}[5m]) > 0` | warning |
| Trace spans are lost | `increase(heliosdb_proxy_otlp_dropped_spans_total[15m]) > 0` | warning |

## Pitfalls

- **All Prometheus series use the `heliosdb_proxy_` prefix** (not `heliosproxy_`).
- **No `observability` feature is needed for Prometheus** — `/metrics` and `/metrics/prometheus` are always served by the admin listener. The feature adds traces and their `heliosdb_proxy_otlp_*` series.
- **`[observability] enabled = true` without `otlp_endpoint` exports nothing** — the proxy starts and logs a warning.
- **Query text privacy**: `GET /api/analytics/slow` emits normalized SQL fingerprints unless `[analytics] expose_query_text = true` is explicitly configured.
- **503 on a subsystem endpoint** — check `GET /capabilities` to see whether the subsystem is uncompiled (`compiled: false`) or disabled in `proxy.toml` (`enabled: false`).

## See also

- `heliosproxy-topology` — node-level health and schema-routing inspection
- `heliosproxy-shutdown` — `/readyz` behavior during drain
- `heliosproxy-anomaly` — `/anomalies` security & rate-spike feed
- Docs: [`docs/admin-api.md`](../../../docs/admin-api.md)
- Code: [`src/admin.rs`](../../../src/admin.rs), [`src/admin/policies.rs`](../../../src/admin/policies.rs), [`src/admin/stats.rs`](../../../src/admin/stats.rs)
