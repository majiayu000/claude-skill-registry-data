---
name: slingshot
description: Operate, diagnose, and develop Slingshot UEFI boot, NixOS rollout, SecretSpec delivery, and dashboard services. Use for /api/v1 telemetry, worker CLI commands, or Slingshot contracts.
---

# Slingshot

Operate, inspect, and develop Slingshot UEFI network boot, NixOS fleet rollout, controller-push SecretSpec reconciliation, and read-only dashboard deployments.

## Boundaries

- **Read-only dashboard HTTP API**: The dashboard opens the controller SQLite database read-only and exposes bounded telemetry (`/api/v1/*`) without accepting mutations or exposing private manifests, checkout paths, SSH pins, secret values, or raw subprocess logs.
- **Private subprocess diagnostics**: Raw command stdout and stderr logs live on the controller under `<state_dir>/runs/<run_id>/diagnostics/` (mode `0600`, owned by the worker user). Inspect them locally on the controller when structured dashboard events do not show the root failure.
- **Local worker socket for mutations**: State-changing commands (`start`, `trigger`, `pause`, `resume`, `abandon`, `install`, `reinstall`, `recover-build`, `recover-install`, `secrets sync`) belong exclusively to the mode `0600` worker Unix socket (`/run/slingshot/worker.sock`). Run mutating commands only after explicit user authorization of the target and reason. Never treat an observed PXE MAC address as authorization to install or wipe disks.
- **Database ownership**: Change controller state only through the `slingshot` CLI; never edit `slingshot.sqlite` directly.

## 1. Resolve and verify the dashboard endpoint

Determine `SLINGSHOT_URL` from user input, `SLINGSHOT_DASHBOARD_URL`, or `listen` in `dashboard.json`, then verify connectivity:

```bash
SLINGSHOT_URL="${SLINGSHOT_DASHBOARD_URL:-http://127.0.0.1:8081}"
curl -fsS "$SLINGSHOT_URL/healthz"
```

If `/healthz` returns `503` or connection refused, report the exact status and verify the dashboard service and SQLite file readability.

Completion criterion: `/healthz` returns HTTP `200`.

## 2. Query status, logs, and boot state

Start with fleet status, then fetch targeted events or single-run detail instead of dumping unbounded tables:

```bash
# Compact fleet status (indicator, pause state, active run, retention, totals)
curl -fsS "$SLINGSHOT_URL/api/v1/status?format=text"

# Recent warning/error events (newest first; supports ?format=text|jsonl|json)
curl -fsS "$SLINGSHOT_URL/api/v1/events?window=24h&min_severity=warning&format=text&limit=50"

# Recent rollout runs and single-run detail (summary, hosts, batches, builds, events)
curl -fsS "$SLINGSHOT_URL/api/v1/runs?limit=10&format=text"
curl -fsS "$SLINGSHOT_URL/api/v1/runs/<run_id>?format=text"

# Registered machines and value-free secret reconciliation status
curl -fsS "$SLINGSHOT_URL/api/v1/machines?format=text"
curl -fsS "$SLINGSHOT_URL/api/v1/secrets?format=text"

# Waiting or registered PXE/iPXE boot observations
curl -fsS "$SLINGSHOT_URL/api/v1/boot?registered=false&limit=50" | jq '.boot'
```

Event responses return `x-next-before` and `x-next-after` cursor headers for pagination (`?before=<id>` for older events, `?after=<id>` for newer events in ascending order). For every endpoint, filter parameter, and response shape, read [the REST API reference](resources/manual/api.md) or query the live discovery index:

```bash
curl -fsS "$SLINGSHOT_URL/api/v1?format=text"
```

Completion criterion: every status or failure claim cites actual output from `/api/v1/*` or controller diagnostic logs.

## 3. Operate the controller CLI

Read-only status and configuration validation (kinds: `boot`, `controller`, `fleet`, `beacon`, `dashboard`, `installation`):

```bash
slingshot machines --socket /run/slingshot/worker.sock status
slingshot secrets --socket /run/slingshot/worker.sock status
slingshot --config /etc/slingshot/dashboard.json check-config --kind dashboard
```

Mutating worker socket commands (execute only after explicit user confirmation of target and reason):

