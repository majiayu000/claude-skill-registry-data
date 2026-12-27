---
name: heliosproxy-switchover
description: Planned switchover hold gate (`[switchover]`, `GET/POST /api/switchover`), primary tracking (`[topology]`), opt-in single-proxy promotion (`[auto_promote]`, `GET /api/promotion`), and Transaction Replay across failover. Use when the user says "failover", "switchover", "/api/switchover", "hold writes", "promote", or "currentPrimary stuck null".
allowed-tools: Bash(curl *), Bash(grep *), Read
related: [heliosproxy-overview, heliosproxy-chaos, heliosproxy-topology, heliosproxy-time-travel, heliosproxy-config]
---

# Switchover & Failover

HeliosProxy coordinates planned cutovers and unplanned failovers through
four daemon subsystems:

1. **Switchover Hold Gate (`[switchover]`, `GET/POST /api/switchover`)**:
   pauses incoming writes (and optionally autocommit reads when
   `hold_reads = true`) up to `max_hold_ms` (default `5000` ms) and
   `max_held_requests` (default `10000`), releasing held sessions with
   `0..=release_jitter_ms` anti-stampede jitter. A hold ends by `release`,
   when the tracked write leader moves to another node, when what began it
   is over, or by itself after `max_hold_ms`: the waiting writes then run on
   the write leader of that moment, even if that is still the old primary.
   Also triggered automatically by `POST /api/migration/cutover`
   (`hold_ms`), `[auto_promote]`, or `auto_hold_on_leader_loss = true`.
2. **Authoritative Primary Tracking (`[topology]`)**: `provider = "static"`
   (default) uses configured node roles; `"postgres"` polls
   `SELECT pg_is_in_recovery()` and `"patroni"` polls Patroni's REST API
   (`GET /cluster` + leader lock check), requiring `--features postgres-topology`;
   `"heliosdb"` polls `/ready` of the HeliosDB nodes (`heliosdb-topology`).
3. **Opt-in Single-Proxy Promotion (`[auto_promote]`, `GET /api/promotion`)**:
   off by default (`[ha]` is rejected at startup). When enabled on a
   single proxy with `[topology] provider = "postgres"`, fences the old
   primary (`fence_command`, when set) and promotes the best-ranked standby
   (synchronous ones first, then by `priority`, then by replay LSN) if its
   lag is within `max_lag_bytes`, via `pg_promote`, `command`, or `http`.
4. **Transaction Replay (`tr_enabled = true`, `tr_mode`)**: transparently
   reconnects interrupted sessions within `write_timeout_secs`, restores
   session settings and prepared statements, and replays eligible
   in-flight reads/transactions depending on `tr_mode` (`session` default,
   `select`, `transaction`, or `none`).

🔵 Read-only for `GET /api/switchover`, `GET /api/promotion`, `GET /topology`
🟠 Mutating for `POST /api/switchover`

## Surfaces

| Surface | Effect |
|---|---|
| `GET /api/switchover` | Inspect hold-gate state, held waiter count, and counters |
| `POST /api/switchover {"action": "hold"}` | Pause incoming writes up to `max_hold_ms`. With `[sharding]`, `"scope": {"type": "shard_range", "shard_id": "s2", "start_slot": 0, "end_slot": 4095}` limits it to a slot range; there is no other scope |
| `POST /api/switchover {"action": "release"}` | Release held requests immediately to the current write leader |
| `GET /api/promotion` | Inspect `[auto_promote]` state, attempts, and last promotion outcome |
| `GET /topology` | Observe `currentPrimary` and `lastFailoverAt` |

## Recipes

### Recipe 1: Configure `[switchover]`, `[topology]`, and optional `[auto_promote]`

