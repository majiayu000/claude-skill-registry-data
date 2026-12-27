---
name: heliosproxy-edge
description: Geo / edge proxy mode (`[edge]`, `/api/edge*`). Run a `home` proxy + regional `edge` proxies with local PG-wire result caching and SSE invalidation broadcasts (`GET /api/edge/subscribe`). Use when the user says "edge proxy", "geo cache", "/api/edge", "register edge", or "invalidate".
allowed-tools: Bash(curl *), Bash(jq *), Bash(psql *)
related: [heliosproxy-overview, heliosproxy-config, heliosproxy-health]
---

# Edge / Geo Proxy Mode

Run an authoritative `home` proxy in your primary region and one or more
regional `edge` proxies close to clients:
- **Data plane (PG wire)**: each edge points its `[[nodes]]` at the
  home proxy's PG port, serving cached read responses locally and
  forwarding cache misses and all writes over standard PG wire.
- **Control plane (SSE)**: each edge subscribes to the home proxy's
  `GET /api/edge/subscribe` admin stream (`Authorization: Bearer <token>`)
  and evicts invalidated tables as writes commit at home.

Requires `--features edge-proxy` at build time and `[edge] enabled = true`.

🟠 Mutating for `POST /api/edge/register` and `POST /api/edge/invalidate`
🔵 Read-only for `GET /api/edge`

## Surfaces

| Endpoint | Purpose |
|---|---|
| `GET /api/edge` | Registered edges (on `home`) and local edge-cache counters |
| `GET /api/edge/subscribe` | Long-lived Server-Sent Events invalidation stream from `home` to `edge` |
| `POST /api/edge/register` | Register / heartbeat an edge node on `home` |
| `POST /api/edge/invalidate` | Broadcast a manual table invalidation across all subscribed edges |

## Recipes

### Recipe 1: Home proxy configuration (`proxy-home.toml`)

```toml
listen_address = "0.0.0.0:5432"
admin_address  = "0.0.0.0:9090"
admin_token    = "${HOME_ADMIN_TOKEN:-replace-me}"

[[nodes]]
host = "pg-primary"
port = 5432
role = "primary"

[cache]
trust_backend_read_effects = true

[edge]
enabled              = true
role                 = "home"
max_edges            = 32
liveness_window_secs = 120
subscribe_gc_secs    = 30
```

### Recipe 2: Regional edge proxy configuration (`proxy-edge.toml`)

```toml
listen_address = "0.0.0.0:5432"
admin_address  = "127.0.0.1:9091"

[[nodes]]
host = "home-proxy.internal"
port = 5432
role = "primary"

[cache]
trust_backend_read_effects = true

[edge]
enabled          = true
role             = "edge"
home_url         = "https://home-proxy.internal:9090"
auth_token       = "${HOME_ADMIN_TOKEN:-replace-me}"
edge_id          = "edge-eu-west"
region           = "eu-west"
default_ttl_secs = 60
max_entries      = 10000
max_total_bytes  = 268435456
```

Start the home proxy first, then start each edge proxy — edges connect
to `/api/edge/subscribe` automatically.

### Recipe 3: Inspect registered edges and cache stats

```bash
curl -s -H "Authorization: Bearer $HOME_ADMIN_TOKEN" \
  https://home-proxy.internal:9090/api/edge | jq .

curl -s http://127.0.0.1:9091/api/edge | jq .
```

### Recipe 4: Broadcast a manual table invalidation

```bash
curl -s -X POST https://home-proxy.internal:9090/api/edge/invalidate \
  -H "Authorization: Bearer $HOME_ADMIN_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"tables":["users","orders"]}' | jq .
```

## Pitfalls

- **Use `role = "home"` / `"edge"`** (not `mode`), and configure
  `[[nodes]]` with `host` + `port` (not `address`) at the root of
  `proxy.toml` (there is no `[server]` table).
- **TLS required when `auth_token` is set on `home_url`** — `home_url`
  must use `https://` unless `allow_insecure_home_url = true` is
  explicitly set on a private loopback/mesh network.
- **Read caching contract** — like `[cache]`, `[edge]` caches arbitrary
  `SELECT` statements only when `[cache] trust_backend_read_effects = true`
  is set, and respects `[cache] exclude_tables` and shorter
  `[[cache.tables]] ttl_secs` caps.
- **503 on `/api/edge*`** — rebuild with `--features edge-proxy` and set
  `[edge] enabled = true`.

## See also

- `heliosproxy-config` — `[edge]` and `[cache]` configuration
- Demo: [`demos/v0.4.0/02-edge-proxy/`](../../../demos/v0.4.0/02-edge-proxy/)
- Code: [`src/edge/mod.rs`](../../../src/edge/mod.rs), [`src/edge/cache.rs`](../../../src/edge/cache.rs), [`src/edge/registry.rs`](../../../src/edge/registry.rs), [`src/admin.rs`](../../../src/admin.rs)
