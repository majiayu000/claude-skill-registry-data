---
name: platform-observability
description: "Add logs, metrics, tracing, dashboards and alerts. Triggers: oncall 值班, 告警, 线上开关或配置是否已启用, 可观测性, 结构化日志, 指标, 链路追踪, trace 透传, 看板, SLO. Rollback → platform-release-engineering."
---

# Platform Observability

Use this skill for logs, metrics and traces and how to correlate them, for dashboards, alerts and on-call routing, for SLIs, SLOs and error budgets, and for the framework wiring that gives a new service all of this. Also use it to review whether a service is observable, to track down a missing signal, or to judge whether a release has enough observability evidence to be promoted.

- Code/test changes require self-checks; invoke `code-review` automatically before completion.

## Which other skills to load

- Own on-call SOP design end to end: the on-call rotation and duty SOP, the single entry point for alerts, severity routing, and the P0/P1 interruption policy MUST be designed here. On-call duty during a release and rollback decisions go to `platform-release-engineering`.
- **Traffic policy, mesh, mTLS, routing, retries, timeouts, service-to-service identity** belong to `platform-service-connectivity`, not here.
- **The deploy pipeline, environments, secrets, promotion and rollback gates** belong to `platform-release-engineering`, not here. Use it first for "can this change be promoted?" or "did the rollback work?". It uses your SLIs as evidence.
- **Service internals** (HTTP handler shape, DB layout, queue topology) must route to `software-architecture`.
- **LLM, RAG and agent inference**, beyond standard traces and metrics → coordinate with `llm-inference-integration`. log_id and trace_id propagation still belongs here.
- **A specific failure** → `defect-diagnosis` first. Come back here only if a missing signal let the bug escape.
- **Which test layer proves the behavior?** → `testing-strategy`. Come back here for production evidence.

## The chain

Five mandatory links turn one user action into evidence that you can search and alert on across services:

1. **Identity.** Every request carries a stable `log-id` (a correlation ID, created at the edge if it is missing) and a `trace-id` and `span-id` as OTel specifies. They are in HTTP headers, RPC headers, queue message attributes and the context object (`context.Context` in Go, or its equivalent in Python). If one hop loses them, search across services breaks.
2. **Instrumentation.** Every service emits structured logs, metrics and spans through the **framework defaults**, not through its own code. A service without `ctx_inject + metrics + recovery + tracing` in its middleware chain is unobservable by design.
3. **Transport.** Logs go from stdout through a file collector (DaemonSet) and the log pipeline to the search index. Metrics and traces go from the SDK through an OTLP collector to their stores, or metrics are scraped (R4). Both paths must survive collector restarts and backpressure.
4. **Storage and visualization.** Logs are in an index searchable by log ID and trace ID. Metrics are in a long-term store (R5). Traces can be found by trace ID. One dashboard tool brings all three together.
5. **Consumption.** SLIs query the stored data, actionable alerts reach the on-call engineer, and the on-call engineer can open the runbooks in a wiki in under a minute.

A new service must have all five before it is allowed in production. A release must produce evidence for all five before it is promoted.

## Hard rules

### R1: Logs, traces and metrics can be correlated

- **Fields:** every log line of a service MUST carry `log-id`, `trace-id`, `span-id`, `trace-flags`, `level`, `msg`, `ts`, `service`, `env/lane`, `idc/region` (data center or region) and `pod`.
- **Origin:** the edge (the gateway, or the first service that sees the request) creates the `log-id`. Every HTTP, RPC and queue hop passes it on unchanged. `trace-id` and `span-id` use standard OTel propagation (`traceparent`, `tracestate`).
- **Carrier:** where the instrumentation supports it, OTel **Baggage** (W3C `baggage`, with a composite propagator that includes `TraceContext`) may carry **non-authoritative correlation and telemetry context**, such as `log-id`. Transport metadata is still allowed where Baggage does not reach. Keep **one source of truth in the context**, which does not have to be one header on the wire, and do not carry the same value twice over the same hop.
- **Trust:** the edge does NOT trust routing or correlation headers from outside.
  - Baggage is not a trust carrier, because it can be tampered with or leaked across boundaries. Never accept it unvalidated from outside, and never trust `lane` or another routing key from inbound Baggage.
  - The gateway or mesh derives the `lane` and other routing keys from the authenticated identity and puts them into a controlled internal context, with an allowlist and validation at the trust boundary. Otherwise a caller could forge its way into a canary.
  - Validate the format of an incoming `log-id`, and create a new one if it is missing or malformed.
