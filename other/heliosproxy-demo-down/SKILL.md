---
name: heliosproxy-demo-down
description: Tear down any Docker Compose demo cleanly. Volume cleanup, port liberation, and private log collection before stop. Use when the user says "tear down", "demo.sh down", "stuck on port", "clean up after demo", or "where are the logs".
allowed-tools: Bash(./demo.sh *), Bash(docker *), Bash(docker compose *), Bash(lsof *), Bash(cd *), Read
related: [heliosproxy-overview, heliosproxy-demo-up]
---

# Tear down a demo

Each demo's `demo.sh down` runs `docker compose down -v` —
containers, networks, and named volumes are removed. If you want to keep
diagnostics (logs, topology, anomalies, metrics, or plugin KV state),
collect them into a private directory (`./logs` or `~/.cache/...` with
`0700` permissions) before tearing down.

🟠 Mutating — destroys local demo container state.

## When to use

- Finished with a demo and want to free ports and Docker volumes
- Switching between demos that bind the same host ports
- Recovering from a failed or interrupted `./demo.sh up`

## Recipes

### Recipe 1: Standard tear-down

```bash
cd demos/v0.4.0/02-edge-proxy
./demo.sh down
```

Equivalent to `docker compose down -v`.

### Recipe 2: Tear down all demos at once

```bash
cd demos/v0.4.0
for d in [0-9][0-9]-*; do
  echo "tearing down $d"
  (cd "$d" && ./demo.sh down 2>/dev/null || true)
done
```

### Recipe 3: Collect logs into a private `./logs` directory before tear-down

```bash
cd demos/v0.4.0/01-anomaly-detection
LOG_DIR="./logs/anomaly-$(date -u +%Y%m%dT%H%M%SZ)"
mkdir -p -m 0700 "$LOG_DIR"

# Container logs
docker compose logs proxy > "$LOG_DIR/proxy.log"
docker compose logs postgres > "$LOG_DIR/postgres.log"

# Admin endpoint snapshots
curl -s "http://127.0.0.1:9090/anomalies?limit=1024" > "$LOG_DIR/anomalies.json"
curl -s "http://127.0.0.1:9090/topology" > "$LOG_DIR/topology.json"
curl -s "http://127.0.0.1:9090/api/stats" > "$LOG_DIR/stats.json"

# Tear down and remove logs once inspected
./demo.sh down
```

For plugin demos, capture the plugin KV keys as well:

```bash
curl -s "http://127.0.0.1:9090/admin/kv/<plugin-name>/" > "$LOG_DIR/plugin-kv.json"
```

### Recipe 4: Recover from stuck containers

```bash
cd demos/v0.4.0/02-edge-proxy
docker compose down -v --remove-orphans
docker compose ps
```

### Recipe 5: Free a stuck host port

```bash
ss -tnlp | grep -E ':5432|:6432|:9090'
```

## Pitfalls

- **`./demo.sh down` removes volumes (`-v`)** — capture diagnostics into
  a private directory under `$HOME` or `./logs` (`chmod 0700`) first, and
  delete temporary log directories once troubleshooting is complete.
- **Avoid `docker volume prune -a` on shared hosts** — scope cleanup to
  the specific demo project (`docker compose down -v --remove-orphans`).
- **Cached `.wasm` files in `plugins/`** live in the working tree rather
  than a Docker volume; remove `plugins/*.wasm` if you want a clean
  plugin rebuild.

## See also

- `heliosproxy-demo-up` — starting demos
- `heliosproxy-shutdown` — graceful daemon stop outside Docker demos
- [`demos/README.md`](../../../demos/README.md) — top-level demo index
