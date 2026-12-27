---
name: heliosproxy-topology
description: Inspect cluster topology, node health/LSN lag, node cordoning (`enable`/`disable`), and `[schema_routing]` catalog discovery (`/api/schema_routing`). Use when the user says "what's the primary", "topology", "/topology", "which nodes are up", "disable that replica", "schema routing", or "currentPrimary is null".
allowed-tools: Bash(curl *), Read
related: [heliosproxy-overview, heliosproxy-health, heliosproxy-switchover, heliosproxy-chaos]
---

# Topology, Node Controls & Schema Routing

The proxy tracks live health, latency, replication lag / WAL LSNs, and
operator overrides for every configured `[[nodes]]` backend, and exposes
live catalog-discovered table classifications when `[schema_routing]` is
enabled.

## When to use

- Checking `currentPrimary` and `lastFailoverAt`
- Inspecting per-node health, latency, and replication lag
- Cordoning (`disable`) or restoring (`enable`) a backend without restarting
- Inspecting or refreshing `[schema_routing]` table classifications and OLAP/vector routing decisions

🔵 Read for `GET /topology`, `/nodes*`, `/config`, `/api/schema_routing*`
🟠 Mutating for `POST /nodes/{addr}/{enable,disable}` and `POST /api/schema_routing/refresh`

## Surfaces

| Endpoint | Returns / Effect |
|---|---|
| `GET /topology` | `{currentPrimary, healthyNodes, unhealthyNodes, totalNodes, lastFailoverAt, nodes:[…]}` |
| `GET /nodes` / `GET /nodes/{addr}` | Per-node health, latency, replication lag, and active override |
| `POST /nodes/{addr}/disable` | Hold node out of routing immediately (existing sessions finish naturally) |
| `POST /nodes/{addr}/enable` | Clear disable/chaos override and restore routing eligibility |
| `GET /config` | Redacted live config snapshot (includes `ignored_config_keys`) |
| `GET /api/schema_routing` (or `/tables`) | Discovered & configured table registry (`oltp`/`olap`/`htap`/`vector`/`mixed`, row estimates, vector columns) |
| `POST /api/schema_routing/analyze` | Classify `{"sql": "..."}` and preview its workload / target |
| `POST /api/schema_routing/refresh` | Trigger an immediate background catalog discovery pass |
| `GET /api/sharding/{status,skew,advisor}` | Inspect shard map, 16,384-slot skew histogram, and shard-key recommendations |
| `POST /api/sharding/{map,what_if}` | Push shard map updates / drive slot-range handovers, or simulate candidate layouts |
| `GET /api/fleet/status`, `GET /api/promotion/{candidates,history}` | Inspect fleet peers, quorum terms, promotion candidates, and failover history |

## Recipes

### Recipe 1: One-shot topology view

```bash
curl -s http://127.0.0.1:9090/topology | jq .
```

```json
{
  "currentPrimary": "pg-primary:5432",
  "healthyNodes": 2,
  "unhealthyNodes": 0,
  "totalNodes": 2,
  "lastFailoverAt": null,
  "nodes": [
    {"address":"pg-primary:5432","role":"primary","healthy":true,"replication_lag_bytes":null,"latency_ms":1.2},
    {"address":"pg-replica-1:5432","role":"standby","healthy":true,"replication_lag_bytes":4096,"latency_ms":1.4}
  ]
}
```

### Recipe 2: Cordon and restore a replica

```bash
curl -s -X POST http://127.0.0.1:9090/nodes/pg-replica-2:5432/disable
# {"status":"disabled"}

# After maintenance:
curl -s -X POST http://127.0.0.1:9090/nodes/pg-replica-2:5432/enable
# {"status":"enabled"}
```

### Recipe 3: Inspect & refresh `[schema_routing]` catalog discovery

Tag dedicated OLAP or pgvector replicas in `proxy.toml` (`tags = ["analytics", "vector"]`),
then inspect discovered table classes or test SQL classification:

```bash
curl -s http://127.0.0.1:9090/api/schema_routing | jq .

curl -s -X POST http://127.0.0.1:9090/api/schema_routing/analyze \
  -H 'Content-Type: application/json' \
  -d '{"sql":"SELECT category, sum(amount) FROM events GROUP BY category"}' | jq .

curl -s -X POST http://127.0.0.1:9090/api/schema_routing/refresh | jq .
```

### Recipe 4: Dump the redacted live config

```bash
curl -s http://127.0.0.1:9090/config | jq .
```

Passwords, tokens, TLS private keys, and HMAC secrets are redacted. Check
`ignored_config_keys` to verify `proxy.toml` had zero unknown keys.

## Pitfalls

- **`currentPrimary: null` under `[topology] provider = "postgres"`, `"patroni"` or `"heliosdb"`**
  means no node currently holds a valid primary observation within
  `lease_timeout_secs` — the proxy fails closed rather than guessing a
  stale primary. See `heliosproxy-switchover`.
- **`replication_lag_bytes: null` on standbys** — configure `[health] user`
  (and `password` / `database`) so health probes can query WAL replay LSNs.
- **Disabling the only writable primary** halts writes immediately until
  re-enabled or another node becomes primary.

## See also

- `heliosproxy-health` — `/health*`, `/metrics/prometheus`, `/api/stats`
- `heliosproxy-chaos` — controlled fault injection
- `heliosproxy-switchover` — switchover hold gate and failover behavior
- Code: [`src/admin.rs`](../../../src/admin.rs), [`src/schema_routing/`](../../../src/schema_routing/), [`src/primary_tracker.rs`](../../../src/primary_tracker.rs)
