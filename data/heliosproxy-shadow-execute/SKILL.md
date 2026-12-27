---
name: heliosproxy-shadow-execute
description: Run a query against two backends in parallel and diff the results via `POST /api/shadow`. Validates that a new-version replica or migration target matches the source. Use when the user says "shadow", "/api/shadow", "diff results", "validate migration", or "PG-version upgrade test".
allowed-tools: Bash(curl *), Bash(jq *)
related: [heliosproxy-overview, heliosproxy-time-travel]
---

# Shadow Execute

`POST /api/shadow` runs a SQL statement against a `source` backend and a
`shadow` backend, captures both result sets, and reports whether row
counts and order-independent row hashes match.

Ships in the default build (always available on the admin listener; no
extra Cargo feature flag required).

## When to use

- Validating that a new-PostgreSQL-version replica or HeliosDB target returns identical rows to the current primary
- Testing a `[query_rewrite]` rule or WASM rewrite plugin against direct execution
- Pre-cutover schema-migration canary checks

🟠 Mutating if given a write statement — use `SELECT` queries (or a scratch shadow database) so you do not mutate production state.

## Request & response shapes

```json
{
  "sql":             "SELECT id, email FROM users WHERE id < 100",
  "params":          [],
  "source_host":     "pg-primary",
  "source_port":     5432,
  "source_user":     "postgres",
  "source_password": "...",
  "source_database": "demo",
  "shadow_host":     "pg18-staging",
  "shadow_port":     5432,
  "shadow_user":     "postgres",
  "shadow_password": "...",
  "shadow_database": "demo"
}
```

```json
{
  "both_succeeded":     true,
  "row_count_match":    true,
  "row_hash_match":     true,
  "is_clean":           true,
  "primary_elapsed_us": 2341,
  "shadow_elapsed_us":  2802,
  "primary_error":      null,
  "shadow_error":       null
}
```

## Recipes

### Recipe 1: One-shot shadow comparison

```bash
curl -s -X POST http://127.0.0.1:9090/api/shadow \
  -H 'Content-Type: application/json' \
  -d '{
    "sql":             "SELECT count(*) FROM orders WHERE status = '\''paid'\''",
    "source_host":     "pg-primary",   "source_port": 5432,
    "source_user":     "postgres",     "source_password": "x",
    "source_database": "demo",
    "shadow_host":     "pg18-staging", "shadow_port": 5432,
    "shadow_user":     "postgres",     "shadow_password": "x",
    "shadow_database": "demo"
  }' | jq .
```

### Recipe 2: Sweep a query corpus before cutover

```bash
queries=(
  "SELECT count(*) FROM users"
  "SELECT id, email FROM users ORDER BY id LIMIT 10"
  "SELECT category, count(*) FROM products GROUP BY category"
)

for q in "${queries[@]}"; do
  result=$(curl -s -X POST http://127.0.0.1:9090/api/shadow \
    -H 'Content-Type: application/json' \
    -d "$(jq -n --arg sql "$q" '{
      sql: $sql,
      source_host:"pg-primary",   source_port:5432,
      source_user:"postgres",     source_password:"x", source_database:"demo",
      shadow_host:"pg18-staging", shadow_port:5432,
      shadow_user:"postgres",     shadow_password:"x", shadow_database:"demo"}')" \
    | jq -r .is_clean)
  echo "${result}  ${q}"
done
```

### Recipe 3: Compare proxy-rewritten SQL vs direct backend SQL

```bash
# Proxy port (with [query_rewrite] or WASM plugin active) vs direct PG:
psql -h 127.0.0.1 -p 5432 -U postgres -d demo -c "SELECT * FROM users WHERE email = 'a@b.com'"
psql -h pg-primary -p 5432 -U postgres -d demo -c "SELECT * FROM users WHERE email = 'a@b.com'"
```

## Pitfalls

- **Text-format differences across major versions** (e.g. JSON whitespace
  or floating-point formatting) can flip `row_hash_match` to `false` even
  when values are logically equivalent; cast columns explicitly when
  comparing across major versions.
- **Writes execute on both sides** — restrict shadow sweeps to read-only
  queries unless both targets are disposable test instances.
- **Protect credentials** — keep the admin listener on loopback or behind
  TLS + `admin_token`, and avoid logging request bodies containing
  passwords.

## See also

- `heliosproxy-time-travel` — replay a committed journal window (`POST /api/replay`)
- `heliosproxy-config` — `[mirror]` for continuous asynchronous traffic mirroring
- Code: [`src/admin.rs`](../../../src/admin.rs), [`src/shadow.rs`](../../../src/shadow_execute/mod.rs)
