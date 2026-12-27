---
name: heliosproxy-demo-up
description: Bring up any of the runnable Docker Compose demos under `demos/` (including the 22 focused demos under `demos/v0.4.0/<n>/`). Each ships a `demo.sh up|run|down` and a self-contained `docker-compose.yml`. Use when the user says "run a demo", "demo.sh", "show me X working", "anomaly detection demo", or asks for a runnable example.
allowed-tools: Bash(./demo.sh *), Bash(docker compose *), Bash(cd *), Bash(curl *), Bash(psql *), Read
related: [heliosproxy-overview, heliosproxy-demo-down]
---

# Bring up a demo

Runnable Docker Compose scenarios live under `demos/` (such as
`demos/chaos-failover/`, `demos/lag-aware-routing/`, `demos/bank-ledger/`,
and the 22 focused scenarios under `demos/v0.4.0/<NN-name>/`). Each
focused demo:

- has a **`README.md`** with the overview and walkthrough,
- ships a **`docker-compose.yml`** (proxy + PostgreSQL backend),
- and a **`demo.sh`** with `up` / `run` / `down` subcommands.

🟠 Mutating — spins up containers and opens local ports.

## Prerequisites

- Docker + Docker Compose v2
- `psql` (PostgreSQL 14+ client)
- `curl` and `jq`
- For plugin demos: a Rust toolchain with the `wasm32-unknown-unknown`
  target, or pre-built `.wasm` / `.tar.gz` artefacts dropped into the
  per-demo `plugins/` directory.

## Focused demo index (`demos/v0.4.0/`)

| # | Demo | Module | What it proves |
|---|---|---|---|
| [1](../../../demos/v0.4.0/01-anomaly-detection/) | Anomaly Detection | `anomaly-detection` | SQLi + auth burst + novel query — three families fire concurrently |
| [2](../../../demos/v0.4.0/02-edge-proxy/) | Edge / Geo Proxy | `edge-proxy` | Two proxies (home + edge), invalidation broadcast on write |
| [3](../../../demos/v0.4.0/03-plugin-kv/) | Plugin host KV bridge | `wasm-plugins` | Per-plugin namespaced state survives across hook invocations |
| [4](../../../demos/v0.4.0/04-plugin-crypto/) | Plugin host crypto | `wasm-plugins` | RFC 6234 SHA-256 vector check + audit-chain digests |
| [5](../../../demos/v0.4.0/05-plugin-signatures/) | Ed25519 signatures | `wasm-plugins` | Signed `.wasm` loads; tampered or unsigned refuses |
| [6](../../../demos/v0.4.0/06-plugin-oci/) | Plugin OCI loader | `wasm-plugins` | `helios-plugin pack` → drop tarball → proxy validates SHA-256 |
| [7](../../../demos/v0.4.0/07-route-block/) | `RouteResult::Block` | `wasm-plugins` | Route hook produces clean PG `ErrorResponse` on rejection |
| [8](../../../demos/v0.4.0/08-trust-root/) | `trust_root` knob | `wasm-plugins` | Same proxy binary, different TOML → permissive vs enforced |
| [9](../../../demos/v0.4.0/09-admin-ui/) | Admin Web UI | (always-on) | Embedded admin dashboard at `:9090/` |
| [10](../../../demos/v0.4.0/10-admin-rest/) | Admin REST tour | (always-on) | `curl` tour of admin endpoints |
| [11](../../../demos/v0.4.0/11-cost-governor/) | cost-governor | `wasm-plugins` | Per-tenant budget exhaustion → block; recovery after window resets |
| [12](../../../demos/v0.4.0/12-ai-classifier/) | ai-classifier | `wasm-plugins` | LLM detection from `application_name` keywords + markers |
| [13](../../../demos/v0.4.0/13-token-budget/) | token-budget | `wasm-plugins` | Per-`(agent, model)` cost gate for AI traffic |
| [14](../../../demos/v0.4.0/14-llm-guardrail/) | llm-guardrail | `wasm-plugins` | `DROP`, missing `WHERE`, missing `tenant_id` refused for AI traffic |
| [15](../../../demos/v0.4.0/15-pgvector-router/) | pgvector-router | `wasm-plugins` | Vector top-K → pg-vector replica; non-vector → primary |
| [16](../../../demos/v0.4.0/16-column-mask/) | column-mask | `wasm-plugins` | Same query, different roles, masked vs raw PII |
| [17](../../../demos/v0.4.0/17-audit-chain/) | audit-chain | `wasm-plugins` | Hash-chained tamper-evident log |
| [18](../../../demos/v0.4.0/18-residency-router/) | residency-router | `wasm-plugins` | EU users → EU replica; US users → US replica; unknown region → block |
| [19](../../../demos/v0.4.0/19-helios-plugin-cli/) | `helios-plugin` CLI | (build tool) | Pack/inspect/verify with Ed25519 key |
| [20](../../../demos/v0.4.0/20-k8s-operator/) | Kubernetes operator | IaC | Operator CR reconciliation walkthrough |
| [21](../../../demos/v0.4.0/21-terraform/) | Terraform provider | IaC | Declarative resources via `main.tf` |
| [22](../../../demos/v0.4.0/22-pulumi/) | Pulumi provider | IaC | Declarative resources via TypeScript |

## Recipes

### Recipe 1: Run any demo end-to-end

```bash
cd demos/v0.4.0/01-anomaly-detection
./demo.sh           # interactive walkthrough — up, run, narrate
```

### Recipe 2: Bring services up and leave them running

```bash
cd demos/v0.4.0/02-edge-proxy
./demo.sh up
docker compose ps
```

See `heliosproxy-demo-down` to tear down cleanly.

### Recipe 3: Plugin demos — build-on-demand vs pre-built `.wasm`

```bash
rustup target add wasm32-unknown-unknown
cd demos/v0.4.0/11-cost-governor
./demo.sh up
```

### Recipe 4: Admin UI and REST smoke demos

```bash
cd demos/v0.4.0/09-admin-ui && ./demo.sh up
cd demos/v0.4.0/10-admin-rest && ./demo.sh
```

## Pitfalls

- **Port conflicts on 5432, 6432, or 9090** — check the demo's
  `docker-compose.yml` port mappings and stop any previous demo with
  `./demo.sh down` first.
- **Image tag vs local source build** — release container images publish to
  `ghcr.io/heliosdatabase/hdb-heliosdb-proxy:3.5.0`; to test uncommitted
  local changes, point the service at `build: ../../..`.
- **Root of the admin port (`GET /`) serves HTML**, not JSON — query
  `/health`, `/topology`, `/api/stats`, or `/capabilities` for JSON.

## See also

- `heliosproxy-demo-down` — clean tear-down and private log collection
- `heliosproxy-overview` — pick the right skill before running a demo
- [`demos/README.md`](../../../demos/README.md) — top-level demo index
- Container image: `ghcr.io/heliosdatabase/hdb-heliosdb-proxy:3.5.0`
