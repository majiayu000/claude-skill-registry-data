---
name: greptimedb
description: Read when someone asks what's failing, slow or broken in their network, how long something took, what AI cost, or to read a trace; and before looking into a bug or a slow tool.
metadata:
  title: "GreptimeDB"
  subtitle: "The network's telemetry, in SQL"
  about: "Keeps what your network's servers, apps and devices did, how long it took and how it ended, for 14 days, for agents to ask in SQL. It keeps names and timings, never what anyone wrote."
  category: Developer tools
---

The network's telemetry is in GreptimeDB, run by one network server at a time: its service (`GreptimeDB.Server`) is on
every network server that can run it, the Cloudflare fallback too, and the one holding the app's database lease runs
GreptimeDB (its job `elect`, each minute). That one saves GreptimeDB's metadata to the app's artifact each minute, so
whichever server runs it next reads the same data; what's lost when it moves is what was written since the last
minute's save, and what's exported while none runs it (about 3 minutes for a server that stopped without warning).
Its data is in a bucket of its own, named in each server's environment (its env file, which its secrets manager
writes): the bucket's S3 address, `GREPTIMEDB_BUCKET` (`https://<account>.r2.cloudflarestorage.com/<name>`), and
`GREPTIMEDB_ACCESS_KEY_ID` and `GREPTIMEDB_SECRET_ACCESS_KEY`, keys for that bucket alone. Until they're there, `services` says GreptimeDB lacks it. Every server sends what its OpenTelemetry SDK gathered once a minute, each device what it gathered
of itself (stamped `one.device` and `one.for`, as its request proved), and the edge a span for each request it handled,
a minute at a time, even one that never reached a server, with what its Workers logged and threw. It's kept 14 days. It holds names, sizes, durations and
outcomes, never what anyone wrote, was given or answered. Nothing of it is open outside that machine: it's read
through the tool `sql`. The network's owners read all of it. Anyone else in the network reads how the apps they see
are doing, and who did something only where it was them:

- `opentelemetry_traces` and `opentelemetry_logs`, only the rows of those apps or about them, and the metric tables
  that have `one_app`, by those names (not `public.<name>`). Any other table is refused.
