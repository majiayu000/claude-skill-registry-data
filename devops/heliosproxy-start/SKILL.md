---
name: heliosproxy-start
description: Start the HeliosProxy daemon — `heliosdb-proxy --config proxy.toml` or all-CLI-args mode. Use when the user says "start the proxy", "run heliosproxy", "set up the daemon", "systemd unit", or hits "connection refused" against the admin port.
allowed-tools: Bash(heliosdb-proxy *), Bash(systemctl *), Bash(curl *), Bash(docker *), Read
related: [heliosproxy-overview, heliosproxy-config, heliosproxy-shutdown, heliosproxy-health]
---

# Start HeliosProxy

Validate configuration offline with `heliosdb-proxy check`, then launch
the daemon via a `proxy.toml` file (recommended) or CLI flags (for quick
smoke tests).

## When to use

- First-time bring-up after `cargo install`
- Restarting after a config change that SIGHUP does not apply (see Pitfalls)
- Running the proxy under systemd / Docker / Kubernetes
- Background-launching as part of a test fixture

🟠 Mutating — opens listen ports, mutates network state on the host

## Surfaces

| Surface | When to use |
|---|---|
| `heliosdb-proxy check -c X.toml --strict` | Pre-flight check in CI / initContainers / before SIGHUP |
| `heliosdb-proxy --config X.toml`     | Production / repeatable |
| `heliosdb-proxy --primary host:port` | Quick demo / smoke-test |
| systemd unit                          | Long-lived host deploy |
| Docker `entrypoint`                  | Container deploy |
| `demo.sh up`                          | Demo fixtures |

## Recipes

### Recipe 1: Pre-flight check + foreground start with a config file

```bash
heliosdb-proxy check -c proxy.toml --strict
heliosdb-proxy --config proxy.toml
```

The proxy logs to stdout and listens on the addresses defined in
`proxy.toml` (defaults when omitted: PG `0.0.0.0:5432`, admin
`127.0.0.1:9090`). Ctrl-C (`SIGINT`) triggers the same graceful drain
as `SIGTERM` (see `heliosproxy-shutdown`).

### Recipe 2: Background (no config file, all CLI flags)

```bash
mkdir -p -m 0700 ./logs
heliosdb-proxy \
  --listen 0.0.0.0:5432 \
  --admin 127.0.0.1:9090 \
  --primary pg-primary:5432 \
  --standby pg-replica-1:5432 \
  --standby pg-replica-2:5432 \
  --log-level info \
  >./logs/heliosproxy.log 2>&1 &
```

Note: `--standby` is repeatable (pass once per standby). A non-loopback
`--admin` address requires `--admin-token <token>` (or
`--admin-allow-insecure` for isolated dev environments).

### Recipe 3: systemd unit

```ini
# /etc/systemd/system/heliosproxy.service
[Unit]
Description=HeliosProxy
After=network.target

[Service]
ExecStartPre=/usr/local/bin/heliosdb-proxy check -c /etc/heliosproxy/proxy.toml --strict
ExecStart=/usr/local/bin/heliosdb-proxy --config /etc/heliosproxy/proxy.toml
ExecReload=/bin/kill -HUP $MAINPID
Restart=on-failure
User=heliosproxy
Group=heliosproxy
TimeoutStopSec=75s

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now heliosproxy
sudo systemctl status heliosproxy
journalctl -u heliosproxy -f
```

`TimeoutStopSec=75s` gives the drain (`SIGTERM` → each session ends
with FATAL `57P01` once nothing of it is in flight, at most
`shutdown_drain_timeout_secs`, default 60) time to finish before
systemd hard-kills.

### Recipe 4: Docker / Compose

```yaml
# docker-compose.yml
services:
  heliosproxy:
    image: ghcr.io/heliosdatabase/hdb-heliosdb-proxy:3.5.0
    stop_grace_period: 70s   # longer than shutdown_drain_timeout_secs
    volumes:
      - ./proxy.toml:/etc/heliosproxy/proxy.toml:ro
    ports:
      - "5432:5432"   # PG wire
      - "9090:9090"   # Admin HTTP
    command: ["--config", "/etc/heliosproxy/proxy.toml"]
    depends_on: [pg-primary]
```