- **Logger:** it MUST read the trace context from `context.Context` and attach `_trace_id`, `_span_id` and `_trace_flags` automatically. If developers have to pass trace fields by hand, the framework is broken.
- **Work that outlives the request** (audit, reporting, ledger side paths) keeps the correlation fields, and nothing else.
  - Before the handoff, capture the trace, span and log ID, and carry them into the detached context together with a durable work-item identity.
  - Never use a bare `context.Background()`, which loses the link. Never copy the whole request context either: `context.WithoutCancel` keeps every value, so authentication, session, secrets and PII would end up in work that runs after the request, perhaps with stale or revoked authority.
  - Allow only the correlation fields and drop the rest. The worker re-authorizes or runs under its own service identity. The development skills own the lifecycle and loss policy of such work.
- **Verify it.** Wiring in the shared logging component is NOT evidence that correlation works. In a test, send one request through the real RPC or HTTP server. Assert that the handler's ctx has a non-empty trace ID and log ID, and that the business and access log lines contain them. Then try it live, starting from a user action in production (step 2 of "Verify before you call it done").
- For queries and dashboards, `references/metrics-conventions.md` covers the limits of the evidence, how to avoid disturbing what you observe, checking for existing dashboards before you create one, and identifying the environment.

### R2: The framework makes services observable by default

- The platform's HTTP and RPC framework MUST attach four middleware to every service:
  1. **Context injection** reads the log ID, lane and service identity (PSM or equivalent) from the headers, creates a log ID if it is missing, and writes it to the response header.
  2. **Metrics:** a request counter, a latency histogram and an error counter, with the baseline labels and the endpoint.
  3. **OTel tracing:** a span for every incoming and outgoing request.
  4. **Panic recovery** logs the stack, increments a panic counter and returns a 500 with an error code.
- If developers of a new service have to write custom observability code, fix the framework, not the service.
- To verify, `grep` the default options in the framework source. All four MUST be unconditional, without any `if env == "prod"`.

### R3: Every metric carries the same low-cardinality baseline labels

The framework's metrics client attaches them automatically:

| Label | Source | Cardinality |
|---|---|---|
| `service` (also called PSM or service.name) | Environment variable set by the orchestrator | Hundreds |
| `env`/`lane` | Environment variable (`prod`, `test`, `pre` or a named lane) | <20 |
| `idc`/`region` | Environment variable | <10 |
| `cluster` | Environment variable | <20 |
| `pod_name`, `pod_ip`, `node_ip`, `instance` | Environment variable | **High: NOT a default metric label** |

