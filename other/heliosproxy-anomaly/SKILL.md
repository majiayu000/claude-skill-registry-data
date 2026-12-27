---
name: heliosproxy-anomaly
description: Read and tune the in-process anomaly detector (`[anomaly]`, `GET /anomalies`) — SQL injection heuristics, auth-burst credential stuffing, per-tenant rate-spike EWMA z-score, and novel query shapes. Use when the user says "/anomalies", "anomaly", "SQL injection", "auth burst", "credential stuffing", or "rate spike".
allowed-tools: Bash(curl *), Bash(jq *), Bash(psql *)
related: [heliosproxy-overview, heliosproxy-health, heliosproxy-config, heliosproxy-plugin-catalog]
---

# Anomaly Detection

The `anomaly-detection` feature runs four in-process detector families on
client SQL and authentication outcomes. Detections are stored in a
bounded in-memory ring buffer (`event_buffer_size`, default `1024`) and
served via `GET /anomalies`.

Requires `--features anomaly-detection` at build time (`[anomaly] enabled = true` by default).

## When to use

- Wiring Slack / PagerDuty / SIEM alerts to `GET /anomalies`
- Investigating SQL injection heuristic hits or failed-login bursts
- Tuning `[anomaly]` thresholds to match production workload churn

🔵 Read-only (`GET /anomalies`)

## Detection families & `proxy.toml` keys

| Kind | What it catches | `[anomaly]` keys & defaults |
|---|---|---|
| `sql_injection` | `OR 1=1`, `UNION SELECT`, comment escapes, stacked DDL, `pg_sleep` blind probes, `information_schema` probes | Always active when `[anomaly] enabled = true` |
| `auth_burst` | Failed logins per `(user, client IP)` inside a rolling window (credential stuffing, including `[auth]` modes and SCRAM/passthrough) | `auth_window_secs = 60`, `auth_warning_count = 5`, `auth_critical_count = 10`, `max_auth_windows = 10000` |
| `rate_spike` | Per-tenant query rate exceeding EWMA mean by `z` standard deviations | `rate_window_secs = 60`, `spike_z_threshold = 3.0` |
| `novel_query` | Previously unseen normalized SQL fingerprint | `emit_novel_queries = true`, `max_seen_fingerprints = 100000` |

## Surfaces

| Endpoint | Returns |
|---|---|
| `GET /anomalies` | Newest events (default `limit = 100`, clamped to `event_buffer_size`) |
| `GET /anomalies?limit=50` | Bounded slice of recent events |

## Recipes

### Recipe 1: Configure `[anomaly]` in `proxy.toml`

```toml
[anomaly]
enabled               = true
rate_window_secs      = 60
spike_z_threshold     = 3.0
auth_window_secs      = 60
auth_warning_count    = 5
auth_critical_count   = 10
event_buffer_size     = 2048
emit_novel_queries    = true
max_seen_fingerprints = 100000
max_auth_windows      = 10000
```

Set `emit_novel_queries = false` on ad-hoc BI / analytics workloads where
every query shape is unique.

### Recipe 2: Trigger a test SQL injection heuristic & read `/anomalies`

```bash
psql -h 127.0.0.1 -p 5432 -U postgres -d demo \
  -c "SELECT * FROM users WHERE id = 1 OR 1=1 --"

curl -s "http://127.0.0.1:9090/anomalies?limit=5" | jq .
```

### Recipe 3: Test failed-authentication burst detection

```bash
for i in $(seq 1 12); do
  PGPASSWORD=wrong psql -h 127.0.0.1 -p 5432 -U attacker -d demo -c 'SELECT 1' 2>/dev/null || true
done

curl -s "http://127.0.0.1:9090/anomalies?limit=10" | jq .
```

### Recipe 4: Poll `/anomalies` for high/critical alerts

```bash
LAST_TS=$(date -u +%FT%TZ)
while true; do
  curl -s "http://127.0.0.1:9090/anomalies?limit=200" \
    | jq -c --arg since "$LAST_TS" \
        '.events[]? | select(.timestamp > $since and (.severity == "high" or .severity == "critical"))'
  LAST_TS=$(date -u +%FT%TZ)
  sleep 10
done
```

## Pitfalls

- **503 from `/anomalies`** means the binary was built without
  `--features anomaly-detection` (verify via `GET /capabilities`).
- **Detector is observational, not blocking** — use WASM guardrail
  plugins (`llm-guardrail`, `cost-governor`), `[[agent_contracts]]`,
  or `[rate_limit]` to actively reject traffic.
- **Ring buffer is in-memory** — ship events to external log storage if
  long-term retention across restarts is required.

## See also

- `heliosproxy-config` — `[anomaly]` configuration reference
- `heliosproxy-plugin-catalog` — blocking guardrail WASM plugins
- Demo: [`demos/v0.4.0/01-anomaly-detection/`](../../../demos/v0.4.0/01-anomaly-detection/)
- Code: [`src/anomaly/`](../../../src/anomaly/), [`src/admin.rs`](../../../src/admin.rs)