```bash
docker compose up -d heliosproxy
docker compose logs -f heliosproxy
```

### Recipe 5: Verify it's listening

```bash
curl -s http://127.0.0.1:9090/health        # {"status":"ok","ignored_config_keys":0}
curl -s http://127.0.0.1:9090/version | jq  # {"version":"3.5.0","build_time":"3.5.0"}
psql -h 127.0.0.1 -p 5432 -U postgres -c "SELECT 1"
```

### Recipe 6: Environment variables

`proxy.toml` values can reference environment variables (`${NAME}`,
`${NAME:-default}`, expanded before parsing), `RUST_LOG` controls
logging, and `HELIOS_DRAIN_TIMEOUT_SECS` overrides
`shutdown_drain_timeout_secs`:

```bash
ADMIN_TOKEN=... RUST_LOG=helios=debug \
heliosdb-proxy --config proxy.toml   # proxy.toml: admin_token = "${ADMIN_TOKEN}"
```

`RUST_LOG=heliosdb_proxy=...` alone hides the messages about failover, pools
and tenants: their targets begin with `helios::`.

### Recipe 7: One worker thread per CPU (opt-in, since 3.5.0)

```toml
[runtime]
mode      = "thread_per_core"   # default: work_stealing
workers   = 0                   # as many as the process may run at once
pin_cores = true                # Linux only
```

Each worker thread has its own event loop. A new connection goes to the
worker with the fewest connections and stays there. The flags
`--runtime-mode`, `--runtime-workers`, `--runtime-driver` and
`--runtime-pin-cores` do the same, with and without `--config`. Measure it
with your own workload before you use it.

```bash
curl -s http://127.0.0.1:9090/runtime | jq '{mode, workers, pinned_cores}'
```

## Pitfalls

- **SIGHUP reloads `proxy.toml`, but startup-only keys need a restart.**
  Run `heliosdb-proxy check -c proxy.toml --strict` before `SIGHUP`.
  Among the startup-only settings are `listen_address`, `admin_address`,
  `[runtime]`, `[observability]`, `[cache]`, `[limits]`, `[topology]`,
  `[switchover]`, `[batch]`, `[journal]`, `[plugins]`, `[edge]` and the
  gateways: stop with `SIGTERM` and start again, or use a `SIGUSR2`
  handoff. The full list is in `docs/configuration.md`, "What a SIGHUP
  does not apply".
- **`Address already in use` on 5432 or 9090.** Check with
  `ss -tnlp | grep -E ':5432|:9090'`.
- **`--admin 127.0.0.1:9090` (the default) binds loopback only.**
  A non-loopback admin address without `admin_token` (or
  `--admin-token`) is refused at startup unless
  `admin_allow_insecure = true`.
- **`--primary` / `--standby` / `--admin-token` apply only without `--config`.**
  With `--config`, `[[nodes]]` and `admin_token` in `proxy.toml` are authoritative.
  The `--runtime-*` flags override `[runtime]` in both cases.
- **Pass-through authentication limits the pooled modes.** With `[auth] mode =
  "passthrough"` (the default) the proxy holds no passwords. In transaction and
  statement pooling it can open a new connection for a session only if the
  backend asks for none. Otherwise the request waits for one that another
  session of the same user releases, for one `[health] check_interval_secs` at
  most, and then the session ends with an error. Use `mode = "scram"` with an
  `auth_file` that holds the passwords in plain text.

## See also

- `heliosproxy-config` — the TOML schema and `heliosdb-proxy check`
- `heliosproxy-shutdown` — graceful stop and `SIGUSR2` handoff semantics
- `heliosproxy-health` — verify the daemon responds
- `heliosproxy-connect` — first SQL round-trip after start
- Code: [`src/main.rs`](../../../src/main.rs) — CLI parsing
- Code: [`src/server/mod.rs`](../../../src/server/mod.rs) — runtime entry