- **More labels** are allowed only for stable, low-cardinality dimensions: the API path as a template (not the raw URL), the endpoint name, the error-code class. Never use a user ID, request ID, log ID, free text, a raw URL or any other unbounded field. Unbounded labels break the metrics store.
- **Pods and instances** are not a default label, because autoscaling and rollouts keep replacing pods. Each label combination is a separate time series in Prometheus and costs memory, CPU and disk, so the number of series would grow without bound over the retention window. Put the instance into **logs and OTel resource attributes**. To drill down to one instance, use **exemplars**, or a rarely changing `*_info` target metric that you join at query time.
- **One table for status codes.** A status that crosses surfaces (HTTP, RPC or gRPC transport status, platform error code, the metric label `error_code_class`, the log field) is defined ONCE, as a typed table or enum. All code imports it. Dashboards, alert configuration and the log pipeline are generated from it or tested against it. Never repeat `if code == X` on each surface: one would call a failure 5xx, another 4xx, and labels and alerts would no longer match reality. The table also bounds cardinality.
- **Instruments**
  - Values that only increase MUST be monotonic Counters. Use an UpDownCounter only for values that go both ways: queue depth, connections, pool size.
  - The platform MUST declare histogram bucket boundaries and align them with the SLI thresholds, with an OTel View or the instrument's advisory `ExplicitBucketBoundaries`. Use the SDK's defaults only after a review.
  - New instruments SHOULD have a UCUM-compatible unit where that makes sense (`1` or dimensionless for counts and ratios). Prefer base units (seconds, bytes) for new metrics. Keep old units through an alias during a migration (R6).
  - Counters and histograms alone are not enough. The metrics facade must also offer UpDownCounter and (Observable)Gauge, so that services can record pool statistics and saturation.

### R4: Each signal has its own transport and must survive failures

| Signal | Transport | Failures it MUST tolerate |
|---|---|---|
| Logs | stdout → host file (rotated) → file collector (DaemonSet) → log pipeline → search index | Collector crash, pipeline backpressure, full Elasticsearch disks |
| Metrics | One egress path per platform (see Decisions): Prometheus **scrapes** an endpoint, OR the SDK **pushes OTLP** to a collector. Both end in the separate long-term store (R5) | Collector or scraper restart, network blip |
| Traces | SDK → OTLP gRPC → OTLP collector → trace store | Collector restart, sampling gaps |

- **SDK queues:** size queues and timeouts so that a normal collector outage of about 30 s loses nothing in a load test. The in-memory queue still drops data on a restart, when it is full, under backpressure and on an export timeout. So expose drop and backpressure metrics. Events that must not be lost (audit, security, incident-critical) take a durable, unsampled path, not this best-effort queue.
- **Tail sampling cannot undo head sampling.** Tail sampling runs in the collector, after spans arrive. A span that head sampling dropped in the SDK never gets there and is lost.
  - Combine both only if your cost model accepts that loss. A service that uses only head sampling (1–10%) accepts it too.
  - If you must keep ALL errors and slow requests, do NOT use low-rate head sampling. Export at a high or near-full rate to a **tail-sampling collector tier**. If it has several collectors, route all spans of a trace to the same one by trace ID. A node-level collector can only forward spans, or make sampling decisions for traces that stay on that node.
- **Repeated log lines:** the logger MUST support rate limiting, for example the first N per second and then 1 in M, so that one noisy log line cannot flood the pipeline.
  - Group them by stable, low-cardinality keys: `service`, `event/error_class`, `route_template` or dependency, `lane/env`, `severity`. Then a local failure is not hidden in one global group.
  - Report how many lines were dropped, as a counter or a structured summary.
  - Only repeated lines may be dropped, never the first occurrence, a state change, or an audit or security event.
- Framework middleware MUST NOT write Info logs for the start and end of each request.

### R5: The long-term metrics store is not the scraper

The scraper (such as Prometheus) is a relay, not the source of truth. It writes through `remote_write` to a horizontally scalable long-term store (VictoriaMetrics, Mimir, Cortex or a managed equivalent). Dashboards and SLIs query that store.

### R6: The log schema is a contract

The platform MUST define one log schema and enforce it where the collector parses the logs. The required fields are documented, and services that emit malformed lines are flagged. Reference fields:

```
_ts, _datetime, _level, _msg, _stack,
_logid, _trace_id, _span_id, _trace_flags,
_service (a.k.a. _psm), _idc, _lane, _cluster, _pod
```

- Prefix domain-specific fields, for example with `app_*` or `biz_*`, so that they do not collide with the platform's fields. The parser maps the fields to types in the index, so that Kibana or its equivalent can filter by them.
- **For services that already exist,** log field names, metric labels and identity environment variables are a **migration contract**. A plain rename breaks every dashboard, alert and saved query that uses the old name. You MUST use an alias or write both names, move the consumers, and only then retire the old name. Never rename in place. Renaming is cheap only before adoption.

