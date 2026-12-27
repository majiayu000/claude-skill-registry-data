---
name: heliosproxy-chaos
description: Inject controlled faults via `POST /api/chaos`. Force a node unhealthy, restore it, or reset all overrides at once. Use when the user says "chaos drill", "force the primary down", "fault injection", "test failover", "restore the node", or wants to validate the failover path.
allowed-tools: Bash(curl *), Read
related: [heliosproxy-overview, heliosproxy-topology, heliosproxy-switchover]
---

# Chaos: Controlled Fault Injection

The chaos engine is built into the admin server (no Cargo feature flag
required). It overrides the proxy's view of node health independently of
the real backend so you can test read rerouting, circuit-breaker behavior,
Transaction Replay, and failover drills safely.

## When to use

- Validating read-replica failover and session recovery before production
- Running an HA game-day drill
- Reproducing an incident locally by forcing a specific backend unhealthy
- Stress-testing client retry and switchover hold behavior

🟠 Mutating — flips routing eligibility immediately.

## Surfaces

| Surface | Effect |
|---|---|
| `POST /api/chaos {"action": "force_unhealthy", "target_node": "host:port"}` | Mark node unhealthy immediately regardless of real probes |
| `POST /api/chaos {"action": "restore", "target_node": "host:port"}` | Clear that node's chaos override |
| `POST /api/chaos {"action": "reset"}` | Clear all active chaos overrides |
| `GET /api/chaos` | List active chaos overrides |

## Recipes

### Recipe 1: Force a node unhealthy and observe `/topology`

```bash
# 1. Confirm starting state
curl -s http://127.0.0.1:9090/topology | jq '{currentPrimary, healthyNodes}'

# 2. Inject fault on a replica (or primary in an HA cluster)
curl -s -X POST http://127.0.0.1:9090/api/chaos \
  -H 'Content-Type: application/json' \
  -d '{"action":"force_unhealthy","target_node":"pg-replica-1:5432"}'

# 3. Inspect active overrides and topology
curl -s http://127.0.0.1:9090/api/chaos | jq .
curl -s http://127.0.0.1:9090/topology | jq '{currentPrimary, healthyNodes, unhealthyNodes}'

# 4. Restore when done
curl -s -X POST http://127.0.0.1:9090/api/chaos \
  -H 'Content-Type: application/json' \
  -d '{"action":"restore","target_node":"pg-replica-1:5432"}'
```

### Recipe 2: Reset all chaos overrides

```bash
curl -s -X POST http://127.0.0.1:9090/api/chaos \
  -H 'Content-Type: application/json' \
  -d '{"action":"reset"}'
```

Idempotent — always run at the end of a test or drill.

### Recipe 3: Combined write-hold + failover drill

```bash
# Hold incoming writes briefly during a planned primary cutover
curl -s -X POST http://127.0.0.1:9090/api/switchover \
  -H 'Content-Type: application/json' \
  -d '{"action":"hold"}'

# Perform external promotion (e.g. Patroni switchover) or chaos drill, then release:
curl -s -X POST http://127.0.0.1:9090/api/switchover \
  -H 'Content-Type: application/json' \
  -d '{"action":"release"}'
```

See `heliosproxy-switchover` for `[switchover]`, `[topology]`, and
`[auto_promote]` details.

## Pitfalls

- **`force_unhealthy` does not promote a PostgreSQL standby by itself.**
  Database promotion is performed either by an external HA manager
  (tracked via `[topology] provider = "postgres" | "patroni"`) or by the
  opt-in single-proxy `[auto_promote]` section when the real primary is
  down.
- **Chaos overrides live in memory only** — restarting `heliosdb-proxy`
  clears them.
- **`target_node` must match `host:port` as shown in `GET /topology`.**
- **Authentication**: like every non-probe admin route, `/api/chaos`
  requires `Authorization: Bearer <admin_token>` whenever `admin_token` is
  configured (and non-loopback `admin_address` refuses to start without a
  token unless `admin_allow_insecure = true`).

## See also

- `heliosproxy-topology` — observe node state and cordoning (`/nodes/{addr}/disable`)
- `heliosproxy-switchover` — `[switchover]` hold gate and primary promotion
- `heliosproxy-time-travel` — replay committed journal windows (`/api/replay`)
- Code: [`src/admin.rs`](../../../src/admin.rs), [`src/server/mod.rs`](../../../src/server/mod.rs)
