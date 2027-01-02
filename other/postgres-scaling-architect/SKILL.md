---
name: postgres-scaling-architect
version: 1.1.1
description: "PostgreSQL scaling playbook from thousands to millions of TPS (Go/pgx examples): tier decision matrix, PgBouncer transaction-mode pooling, Tier 2 decoupling (caches, read replicas, 202 async writes, CDC analytics offload, partitioning), and Tier 3 horizontal sharding (app hashing, Citus/PgDog, workload isolation, load shedding). Use when a single primary nears its write ceiling or before adding replicas, queues or shards."
---

# PostgreSQL Scaling - Thousands to Millions of TPS

How to scale a Postgres service (Go/`pgx` examples) one tier at a time. Each tier is an architectural shift, not a config tweak. Do not move up a tier until the current one is measured at its ceiling. Pinned/baseline dependencies live in [STACK.md](STACK.md); schema, query design, and engine-level write-path tuning live in [sql-architect](../sql-architect/SKILL.md) ([POSTGRES.md](../sql-architect/POSTGRES.md)); Go `pgx` pool/batch snippets live in [go-architect DB_AND_HTTP.md](../../languages/go-architect/DB_AND_HTTP.md); general backend order in [backend-performance-architect](../../quality/backend-performance-architect/SKILL.md); event decoupling in [event-driven-architect](../../messaging/event-driven-architect/SKILL.md).

## 1. Decide your tier

| Tier | Sustained write TPS | Move |
|---|---|---|
| 1: single primary | ~1,000-2,000 on standard SSD (up to ~20,000-26,000 on high-end local NVMe) | tune Go + Postgres; squeeze before adding parts |
| 2: offload and decouple | ~10,000-100,000+ | cache and replicas for reads, async queue for writes, analytics out, partition tables |
| 3: shard and isolate | millions | shard writes across N primaries, isolate work by cluster, shed load in Go |

These are orders of magnitude, not benchmarks; measure your own fsync latency, write amplification and CPU. A single Postgres writer cannot promise millions of durable writes per second: at Tier 3 distribute the load.

## 2. Tier 1 - optimize Go + one primary