### R7: Alerts are actionable and reach an owner

- Page on SLIs when an SLO is at risk. Actionable alerts about capacity or an impending failure may use internal measurements. See `references/alerting-and-on-call.md`.
- **Severity:** P0 pages the on-call engineer immediately. P1 notifies a channel and is acknowledged within working hours. P2 goes into a digest.
- **Channels are fixed:** P0 and P1 go to a real-time channel that the on-call engineer MUST see (a chat platform with notifications and escalation), P2 to the digest. Email-only alerts are forbidden for P0.
- Every alert MUST link to a runbook entry. Without a runbook, an alert must not be P0.
- **The metric behind an alert must cover every place that should feed it.** Check this whenever an alert rule, an SLO, an alert annotation on a dashboard or a metric used by an alert policy is new or changed. A written note such as "alert on any increase" also triggers this check, but the check applies without one. List every place in the code that should feed the metric and verify that each is actually instrumented. Generate the list from a static registry or lint rule if possible, and ship it with the alert. The easiest place to miss is often the riskiest, such as the panic counter in a stream reader that parses untrusted bytes.
- Without the Prometheus AlertManager, the usual path is Grafana → webhook → chat platform. Tradeoffs: `references/alerting-and-on-call.md`.

### R8: SLIs and SLOs measure what users experience

- Define SLIs from the **user's perspective**, such as a request type's success rate or the latency of a user-visible action, not from internal counters. Every user-visible journey gets at least one availability SLI and one latency SLI.
- Prefer **good events / valid events**. Define valid first, then good, as Google's Art of SLOs does. (The SRE Workbook says good/total.)
- A latency SLI is the **share of valid requests that are faster than a threshold** (`count(latency≤T)/valid`): the denominator is the availability SLI's valid set, never raw total. It is NOT a percentile. P95 and P99 help on dashboards. An error-log counter helps with diagnosis, but it is not an input to an availability SLI.
- **What you cannot measure is a blind spot, not almost covered.** Register it: "cannot measure X because Y". Examples: a failure counter without an attempt count gives no error *rate*, and uncollected content hides changes in what users send. Then nobody on call relies on a signal that does not exist.
- Set SLO targets, error budgets and burn-rate alerts. The SRE Workbook tiers for a 30-day budget are: page 14.4× 1h/5m, page 6× 6h/30m, ticket 1× 3d/6h. Recalculate them for any other window. Each tier MUST evaluate its long AND short window together, and fire only when both burn above the threshold. The short window (about 1/12 of the long one) makes paging stop soon after the burn stops.
- An SLO whose error budget does not gate releases is decoration. See `references/sli-slo-design.md`.

### R9: Local development shows the same signals

- The default middleware MUST work locally: logs go to stdout, and traces and metrics are optional. Signals that exist only in production are a trap when you debug.
- Local development MAY do without the collector and rely on stdout. The transport rules apply only to staging and production.

### R10: Secrets are removed when a log line is written

- The logger MUST remove or hash known secrets (tokens, passwords, full PII such as ID and phone numbers) when it emits the line, not at ingestion. Logs are persistent, and a leaked secret cannot be recalled.
- Keep a list of header names that are masked in request logs. Headers that look like tokens are masked by default.

### R11: Client telemetry and remote configuration respect trust, privacy and their sinks

For CLIs, agents, desktop clients, SDKs and other long-lived client runtimes, telemetry and remote configuration are a control plane, not background noise.