```bash
# Reconcile SecretSpec secrets (--check for dry-run, --host/--set to scope, --allow-plan-update for plan changes)
slingshot secrets --socket /run/slingshot/worker.sock sync --check
slingshot secrets --socket /run/slingshot/worker.sock sync --host <host_id> --allow-plan-update

# Rollouts: full fleet, targeted single host, or scheduled trigger
slingshot machines --socket /run/slingshot/worker.sock start
slingshot machines --socket /run/slingshot/worker.sock start --host <host_id>
slingshot machines --socket /run/slingshot/worker.sock start --clear-pause
slingshot machines --socket /run/slingshot/worker.sock trigger

# Pause, resume, or abandon a run
slingshot machines --socket /run/slingshot/worker.sock pause <run_id> --reason "<reason>"
slingshot machines --socket /run/slingshot/worker.sock resume <run_id>
slingshot machines --socket /run/slingshot/worker.sock abandon <run_id> --reason "<reason>"

# Reconcile an interrupted build so a paused run can be abandoned or resumed cleanly
slingshot machines --socket /run/slingshot/worker.sock recover-build <run_id> --reason "<reason>"

# Bare-metal installation, reinstall, or audited partial-install recovery
slingshot machines --socket /run/slingshot/worker.sock install <host_id> --revision <sha> --disk <path> --reason "<reason>"
slingshot machines --socket /run/slingshot/worker.sock reinstall <host_id> --revision <sha> --disk <path> --reason "<reason>"
slingshot machines --socket /run/slingshot/worker.sock recover-install <run_id> --operation <op_id> --host <host_id> --revision <sha> --disk <path> --reason "<reason>" --evidence <text> --evidence-sha256 <sha256> (--reauthorize-disko | --abandon)
```

Completion criterion: `slingshot machines status` and `slingshot secrets status` confirm the expected state transition with zero degraded components.

## 4. Controller-push SecretSpec model

Slingshot resolves secrets in controller memory via SecretSpec, streams a single JSON `ApplyFrame` over pinned SSH stdin to `beacon secrets apply`, and seals items host-bound with `systemd-creds encrypt` under each target's persistent root (for example `/persist/slingshot-secrets`). Plaintext never enters the Nix store, `fleet-manifest.json`, SQLite, audit events, HTTP responses, CLI arguments, or unit files.

- **Three delivery kinds**:
  - `systemd_credential`: seals `<root>/sets/<set>/current/credentials/<name>.cred` for `LoadCredentialEncrypted=`; supports `restart_units` (never `reload_units`).
  - `runtime_file` (materialized file): decrypts on boot and apply via `beacon secrets materialize` into tmpfs (`<runtime_root>/<set>/current/<path>`) with `owner`, `group`, and world-closed `mode` (`0400` or `0440`); supports `reload_units` and `restart_units`. Parent directories use mode `0711 root:root`, so `0440 root:<user>` is readable by OpenSSH `AuthorizedKeysFile` under `StrictModes yes`.
  - `user_password`: seals a `crypt(3)` password hash, writes `/persist/credentials/<user>` for NixOS `hashedPasswordFile`, and applies live via `chpasswd -e` on booted hosts (`apply_live = true`, automatically skipped during offline installs).
- **Offline install sealing**: During `install`/`reinstall`, after `nixos-install` and before reboot, the worker runs `nixos-enter --root /mnt -- beacon secrets apply --offline --with-key host --allow-plan-update` and always fails closed if any required secret cannot resolve.
- **Plan integrity**: Out-of-band syncs default to `allow_plan_update = false` so drifted `plan.json` digests fail closed unless authorized by a rollout or `--allow-plan-update`.

## 5. Developing the Slingshot codebase

When modifying the `slingshot` Rust repository itself:

- Keep unsafe Rust forbidden, define JSON contracts and schemas in `schemas/`, and keep real production inventory and NixOS modules in consumer repositories.
- Keep `slingshot-boot`, `slingshot-worker`, and `slingshot-dashboard` independently supervised.
- Put build, release, and CI tooling in `crates/slingshot-xtask` (`cargo run --locked -p slingshot-xtask -- <command>`); avoid Python or shell wrappers outside NixOS VM test drivers and minimal POSIX installer probes.
- Run workspace validation inside `devenv` before considering any change verified:

```bash
CI=true SECRETSPEC_PROVIDER=env SECRETSPEC_REASON=validation devenv --no-tui shell --quiet -- check
CI=true SECRETSPEC_PROVIDER=env SECRETSPEC_REASON=validation devenv --no-tui test
```

Completion criterion: `prek run -a` and `devenv --no-tui test` exit with code `0`, and contract or lifecycle changes include matching schema and integration test coverage.