- **Go/pgx batching & pool bounds:** use `pgx` directly (no ORM) on hot write paths with `CopyFrom`/`UNNEST`/`pgx.Batch` and explicit pool bounds; see [go-architect DB_AND_HTTP.md](../../languages/go-architect/DB_AND_HTTP.md#3-database-pools-pgx-batching--pooler-rules).
- **PgBouncer in transaction mode:** size `default_pool_size` per DB/user for Postgres (not Go goroutines; each idle backend costs 1.5-14.5 MB RAM). Choose one prepared-statement strategy (PgBouncer `max_prepared_statements > 0` or pgx `DefaultQueryExecMode = pgx.QueryExecModeExec`), and keep session state out.
- **Engine tuning & server guardrails:** drop unused indexes (`idx_scan = 0`), tune `fillfactor` 70-85 for HOT, `wal_compression = lz4|zstd`, `max_wal_size`/`checkpoint_timeout`, local NVMe for WAL fsync latency (4-5x over network block storage; never disable `fsync`/`full_page_writes`), and DB/role defaults for `idle_in_transaction_session_timeout`, `statement_timeout`, and `lock_timeout`. Full details: [sql-architect POSTGRES.md](../sql-architect/POSTGRES.md#write-path-and-tuning).
- **Measure before Tier 2.** Per-write latency, `pg_stat_statements`, wait events (`pg_stat_activity.wait_event`), checkpoint stats, pool saturation, `EXPLAIN (ANALYZE, BUFFERS)`. If the primary is not saturated, adding parts only adds failure modes.

## 3. Tier 2 - offload and decouple

- **Cache hot reads** in-process (bounded LRU + TTL) and shared (Valkey/Redis). Coalesce misses with `singleflight`, jitter TTLs, cache negatives briefly, version keys or delete on write. Never cache an authorization decision without revocation.
- **Read replicas for read-heavy paths.** Route with a distinct read handle, never silently; track replication lag and fall back to the primary past the staleness budget. Never send read-after-write flows to a replica. Protect replicas from analytics workloads.
- **Decouple writes.** If the client does not need immediate read-after-write consistency, write a row + outbox event in the same transaction, return `202 Accepted`, and let a worker consume and bulk-insert (`COPY`/`UNNEST`) in batches. For telemetry and logs, staging in UNLOGGED tables and promoting in batches can exceed 100,000 rows/sec when the upstream can replay. The broker (NATS JetStream, Kafka, Redis Streams) absorbs bursts; the worker owns the batch size.
- **Evict analytics from the OLTP primary.** Reporting scans evict the OS page cache and hold snapshots that block VACUUM. Stream changes via CDC (Debezium) to a columnar store (ClickHouse) or a dedicated analytics replica.
- **Partition large tables.** Native declarative partitioning by time or tenant keeps active indexes in RAM and prevents VACUUM from falling behind. Retention is `DROP TABLE` on old partitions, not bulk `DELETE`. Queries must filter on the partition key. `pg_partman` automates maintenance; TimescaleDB hypertables are the time-series alternative.
- **Use `SKIP LOCKED` queues** for background workers sharing a table, and keep worker pools bounded with `errgroup.SetLimit` or semaphores.

## 4. Tier 3 - horizontal sharding and isolation

| Strategy | How it works | Trade-offs |
|---|---|---|
| Application-level sharding | Go hashes a shard key (`tenant_id`, `user_id`) and routes to one of N independent Postgres primaries | Maximum control and linear write scaling; cross-shard joins and distributed transactions become hard; shard key is expensive to change |
| Sharding proxy or extension | Citus or a router such as PgDog distributes queries across dozens of Postgres shards | Less routing code in Go; still needs a clean shard key and schema design; the proxy is another component to operate |
| Workload isolation | Split monolith tables into separate Postgres clusters by domain/service | Easier than full sharding; a spike in one feature cannot starve another; does not fix a single hot table that outgrows one node |
| Load shedding in Go | Strict context timeouts, circuit breakers and per-endpoint rate limits in middleware | Essential to stop retry storms from taking down the DB; rejects work instead of scaling it |

- **Choose the shard key first.** It decides routing, colocation and future joins. Pick the highest-volume natural partition (tenant, account, user) so most queries touch one shard; avoid cross-shard transactions and global unique sequences; use UUID v7 or per-shard sequences.
- **Keep cross-shard operations asynchronous.** Fan-out reads, scatter-gather queries and cross-shard consistency belong behind a queue or a read model, not a distributed transaction. Rebalance is a data migration, not a config change.
- **Isolate by domain before sharding.** Workload isolation buys most of the blast-radius win at a fraction of the complexity; do it when one domain's load threatens another.
- **Load shedding is part of the architecture.** Cap concurrent DB operations, set per-endpoint rate limits and circuit breakers, and shed low-priority work (analytics, prefetch, exports) before the core path fails. Protect against retry storms with budgets and jitter.

## 5. Anti-patterns

- Sharding, adding replicas or adding a queue before a single-node measurement says so.
- Batching in the app but committing per row, or looping single `INSERT` in a worker.
- Treating `MaxConns` as the database connection budget when a transaction-mode pooler is in front.
- Sending analytics or read-after-write traffic to a replica.
- Using `OFFSET` pagination or unbounded scans on a table you then shard.
- Session-scoped state (`SET`, `pg_advisory_lock`, `LISTEN`, temp tables) behind transaction-mode PgBouncer.

## 6. Cross-skill ties

- [sql-architect](../sql-architect/SKILL.md) and [POSTGRES.md](../sql-architect/POSTGRES.md) - schema, indexing, write amplification, server guardrails.
- [backend-performance-architect](../../quality/backend-performance-architect/SKILL.md) - impact ladder, caching and tail-latency controls.
- [go-architect DB_AND_HTTP.md](../../languages/go-architect/DB_AND_HTTP.md) - pgx batching, pool bounds, pooler config.
- [event-driven-architect](../../messaging/event-driven-architect/SKILL.md) - outbox, idempotency, partitioning, DLQ.
- [observability-architect](../../infra/observability-architect/SKILL.md) - pool, replication lag and wait-event signals.