- **Before you send or fetch,** check the privacy mode, workspace and session trust, account and authentication freshness, the provider path, and whether the user or organization has opted out. Nonessential traffic must not run when the local privacy level forbids it.
- **Sinks:** keep broadly accessible telemetry separate from privileged sinks. Mark PII fields explicitly or by type. Remove them before data goes to general stores, and remove them again before any free-form metadata is saved. Each sink has a kill switch that stops new sends, retries and backoff, not only the creation of new events.
- **Stale values:** how old a cached configuration or experiment may be depends on the risk. Non-critical decisions at startup or on a hot path may read a stale cache with safe defaults. Security, authorization, entitlement, safety and policy gates must wait for an in-flight authentication refresh, or fail closed if no fresh value exists. Never let a stale cached "allow" win over a newer denial, revocation, privacy opt-out or account switch.
- **When authentication, account, organization, trust or privacy changes,**
  - destroy or reinitialize remote-configuration clients whose headers or targeting cannot change
  - clear memoized values derived for the old principal, and ignore late callbacks from replaced clients
  - notify long-lived subscribers that baked configuration values into runtime objects
  - purge or invalidate saved telemetry queues and configuration caches, also on opt-out, logout or revocation.
- **Saved telemetry queues and configuration caches** must always be scoped by account, organization, workspace, provider path and privacy state, where these affect targeting or sending.
- **Remote-configuration payloads:** validate the shape. Reject an empty or malformed payload instead of overwriting a good cache with nothing. Replace the cached snapshot only after a complete, successful payload, and drop removed keys at the next successful refresh. Log experiment exposure once per session.
- **Failed exports** are best effort, but bounded: use an append-only queue if you need one, send in chunks, skip the remaining batches after an endpoint fails, back off with a retry limit and a drop policy. Set hard limits for queued events and bytes, a TTL, an overflow policy, and how the queue is compacted or dropped at startup. Flush on shutdown where possible, and keep failure context sanitized.
- **Diagnostics about browser login, token refresh, profiles, entitlements and account caches contain metadata only,** unless there is an explicit, consented support artifact.
  - Logs, metrics, traces and telemetry may carry by default: categorical state, grant and storage-backend class, retry and lock counters, bounded durations, a sanitized error class, and low-cardinality cache outcomes.
  - They must not carry: authorization codes, PKCE verifiers or challenges, access or refresh tokens, request or response headers, cookies, set-cookie values, device or user codes, full token-endpoint request bodies, raw profile or entitlement payloads, raw token or profile error bodies, account emails, stable user IDs, organization IDs, callback URLs that contain codes, local callback ports that identify a live listener, or provider response bodies.

### R12: Speech-input diagnostics contain metadata only

This covers microphones, speech-to-text and voice input that is used in or near a prompt.

- Raw audio, raw or interim transcripts, private vocabulary, workspace, branch and file names, and prompt-adjacent context hints and their values are never log fields, metric labels, trace attributes or free-form telemetry.
- Allowed are categorical state, bounded sizes and durations, redacted language and configuration IDs, capture and stream attempt counters, consent- and privacy-safe reason codes, and final-state names. Labels are low-cardinality and stay within the exact privacy, account and workspace context that allowed the feature.
- If support or debugging needs the raw audio or transcript, use an explicit artifact with consent, short retention, access auditing and a redaction review. It never goes to logs or metrics by default.

### R13: Local diagnostic, debug and error logs are support artifacts

For CLIs, agents, desktop clients and SDKs, these logs are privileged, not telemetry.