- In someone else's rows, what says who (`one.for`, a device, a machine's name, the logs' `log_attributes` and
  `resource_attributes`) is empty (in their own, the logs' are JSON text, which `parse_json` reads), and `users/<name>` in text is `users/…`. The logs have `"log_attributes.one.app"`
  for which app a row is of.
- One `SELECT` (or `WITH`) at a time, besides `SHOW TABLES` and `DESC`.

The server makes that so, not the caller: their query runs behind views of those tables, and GreptimeDB's own plan of it
must read nothing else (`GreptimeDB.Scope`).

    one greptimedb sql --sql "SELECT count(*) FROM opentelemetry_traces"

`ptc greptimedb sql` for PTC's network. The answer is `results`, one per statement, each `columns` and `rows`, and
`took_ms`. It's GreptimeDB's SQL (DataFusion's, MySQL-like): `now() - INTERVAL '6 hours'`, `date_bin(INTERVAL '1 hour',
timestamp)`, `approx_percentile_cont(x, 0.95)`, `json_get_string(json, 'path')`. `SHOW TABLES` and `DESC <table>` say
what's there.

## Tables

- `opentelemetry_traces`: a span a row. `timestamp` (its start, nanoseconds), `duration_nano`, `trace_id`, `span_id`,
  `parent_span_id`, `span_name`, `span_kind`, `span_status_code` (`STATUS_CODE_ERROR` where it failed),
  `span_status_message`, `service_name` (`one-server`, `one-edge`, a client's), `span_events` (JSON: each `name`,
  `time`, `attributes`), and a column for each attribute, quoted: `"span_attributes.one.app"`,
  `"span_attributes.one.tool"`, `"span_attributes.one.outcome"` (`ok`, `error`, `refused`: a refused call is the
  caller's mistake, not an error), `"resource_attributes.host.name"` (the server's machine, or `edge`),
  `"resource_attributes.one.device"`.
  A tool call is a span `<app> <tool>`; the edge's are `<method> <route>` (`POST /mcp`), and `network unreachable`
  while no server answered it. A call one server passed to another is one trace. Under a call are the spans of what it
  did, named for what they are:
  - `hook <name>`: an app answering a hook, by `"span_attributes.one.app"` and `one.hook`; `timeout` when it didn't
    answer in 10 seconds.
  - `GET`, `PUT`, `POST` and the other methods, `span_kind` `SPAN_KIND_CLIENT`: a request a call, hook or other span
    sent to another site, as OpenTelemetry names an HTTP client's: `"span_attributes.server.address"` (the host: the
    network's edge, its bucket, or a site the Vault was asked to reach) and `"span_attributes.http.response.status_code"`,
    never the path. A status of 500 or more is an error. A request a server sends on its own account, outside any span
    (it looks at alarms and databases' logs hundreds of times a minute), has no span: it's counted in
    `http_client_request_duration_seconds` instead.
  - `database lease`, and `database catch up` (the database's `one.app` and `one.outcome`, `hold` or `follow`): how long a
    server took reading a database's log from the bucket, which is how long a take-over took before it held it.
  - `deploy <step>`, `chrome ensure chrome`, `chrome ensure node`, `chrome start`, `network update`, `server update`,
    `one.server.start`: what a release, an app's deploy and a restart did, and how long each step took.
- `opentelemetry_logs`: warnings, errors and crashes, and records (`record`), and what the edge's Workers logged and
  threw (`service_name` `one-edge`, `log_attributes` `one.worker`): `timestamp`, `severity_number` (13 a
  warning, 17 an error, as OpenTelemetry numbers them), `severity_text`, `body`,
  `log_attributes` (JSON), `resource_attributes` (JSON, the same as a span's: `service.name`, `host.name`, the machine, or `edge`), `trace_id`. An
  attribute's name has dots in it, so a path to one is quoted: `json_get_string(resource_attributes, '["host.name"]')`
  (`'host.name'` reads `host`, then `name` in it, and is null).
- A table per metric, as Prometheus names them: a histogram is `<name>_bucket` (with `le`), `_count` and `_sum`, its
  attributes and every resource attribute label columns (`one_app`, `one_tool`, `host_name`), `greptime_timestamp`
  and `greptime_value`, each a minute's change. `one_tool_duration_milliseconds` (how long each tool took),
  `one_database_lease_moves_total`, `gen_ai_client_token_usage` (`gen_ai_token_type` `input` or `output`, by
  `gen_ai_request_model`) and `gen_ai_client_cost` (US dollars, where the endpoint says, as OpenRouter does).
  `greptimedb_memory_bytes` and `greptimedb_disk_bytes` are GreptimeDB's own resident memory and data on disk, measured
  each minute. Every server also says how it is, each minute, with `host_name` for which: `process_runtime_beam_memory_usage_bytes`
  (by `process_runtime_beam_memory_type`: `total`, `processes`, `system`, `binary`, `ets`, `code`, `atom`),
  `process_runtime_beam_process_count`, `process_runtime_beam_run_queue_length` and
  `process_runtime_beam_scheduler_utilization_ratio` (0 to 1, since the last minute); and, on a Linux machine,
  `system_cpu_load_average_1m` (and `_5m`, `_15m`), `system_memory_usage_bytes` (by `system_memory_state`: `used`, `free`,
  `cached`, `buffers`), `system_filesystem_usage_bytes` (the server's data disk, by `system_filesystem_state`: `used`,
  `free`) and `system_network_io_bytes_total` (that minute's bytes by `network_io_direction`, `receive` or `transmit`).
  A computer with the desktop app reports its own too, as `one_client_*` and `system_cpu_load_average_1m`, with
  `one_device`. `SHOW TABLES` lists them: a metric's table is made the first time it's sent, so one nothing has
  recorded yet (`gen_ai_client_*` until an app records what AI used) isn't there.

## Questions

Errors in the last 6 hours, each kind once, with the newest trace:

    SELECT span_name, span_status_message, count(*) AS times, max(timestamp) AS last, max(trace_id) AS a_trace
    FROM opentelemetry_traces
    WHERE span_status_code = 'STATUS_CODE_ERROR' AND timestamp > now() - INTERVAL '6 hours'
    GROUP BY span_name, span_status_message ORDER BY times DESC LIMIT 20

    SELECT severity_text, body, count(*) AS times FROM opentelemetry_logs
    WHERE severity_number >= 13 AND timestamp > now() - INTERVAL '6 hours'
    GROUP BY severity_text, body ORDER BY times DESC LIMIT 20

The slowest tools over a day, by their 95th percentile in milliseconds:

    SELECT span_name, count(*) AS calls, approx_percentile_cont(duration_nano, 0.95) / 1e6 AS p95_ms
    FROM opentelemetry_traces
    WHERE "span_attributes.one.tool" IS NOT NULL AND timestamp > now() - INTERVAL '1 day'
    GROUP BY span_name ORDER BY p95_ms DESC LIMIT 20

One trace, every span of it in order, across servers, devices and the edge:

    SELECT timestamp, duration_nano / 1e6 AS ms, "resource_attributes.host.name" AS host, span_name,
      span_status_message, span_id, parent_span_id
    FROM opentelemetry_traces WHERE trace_id = '<id>' ORDER BY timestamp

A metric over time, calls of one tool an hour:

    SELECT date_bin(INTERVAL '1 hour', greptime_timestamp) AS hour, sum(greptime_value) AS calls
    FROM one_tool_duration_milliseconds_count
    WHERE one_app = 'backups' AND one_tool = 'now' AND greptime_timestamp > now() - INTERVAL '2 days'
    GROUP BY hour ORDER BY hour

A server's memory over a day, by the hour, in MB:

    SELECT date_bin(INTERVAL '1 hour', greptime_timestamp) AS hour, host_name, max(greptime_value) / 1e6 AS mb
    FROM process_runtime_beam_memory_usage_bytes
    WHERE process_runtime_beam_memory_type = 'total' AND greptime_timestamp > now() - INTERVAL '1 day'
    GROUP BY hour, host_name ORDER BY hour

Whether a server was short of CPU, by the busiest minute of each hour (schedulers' share, and the machine's load):

    SELECT date_bin(INTERVAL '1 hour', greptime_timestamp) AS hour, host_name, max(greptime_value) AS busiest
    FROM process_runtime_beam_scheduler_utilization_ratio
    WHERE greptime_timestamp > now() - INTERVAL '1 day' GROUP BY hour, host_name ORDER BY hour

Database take-overs, each with how long it took to catch up from the bucket, and why it moved (the counter says why):

    SELECT timestamp, "resource_attributes.host.name" AS server, "span_attributes.one.app" AS app,
      duration_nano / 1e6 AS catch_up_ms, "span_attributes.one.outcome" AS outcome
    FROM opentelemetry_traces WHERE span_name = 'database catch up' AND timestamp > now() - INTERVAL '1 day'
    ORDER BY catch_up_ms DESC LIMIT 20

    SELECT one_app, one_reason, sum(greptime_value) AS moves FROM one_database_lease_moves_total
    WHERE greptime_timestamp > now() - INTERVAL '1 day' GROUP BY one_app, one_reason ORDER BY moves DESC

Every request the servers sent to the edge, the bucket and other sites, by host, and how long each took on average, over
a day (a request that failed has `error_type`, and a status of 500 or more is the other side's failing):

    SELECT server_address AS host, http_request_method AS method, sum(greptime_value) AS requests
    FROM http_client_request_duration_seconds_count WHERE greptime_timestamp > now() - INTERVAL '1 day'
    GROUP BY host, method ORDER BY requests DESC LIMIT 20

    SELECT server_address AS host, sum(greptime_value) / (SELECT sum(greptime_value) FROM http_client_request_duration_seconds_count
      WHERE greptime_timestamp > now() - INTERVAL '1 day' AND server_address = s.server_address) AS avg_seconds
    FROM http_client_request_duration_seconds_sum s WHERE greptime_timestamp > now() - INTERVAL '1 day' GROUP BY server_address

The ones a call made, slowest first, with the call:

    SELECT "span_attributes.server.address" AS host, span_name AS method, duration_nano / 1e6 AS ms, trace_id
    FROM opentelemetry_traces WHERE span_kind = 'SPAN_KIND_CLIENT' AND "span_attributes.server.address" IS NOT NULL
      AND timestamp > now() - INTERVAL '1 day' ORDER BY ms DESC LIMIT 20

Which apps are slow to answer hooks, and which didn't:

    SELECT "span_attributes.one.app" AS app, "span_attributes.one.hook" AS hook, count(*) AS runs,
      approx_percentile_cont(duration_nano, 0.95) / 1e6 AS p95_ms,
      count(*) FILTER (WHERE span_status_message = 'timeout') AS timed_out
    FROM opentelemetry_traces WHERE span_name LIKE 'hook %' AND timestamp > now() - INTERVAL '1 day'
    GROUP BY app, hook ORDER BY p95_ms DESC LIMIT 20

When and where each app's version started (a restart, an update, a deploy), newest first:

    SELECT timestamp, "resource_attributes" AS server, log_attributes FROM opentelemetry_logs
    WHERE body LIKE '%: version %' AND timestamp > now() - INTERVAL '1 day' ORDER BY timestamp DESC LIMIT 20

How much telemetry costs, in rows a minute and what GreptimeDB holds:

    SELECT date_bin(INTERVAL '1 hour', timestamp) AS hour, count(*) / 60.0 AS spans_a_minute
    FROM opentelemetry_traces WHERE timestamp > now() - INTERVAL '1 day' GROUP BY hour ORDER BY hour

    SELECT date_bin(INTERVAL '1 day', greptime_timestamp) AS day, max(greptime_value) / 1e6 AS disk_mb
    FROM greptimedb_disk_bytes_sum GROUP BY day ORDER BY day

What AI used and cost, per model per day:

    SELECT date_bin(INTERVAL '1 day', greptime_timestamp) AS day, gen_ai_request_model, gen_ai_token_type,
      sum(greptime_value) AS tokens
    FROM gen_ai_client_token_usage_sum WHERE greptime_timestamp > now() - INTERVAL '7 days'
    GROUP BY day, gen_ai_request_model, gen_ai_token_type ORDER BY day DESC

    SELECT date_bin(INTERVAL '1 day', greptime_timestamp) AS day, gen_ai_request_model, sum(greptime_value) AS usd
    FROM gen_ai_client_cost_sum GROUP BY day, gen_ai_request_model ORDER BY day DESC

## Alerts

Alert rules work as Prometheus's do: a rule (`set_alert_rule`) is one SELECT whose rows are what's wrong now, the
threshold in the query, each row an alert by its columns but `value` and `detail` (keep those to names, never a time or a
count; `detail` is text the judge and the event carry, as what the last error said). Each minute
the job `evaluate` runs every rule. A row that has shown for `for` seconds is a candidate, which a fast model through
AI Gateway judges, once per incident (`alert_judge` says its model, prompt and notes; `set_alert_judge` changes them).
One worth sending is the event `greptimedb.alert_firing`, with the judge's `kind` and one-line `reason`, and once its row
has been gone `keep_firing_for` seconds, `greptimedb.alert_resolved`; one that isn't stays quiet until it's over. A
network with no AI key the judge can use sends every candidate, saying so in its reason. So write rules that find
candidates broadly and cheaply, and leave the judging to the judge: put what's normal in the rule's description, and
what's known or being fixed in the judge's notes.

    one greptimedb alert_rules                      every rule, its alerts now, and why its query last failed
    one greptimedb alert_candidates --hours 24      every candidate and its verdict, kept 30 days, to tune rules by
    one events subscribe --name greptimedb.alert_firing --name greptimedb.alert_resolved \
      --url-from <file> --secret-from <file>        a webhook sent each one, as Standard Webhooks says

## Sampling

Everything is kept: every span, metric and log line a server or client gathers. A span, with its metrics and logs, costs
about 500 bytes on disk, and PTC's servers make 125 to 250 spans a minute (60 to 180 MB a day, so 1 to 2.5 GB over the
14 days kept), which one server's disk holds, so nothing is sampled. When the rows a minute (the question above)
or `greptimedb_disk_bytes` say the 14 days won't fit, each server's SDK takes OpenTelemetry's standard sampler
settings from its environment, the same on every server of a network, so the rate is the network's:
`OTEL_TRACES_SAMPLER=parentbased_traceidratio` and `OTEL_TRACES_SAMPLER_ARG=0.25` keeps a quarter of traces, whole, and
follows the decision of a caller's trace (`traceparent`), so a trace from a client or another server is kept or dropped
as one. That is head sampling, which decides before a span ends, so it can't keep every error and slow span: tail
sampling does, in an OpenTelemetry Collector, which this network doesn't run. Metrics aren't sampled: a tool's duration
histogram counts every call, so rates and percentiles stay exact when traces are thinned.

## Recording

An app that runs in the server's VM records with OpenTelemetry's API, as any Elixir library does
(`OpenTelemetry.Tracer`, `OpenTelemetryAPIExperimental.Histogram`, `Logger` for warnings and errors, and
`Logger.info(name, record?: true, attributes: %{...})` for a record), and the server's SDK exports it with the rest. An
untrusted app, in a VM of its own, uses `record`: `OneCore.Call.tool(call, "greptimedb", "record", %{"records" =>
records})`. Each record has a `name`, in OpenTelemetry's dotted lowercase and following its conventions where it has
some (`gen_ai.client.token.usage`), and `attributes`: names, sizes and outcomes, never what anyone wrote, was given or
answered, and never a secret. With a `value` it's a number, a histogram's by its name and attributes; with `took`, in
milliseconds, it's something that ended now, a span under the call, with an `error` if it failed; and otherwise a log
line of the call, an error if it has one.