```toml
tr_enabled         = true
tr_mode            = "session"
write_timeout_secs = 30

[switchover]
max_hold_ms              = 5000
max_held_requests        = 10000
hold_reads               = false
auto_hold_on_leader_loss = true
release_jitter_ms        = 100

[topology]
provider           = "postgres"
poll_interval_secs = 2
lease_timeout_secs = 10
user               = "helios_monitor"
password           = "${TOPOLOGY_PASSWORD:-monitor}"
database           = "postgres"

[auto_promote]
enabled         = false
down_after_secs = 30
max_lag_bytes   = 16777216
method          = "pg_promote"
```

### Recipe 2: Planned switchover with `/api/switchover`

Before you start, set `[switchover] max_hold_ms` (read at startup only) and
`write_timeout_secs` above the time the switchover takes. A request that has
waited `write_timeout_secs` is answered with SQLSTATE `57P03`.

```bash
# 1. Hold incoming writes at the proxy gate
curl -s -X POST http://127.0.0.1:9090/api/switchover \
  -H 'Content-Type: application/json' \
  -d '{"action":"hold"}' | jq .

# 2. Execute planned switchover in Patroni / PostgreSQL (demote old primary, promote standby)
#    Wait until GET /topology reports the new currentPrimary:
curl -s http://127.0.0.1:9090/topology | jq '{currentPrimary, lastFailoverAt}'

# 3. Release held writes onto the new primary
curl -s -X POST http://127.0.0.1:9090/api/switchover \
  -H 'Content-Type: application/json' \
  -d '{"action":"release"}' | jq .
```

### Recipe 3: Inspect switchover gate and auto-promote telemetry

```bash
curl -s http://127.0.0.1:9090/api/switchover | jq .
curl -s http://127.0.0.1:9090/api/promotion | jq .
```

### Recipe 4: Diagnose stuck `currentPrimary: null`

```bash
curl -s http://127.0.0.1:9090/topology | jq '{currentPrimary, nodes: [.nodes[] | {address, role, healthy}]}'
```

1. **`[topology] provider = "static"` and primary unhealthy**: static
   topology never promotes a standby; either restore the primary or use
   `provider = "postgres"` / `"patroni"` (`--features postgres-topology`).
2. **Authoritative topology lease expired**: neither Patroni nor any node
   answered `pg_is_in_recovery() = false` within `lease_timeout_secs`;
   writes fail closed instead of routing to a stale primary.
3. **`[auto_promote]` refused due to lag or missing `[health] user`**:
   check `GET /api/promotion` — unknown lag refuses promotion unless
   `allow_unknown_lag = true`, and lag exceeding `max_lag_bytes` aborts
   to prevent data loss.

## Pitfalls

- **`[ha]` does not exist and is rejected at startup.** Configure
  `[topology]`, `[switchover]`, and (single-proxy only) `[auto_promote]`.
- **Never enable `[auto_promote]` on multiple proxy instances fronting
  the same cluster** — use Patroni (`[topology] provider = "patroni"`)
  for multi-proxy deployments. `[fleet] quorum_promote` does not change
  this: two proxies can both win a majority in one outage.
- **Bounded hold gate**: a hold longer than `max_hold_ms` ends by itself,
  so a forgotten manual hold does not stall writes indefinitely, and a
  switchover that takes longer lets writes reach the old primary again;
  excess concurrent waiters beyond `max_held_requests` fail fast with
  SQLSTATE `53400`.
- **Synchronous standby reads**: configure `[[nodes]] synchronous = true`
  and `[load_balancer] standby_reads = "sync"` when offloaded reads must
  target synchronous replicas only.

## See also

- `heliosproxy-chaos` — controlled fault injection
- `heliosproxy-topology` — `/topology` and `/nodes` inspection
- `heliosproxy-time-travel` — `POST /api/replay` journal replay
- `heliosproxy-config` — `proxy.toml` reference
- Code: [`src/switchover_buffer.rs`](../../../src/switchover_buffer.rs), [`src/server/switchover.rs`](../../../src/server/switchover.rs), [`src/auto_promote.rs`](../../../src/auto_promote.rs), [`src/primary_tracker.rs`](../../../src/primary_tracker.rs)