- **What may be in them:** default diagnostic APIs accept only typed metadata, such as event class, level, bounded duration, counts, size buckets, capability state, finality state and a redacted reason code. The following need an explicit support-artifact policy with consent, retention, access auditing and a separate sink: raw prompts, tool input or output, connector payloads, response bodies, stack traces, local paths, working directories, repository or project names, account and session IDs, credentials, environment names or values, and free-form errors.
- **Bind every local diagnostic sink to** privacy state, principal or account where available, workspace, trust state, debug or support mode, sink identity, the storage-location, retention and redaction policies, and the generations of its queue, writer and cleanup.
- **Untrusted input:** a log path, debug filter, category, event name or connector label from the caller is untrusted. Validate that the path stays inside its directory, or use an approved diagnostic directory. Keep categories low-cardinality and escape multi-line bodies. Filter syntax and category extraction must never become a privacy boundary.
- **Queues and writers:** limit the events that are queued before a sink is attached, and check them against the current privacy and support policy before you drain them. Attaching a sink twice must not replay or duplicate events. Buffered writers need a maximum count or size, an overflow order, a flush on shutdown, an idempotent dispose, and a visible sign of degraded diagnostics when it is unclear whether pending writes were saved.
- **Filters:** when a filter is active, messages without a category stay hidden. An invalid mix of includes and excludes must not silently show more, unless privileged support mode shows a visible warning.
- **Cap the size of every logged value.** A whole request or response body, a large blob, a deeply nested struct or an unbounded error chain can exhaust process memory, exceed the pipeline's line limit so that the line is truncated or dropped *downstream* without a trace, or dominate log cost.
  - **Where:** limit field count, nesting depth, field size and total size at **ingress**, where the value enters the log event, in the hot path and with few allocations. A limit that applies only late, such as in a regex redactor or `json.Marshal`, lets a huge value exhaust memory or CPU in every step before it.
  - **Order:** first remove secrets and PII, then cap. If you cap first, the pattern may no longer match, or a part of a secret is shipped. The redactor must be bounded and streaming. It must not load an entire unbounded, attacker-controlled value into a regex.
  - **How:** cap each field before serialization, at a boundary between UTF-8 code points, not at a byte offset. Never truncate the finished JSON line: that breaks the JSON and can lose required fields.
  - **Say so:** record a flag that the value was truncated, and its original length in bytes. Use the canonical schema's field if there is one, and otherwise a field with an `app_*` prefix. Do NOT invent a name that starts with `_`. The platform reserves that namespace and may remove or rename such a field, and the evidence would be lost.
  - **The whole event** needs a budget too, because many capped fields can still exceed the line limit. Enforce it **while you serialize**, as bytes accumulate, never by marshalling everything and measuring afterwards. On overflow, drop fields that are not required, or store them elsewhere with a reference. Always keep every required platform field **under its canonical name** from `references/log-schema-canonical.md`. Do not hardcode the names here.
  - **Exception:** never silently truncate audit or incident-critical content that must be complete. Send it over the durable path without truncation (R4), or store it elsewhere with a reference.

## Workflow

1. **Identity.** Confirm that the log ID is created at the edge and passed on at every hop, under one platform-wide header name, never a service's own. Confirm that OTel trace context propagates through HTTP, RPC and queues: look for `traceparent` in the framework's code, not in user code.
2. **Framework.** Open the module with the server options. Confirm that the chain attaches ctx_inject, metrics, tracing and recovery, that `NewServer()` or its equivalent is the only documented entry point (discourage building servers by hand), and that `/ping`, `/healthz` and `/readyz` or their equivalents are registered automatically.
3. **Transport.**
   - The collector has several replicas. Its pods and those of the log file collector are explicitly NOT in the mesh, by annotation or namespace, so telemetry does not depend on what it observes.
   - **With STRICT mTLS** in a namespace, applications in the mesh cannot reach a collector outside it. A policy on the collector's side does not help, because it has no sidecar. The decision belongs to the mesh side and to `platform-service-connectivity`: the caller's mTLS mode, the mesh egress configuration, or an exception that brings the collector into the mesh. That skill owns the mechanics (sidecar or ambient, PeerAuthentication, DestinationRule). Here, only require a declared exception with that owner.
   - The log file collector is a DaemonSet with hostPath access to the applications' log directory.
   - For processes that push OTLP, verify the size and timeout of the export queue and that drops are reported. Processes that are scraped have no such queue: verify the endpoint, target discovery, and `up` or scrape health.
