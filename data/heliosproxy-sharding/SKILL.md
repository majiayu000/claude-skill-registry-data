---
name: heliosproxy-sharding
description: Coordinator-free 1-hop horizontal sharding (`[sharding]`, `hdb_slot_v1`, `pg_hash`, `SHARD REFERENCE`, 2PC / `auto_1pc_nano`, `SET helios.tenant`, per-shard standby read offload, and `heliosdb-proxy shard` CLI). Use when the user says "shard postgres", "16384 slots", "SHARD REFERENCE", "EXPLAIN SHARD", "two_phase_commit_mode", or "add shard".
allowed-tools: Bash(heliosdb-proxy *), Bash(curl *), Bash(psql *), Read, Grep
related: [heliosproxy-overview, heliosproxy-topology, heliosproxy-config, heliosproxy-health]
---

# Coordinator-Free 1-Hop Horizontal Sharding

Scale write and read throughput horizontally across unmodified PostgreSQL `14–18`, Amazon RDS/Aurora, or HeliosDB-Nano `v5.x` nodes using `16,384` slots — without C extensions or a 2-hop coordinator.

## When to use

- Designing or validating a `[sharding]` topology (`hdb_slot_v1`, `pg_hash`, `list`, `range`, `schema`, `tenant`)
- Bootstrapping configs or auto-discovering keys with `heliosdb-proxy shard`
- Coordinating multi-shard writes (`two_phase_commit_mode = "auto"`), `SHARD REFERENCE` fan-out, and per-shard standby read offload (`[load_balancer] read_write_split = true`)
- Executing slot handover holds around database-driven slot moves

🔵 Read-only for `explain`, `discover`, `what-if`, `GET /api/sharding/*`, and `EXPLAIN SHARD`
🟠 Mutating for `shard apply`, `POST /api/sharding/map`, and handover calls

## Surfaces

| Surface | When to use |
|---|---|
| `heliosdb-proxy shard` CLI | Bootstrap (`init`, `discover`, `wizard`), simulate (`explain`, `what-if`), apply, handover |
| `psql` | `EXPLAIN SHARD <sql>`, `SET helios.shard`, `SET helios.tenant = '<tenant>'`, `EXPLAIN (HELIOS)` |
| Admin REST (`127.0.0.1:9090`) | `GET /api/sharding/{status,skew,advisor}`, `POST /api/sharding/{map,what_if}` |

## Recipes

### Recipe 1: Minimal 2-shard + reference table `proxy.toml`

```toml
listen_address = "127.0.0.1:6432"
admin_address = "127.0.0.1:9090"

[load_balancer]
read_strategy = "least_connections"
read_write_split = true

[health]
check_query = "auto"
user = "postgres"

[sharding]
enabled = true
default_function = "hdb_slot_v1"
keyless_write = "refuse"
two_phase_commit = true
two_phase_commit_mode = "auto"

[[sharding.shards]]
id = "s0"
primary = "127.0.0.1:5432"
replicas = ["127.0.0.1:5434"]
slot_ranges = [[0, 8191]]

[[sharding.shards]]
id = "s1"
primary = "127.0.0.1:5433"
replicas = ["127.0.0.1:5435"]
slot_ranges = [[8192, 16383]]

[[sharding.tables]]
name = "orders"
class = "sharded"
colocation_group = "orders_g"
key_columns = [{ name = "tenant_id" }]

[[sharding.tables]]
name = "currencies"
class = "reference"

[[nodes]]
host = "127.0.0.1"
port = 5432
role = "primary"

[[nodes]]
host = "127.0.0.1"
port = 5434
role = "standby"

[[nodes]]
host = "127.0.0.1"
port = 5433
role = "primary"

[[nodes]]
host = "127.0.0.1"
port = 5435
role = "standby"
```

### Recipe 2: Discover schema and simulate routing

```bash
heliosdb-proxy shard discover --from-db postgres://postgres@127.0.0.1:5432/appdb
heliosdb-proxy shard explain -c proxy.toml --sql "SELECT * FROM orders WHERE tenant_id = 'acme'"
curl -s http://127.0.0.1:9090/api/sharding/status | jq .
curl -s http://127.0.0.1:9090/api/sharding/skew | jq .
```

### Recipe 3: Pin a tenant session or inspect live slot routing in SQL

```sql
SET helios.tenant = 'acme';
SELECT * FROM tenant_events WHERE created_at > now() - interval '1 day';
EXPLAIN SHARD SELECT * FROM orders WHERE tenant_id = 'acme';
```

## Pitfalls

- **`0A000` on `two_phase_commit_mode = "on"` with HeliosDB-Nano:** Keep `two_phase_commit_mode = "auto"` so Nano negotiates atomic-per-shard `auto_1pc_nano`; strict PostgreSQL 2PC (`"on"`) also requires `two_phase_journal_dir` under `check --strict`.
- **PostgreSQL shards with two-phase commit:** Set `two_phase_journal_dir`, one directory per proxy (without it nobody finishes a transaction that a crash interrupts), and `max_prepared_transactions` above 0 on every shard.
- **Wrong shard or wrong result without an error:** Conditions with `OR`, several statements in one query and some aggregates over all shards. See [Limits](../../../docs/sharding.md#limits).
- **Columnless `INSERT INTO t VALUES (...)` / `COPY`:** Specify `columns = [...]` on `[[sharding.tables]]` when schemas lack `CREATE TABLE` DDL capture or shard-0 `LIMIT 0` probing cannot discover column order.
- **Explicit key family (`family`):** Defaults to `"auto"` (since 3.3.2), handling integer literals cleanly alongside text keys on `hdb_slot_v1`/`pg_hash`.

## See also

- `heliosproxy-overview` — pick another domain skill
- `heliosproxy-rls-pooling` — `SET ROLE` and tenant GUC multiplexing
- Reference: [`docs/sharding.md`](../../../docs/sharding.md)
