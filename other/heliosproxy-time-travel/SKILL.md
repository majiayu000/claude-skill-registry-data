---
name: heliosproxy-time-travel
description: Replay a window of the transaction journal onto a target backend via `POST /api/replay`. Validate failover, hydrate staging from prod, debug "what happened yesterday at 14:32". Use when the user says "replay", "time-travel", "/api/replay", "hydrate staging", "rerun the last hour against staging".
allowed-tools: Bash(curl *), Bash(date *), Bash(jq *)
related: [heliosproxy-overview, heliosproxy-shadow-execute, heliosproxy-switchover, heliosproxy-config]
---

# Time-Travel Replay

Replay any retained window of the proxy's transaction journal against a
target backend. Use it to hydrate a staging database, reproduce an
incident window, or validate a PostgreSQL upgrade candidate.

Ships in the default build (no extra Cargo feature flag required).
Journaling is active whenever top-level `tr_enabled = true` (the default);
memory caps and optional durable segment storage (`dir`) are configured
under `[journal]` in `proxy.toml`.

## When to use

- Hydrating a staging or branch database with a captured write window
- Reproducing what landed between two RFC 3339 timestamps
- Validating a new database version end-to-end against real write traffic

🟠 Mutating against the **target** — run against staging / scratch databases, not the live primary.

## Surfaces

| Endpoint | Purpose |
|---|---|
| `POST /api/replay` | Replay `[from, to]` committed journal entries onto `target_host:target_port` |

## Request shape

```json
{
  "from":            "2026-05-01T13:00:00Z",
  "to":              "2026-05-01T14:00:00Z",
  "target_host":     "staging-pg.internal",
  "target_port":     5432,
  "target_user":     "postgres",
  "target_password": "...",
  "target_database": "demo"
}
```

## Recipes

### Recipe 1: Configure `[journal]` retention & optional disk durability

```toml
tr_enabled = true

[journal]
max_active_transactions    = 50000
max_committed_transactions = 50000
max_committed_bytes        = 268435456
dir                        = "/var/lib/heliosproxy/journal"
segment_bytes              = 67108864
retain_bytes               = 1073741824
fsync                      = "interval"
fsync_interval_ms          = 100
```

### Recipe 2: Replay the last hour onto staging

```bash
curl -s -X POST http://127.0.0.1:9090/api/replay \
  -H 'Content-Type: application/json' \
  -d "{
    \"from\":            \"$(date -u -d '1 hour ago' +%FT%TZ)\",
    \"to\":              \"$(date -u +%FT%TZ)\",
    \"target_host\":     \"staging-pg.internal\",
    \"target_port\":     5432,
    \"target_user\":     \"postgres\",
    \"target_password\": \"$STAGING_PG_PASS\",
    \"target_database\": \"demo\"
  }" | jq .
```

### Recipe 3: Replay a precisely bounded incident window

```bash
curl -s -X POST http://127.0.0.1:9090/api/replay \
  -H 'Content-Type: application/json' \
  -d '{
    "from":            "2026-05-01T14:32:00Z",
    "to":              "2026-05-01T14:34:00Z",
    "target_host":     "scratch-pg.internal",
    "target_port":     5432,
    "target_user":     "postgres",
    "target_password": "scratch",
    "target_database": "reproduce_incident"
  }' | jq .
```

## Pitfalls

- **Replay is not idempotent** — running the same window twice applies
  each `INSERT` / `UPDATE` / `DELETE` twice. Restore the target snapshot
  before retrying a partial run.
- **Target schema at `from` must match the source** — restore a base
  backup / `pg_dump` corresponding to `from` first.
- **Retention bounds** — without `[journal] dir`, committed transactions
  live in memory up to `max_committed_transactions` and
  `max_committed_bytes` and clear on restart. Set `[journal] dir` to
  persist CRC-checked segments across restarts.
- **The window can have gaps** — the memory caps push out old
  transactions, and when `[journal] writer_queue` is full or the disk
  write fails, records are lost (`coverage.dropped_transactions` counts
  them since the proxy started). `"mode": "committed_history"` refuses a
  window that needs transactions which are no longer in memory, and names
  the commit sequence to set `after_commit_seq` to. The default mode
  (`time_window`) replays what is there and does not check. Compare the
  target with the source before you rely on it.
- **One target for every database** — the replay sends the statements of
  all databases and users that the proxy served to the one
  `target_database`, and without the `SET` statements of their sessions
  (`SET search_path`, for example).
- **503 on `/api/replay`** means `tr_enabled = false` in `proxy.toml`
  (not a missing Cargo feature).

## See also

- `heliosproxy-shadow-execute` — dual-execute + result diff (`POST /api/shadow`)
- `heliosproxy-switchover` — failover & hold-gate behavior
- `heliosproxy-config` — `[journal]` and `tr_enabled` configuration
- Code: [`src/admin.rs`](../../../src/admin.rs), [`src/replay_sql.rs`](../../../src/replay_sql.rs), [`src/transaction_journal.rs`](../../../src/transaction_journal.rs), [`src/journal_store.rs`](../../../src/journal_store.rs)