4. **Storage and visualization.** Metrics have their long-term store (R5). Traces can be found by trace ID, and each signal type has its own retention. Logs are indexed at least by log ID and trace ID, and service and environment are required filters. The dashboard shows a service overview, latency by endpoint, error-budget burn and the busiest endpoints.
5. **SLIs, SLOs and alerts.** List the most important user journeys. For each, write one availability SLI and one latency SLI as concrete queries (PromQL or equivalent). Set targets and burn-rate alerts, each with a link to a runbook entry. Confirm that a P0 reaches a person on call in less than 1 minute.
6. **Evidence.** The work is not done until you have at least
   - an end-to-end trace, as a screenshot or equivalent: from the user request through all hops to the database and back, with log ID and trace ID visible
   - a dashboard screenshot with the service's QPS, latency, error rate and saturation
   - an alert dry run: trigger a fake threshold, and confirm that the chat message arrives and the runbook link works

## Decisions

- **An OTel collector, or a direct push to the backend?** A collector. A direct push loses batching, retries and central sampling control.
- **A DaemonSet or a sidecar to collect logs?** A DaemonSet for logs in files. A sidecar only for a path that you cannot standardize, because sidecars multiply with every pod.
- **Sample everything, or 1% at the head?** Low-rate head sampling (1–10%) saves cost. Keeping all errors and slow requests takes **tail** sampling (R4). Choose one model for each service and do not claim both. Per-route sampling is fine for known noisy paths.
- **Scrape or push metrics?** Each platform chooses ONE way, and every process uses it. A Prometheus platform may default to **scraping**, which gives you `up`, target health and service discovery. An OTel-first platform, or one with workers, jobs and runtimes that cannot be scraped, may default to **OTLP push** to a collector. Do not replace a working pull setup just to push. A process sends a metric one way; during a migration it may write both, but only with separate pipelines, different metric names or a deduplication plan.
- **A new metric label?** First state its cardinality. If its maximum value count × the number of series is over 1e6, refuse, and use an exemplar trace.
- **Alert on the symptom or the cause?** Prefer user-visible symptoms. Warnings about capacity or an impending failure follow R7.

## Verify before you call it done

1. **The framework:** its default options contain all four middleware, unconditionally (R2).
2. **A live request:** send one synthetic request and take the log ID from the response header. A search for it in the logs shows all hops. The trace ID in one of those lines opens the whole trace, with more than one span and the same log ID on all of them, and the service dashboard shows the QPS increase.
3. **An alert:** the dry run of workflow step 6 passes for a burn-rate threshold.
4. **Labels:** list all metric labels, and confirm that none is unbounded.
5. **Telemetry or remote configuration of a client or agent:** check every item of R11, above all trust before authentication, and the purge of caches and queues on opt-out, logout and account switch.

If a check fails, the work is interim, not done.

## When you edit this skill

Keep it general: leave out repository and service names, internal hostnames, IPs, DNS names and namespaces, business terms, business-specific header names, registry URLs and cloud-provider artifact paths. Search this page and its references for them: any hit means the edit is not done. Common conventions are fine: PSM-style identity (`<owner>.<class>.<env>`), OTel semantic conventions, the baseline labels and `_`-prefixed log fields.

## References

- `references/obs-stack-architecture.md`: the topology of the components, replicas, and what stays out of the mesh.
- `references/log-correlation-recipe.md`: passing the IDs through HTTP, RPC and queues.
- `references/metrics-conventions.md`: baseline labels, cardinality limits, naming, and instrument choice.
- `references/sli-slo-design.md`: SLIs from user journeys, SLO targets, error budgets and burn-rate alerts.
- `references/alerting-and-on-call.md`: alerts without the Prometheus AlertManager, delivery to a chat platform, and runbooks.
- `references/framework-middleware-checklist.md`: the order of the four middleware, and commands to verify them.
- `references/log-schema-canonical.md`: the fields with their types, the index lifecycle (ILM) policy, the Filebeat configuration, files or stdout, DaemonSet or sidecar, and separate backends for online and offline use.
- `references/infra-component-deployment.md`: sizing, high availability, retention and mesh injection for the observability components, binding external services, cleaning up verbose logs, and restoring telemetry stores from snapshots.
