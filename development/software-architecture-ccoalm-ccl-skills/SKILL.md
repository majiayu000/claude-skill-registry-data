---
name: software-architecture
description: "Design service, CLI and desktop-host architecture. Triggers: 后端架构怎么设计, 分层与模块, Kafka 消费与重试, Go/Python/Node.js/TypeScript 服务重构, 微服务怎么拆, 数据归属, 领域模型, 多租户隔离, 分库分表, 扩容, RPC 接口定义. One file or function → its dev skill."
---

# Software Architecture

Use this skill to design, review, or explain the architecture of services, command-line tools, and the host processes of desktop applications, before you change code: modules and boundaries, contracts, data and state ownership, runtime model, and the tradeoffs between them. It fits any product. Never assume an existing repository, service identifier, package path, database, or legacy layout.

## Routing

- **Use for** architecture decisions on Go, Python, Node.js/TypeScript, or cross-stack programs, whether or not they serve requests: the modules inside one program, service decomposition (microservice, modular monolith, worker, script, package), API/RPC contract shape, storage ownership, async/worker/job design, reliability, service-side observability, release readiness, and platform boundaries. A request to refactor a whole service that does not narrow it to some part ("重构这个服务", "refactor this service") starts here, not in an implementation skill.
- **Not for** a local DTO field, component-local state, work inside an already-chosen design, or a localized refactor, such as one file or class (某文件/某类). Those, and every request to implement, modify, scaffold, generate, or test code, go to the stack's dev skill: `go-microservice-dev`, `python-service-dev`, `nodejs-service-dev`.
- Use `product-rd-workflow` first when the request spans product shaping, architecture, implementation, review, release, and lessons learned; a refactor that is delivered in several stages or across modules goes back to it. If the risk concerns money, billing, quota, permissions, isolation of tenant or user data, privacy, high-impact AI, repeated writes, the finality of async work, or the ability to explain an incident, start with `product-rd-workflow` and its high-risk resilience gate before you choose service boundaries or fallback behavior.
- Use `defect-diagnosis` first to reproduce, isolate, instrument, or find the root cause of a defect, regression, review finding, or failing test. Use `testing-strategy` first when the question is which unit, integration, contract, or E2E layer proves behavior; then return here for the architecture impact.
- Load one stack's defaults: the stack the service runs on. Read another stack's defaults only for explicit cross-language contract design. Use codebase-specific skills only when the task is explicitly about an existing legacy or workspace repository.
- This skill owns the **service-internal** view and exposes a fixed contract to the platform layer. When a decision touches the area of another skill, load that skill too:

| The decision involves | Also load | This skill keeps |
|---|---|---|
| Logs, metrics, traces, log-id propagation, dashboards, alerts, SLI/SLO | `platform-observability` | The service-side surface: fields the handler emits, middleware the framework attaches, health endpoints |
| Service mesh, discovery, mTLS, lane routing, retry/timeout/circuit-breaker policy, canonical RPC base struct | `platform-service-connectivity` | What the service exposes: framework default options, request metadata that conforms to the platform's definition, graceful shutdown |
| Environment/lane matrix, canary, promotion gates, rollback, secret distribution, dynamic vs static config, image build | `platform-release-engineering` | Service-side contracts: config schema, secret consumption, registration metadata |
| Inference, RAG, prompt, model routing, evaluation, replay, token cost, batch inference | `llm-inference-integration` | The service boundary that hosts or calls those capabilities |
| Web, mobile app, or mini-program client structure | `web-react-dev`, `app-cross-platform-dev`, `miniapp-product-dev` | The server contract those clients consume |
| CLI or terminal command contract | `terminal-cli-dev` | The modules and state inside the tool, and the service it talks to |

- The full service-vs-platform contract table for Go and for Python is in `references/service-design-rules.md` ("Platform boundary contract"). Platform-level questions (which mesh policy, which collector, which canary weight) route to the platform skills.
- References here define decision criteria, invariants, ownership boundaries, and acceptance checks; concrete code patterns, helper APIs, and test mechanics belong in the dev skills. When you change a rule that implementation must obey, name the downstream owner before the change lands: the stack's dev skill for code mechanics, `testing-strategy` for the test layer that proves it, the platform skills for runtime contracts, `product-rd-workflow` for gates between stages. Route the change through `skill-extraction-workflow`, and decide for each stack's part of this skill, references included, and for each dev skill whether to update it, or skip it with a reason.

## Method

Scale the plan to risk. A simple low-risk explanation can use a short inline plan. Work that spans several services, touches a contract that others see or data ownership, is part of a release, a branch or a merge request, or has high or unclear risk needs the full decision record of step 6 before edits or approval. Walk the steps in order and say which ones do not apply; each step's full wording is in the matching section of `references/service-design-rules.md`.

### 1. Boundary

- Identify user workflows, domain objects, external integrations, and lifecycle events; decide which capabilities are synchronous APIs, internal RPCs, async jobs, scheduled tasks, batch pipelines, or packages.
- Split into a separate deployable service only when ownership, scaling, data ownership, runtime isolation, deployment cadence, or rollback needs justify it, not because the domain has another noun. Otherwise a modular monolith, worker-only service, script, or package is valid; record the reason. A justified service names its owner, data source of truth, contract, runtime dependencies, inter-service auth, timeout/retry policy, deployment unit, and rollback boundary.
- Go and Python internal service calls use RPC/gRPC by default and may use HTTP when the contract specifies it; a Node.js/TypeScript service uses the transport its platform contract names. Internal HTTP meets the same discovery, auth, timeout, retry, observability, and contract-test bar as RPC.
- Layers are transport, application/service logic, domain logic, infrastructure adapters, generated contracts. Transport stays thin: auth, validation, request/response mapping, orchestration handoff. Shared libraries carry infrastructure concerns, never domain rules.
- When you decide on a boundary, the depth of layering, or the dependency direction, read the playbook for the service's stack before concluding: `references/go-architecture-playbook.md` for Go, `references/python-architecture-playbook.md` for Python, `references/node-ts-architecture-playbook.md` for Node.js/TypeScript.

### 2. Contracts

- Define the contract before implementation: globally unique service name first, then the contract source, the generated artifacts, and the business code. Request shapes, the response envelope (`code`/`message`/`data`, canonical in `platform-service-connectivity/references/http-response-envelope-contract.md`), and shared public fields live in the shared contract source.
- Every consumer — Go, Python, web, mobile, mini-program — derives from the same contract source. Do not fork IDL or generated artifacts per repository or per language, hand-write types that should be generated, or treat generated clients as a service's own source, except as a deliberate compatibility branch with owner, version, and deprecation plan.
- Shared cross-service DTOs, enums, status values, and metadata fields live in the contract or its generated artifacts. Private domain and persistence models stay inside the owning service and are converted at the transport or application boundary. Separate public API models from internal RPC models when external clients need stronger or different stability guarantees.
- Evolve additively: new fields, methods, endpoints, enum values; never break field numbers or response semantics. A platform-standardized metadata field's number, name, and type are part of what must stay compatible.
- For protobuf-backed HTTP, decide contract source, generated artifacts, and wire format separately, and classify it with the gate in `platform-service-connectivity/references/protobuf-http-contract-signals.md`; do not restate or widen its criteria.
- Some values come from a fixed set, such as an enum or a list of status codes. For each such value that crosses a service, storage, client, analytics, or generated-code boundary, name before implementation: the canonical owner, the shared location, where it is converted, what happens with unknown and default values, and how it is migrated, or how the debt of a local copy is paid off. If there is no shared location, approve a local definition as the fallback, and require every `finite-value-debt` marker to carry a task reference, owner, deadline, and reason.
- Keep a machine-checkable inventory of every externally reachable surface — HTTP routes, RPC methods, async subscriptions — and review new ones at the boundary. The inventory proves a surface was seen, **not** that it is authorized; auth, tenant isolation, and safe exposure each need evidence of their own. An unregistered route or consumer is a shadow surface.

### 3. Data and state ownership

- Each service owns its write model, schema, and migration path. Cross-service reads go through RPC/API or explicit read models, and two services never write to the same table.
- The relational database is the source of truth for transactional and auditable state. Use Redis for cache, locks, counters, idempotency windows, rate limits, and ephemeral coordination, not as durable truth. Define key scope, TTL policy, lock lease, rate-limit window, and idempotency lifetime as part of the design.
- Decide schema, indexes, unique constraints, migration path, and sharding keys before writing data-access code. Queries stay behind a DAL, repository, or unit-of-work boundary; transport and application layers do not build them. Generated migrations are drafts: review them before landing, and require human sign-off only before a destructive one runs on shared data.
- Before concluding on schema or migration design, read the reference for the service's stack: `references/go-data-modeling-and-migrations.md` for Go, `references/python-data-modeling-and-migrations.md` for Python; for Node.js/TypeScript read the Go page for schema, indexes, transactions, and migrations (its rules hold for any stack) and hand the data-access mechanics to `nodejs-service-dev`. When the decision is engine choice, HA, replicas, sharding, backup, or pooling, read `references/data-platform-architecture.md` first. When tenants share the system, read `references/multi-tenant-isolation.md` first.

### 4. Runtime and dependency contracts

- Config is typed and environment/lane-specific. High-risk feature flags and runtime config fail closed by default in production; local stubs and test defaults are visibly scoped and never implicitly enable anything in production. Secrets never live in code, config files, examples, tests, or generated clients.
- Every dependency client — DB, Redis, MQ, object storage, discovery, secret provider, external HTTP, inference — has explicit timeout, credential, observability, and test-substitution contracts. Serving-path budgets are separate from admin, migration, bootstrap, repair, and batch timeouts.
- Internal trust rests on workload identity, mTLS, signed service tokens, or an equivalent control, not network location. Context — trace/log id, lane, authorization and resource scope, deadline, auth subject — propagates through every sync and async path.
- Define the error contract once, then map transport, framework, worker, and dependency errors into it. Admission control (rate limits, concurrency limits, load shedding, backpressure, circuit breaking) is part of reliability design.
- Register for traffic only after readiness passes; readiness is externally observable; shutdown deregisters, drains, closes clients, and exits within a bounded time.
- Needing a capability does not mean adopting a framework. First define the smallest layer that satisfies it, and name the layer that actually provides it. If a framework default conflicts with what the service needs, split at the boundary, and record for each deferred capability whether it is closed, meaning fully provided. For example, deployment manifests alone leave graceful drain `not closed`.
- External dependency bootstrap needs an operability contract: which resources may be created automatically, which existing ones are only validated, which partial failures are repairable, which failures stop startup, and separate timeouts for administrative work and for serving requests.
- Long-running jobs need a first-class runtime model: lock scope, lease, max execution time, concurrency, retry policy, idempotency key, checkpoint/restart, and failure visibility.
- High-risk operations need a resilience contract: fail-closed policy, idempotency, durable status, reconciliation or repair path, trace propagation, a way for users and support to see what happened, and proof that every fallback still enforces authorization, tenant/user isolation, quota, audit, and retention. Context resolution rejects a missing tenant, actor, subject, or resource scope instead of defaulting; durable side effects need an audit or outbox record written atomically with them, or an explicit repair workflow.
- When the design publishes or consumes durable messages, read `references/event-driven-architecture.md` before concluding.

### 5. Generation, quality, and release readiness

- Generated code, generated clients, and generated routes are build output, never edited by hand. Generation commands are documented in the repo, portable, and free of developer-local absolute paths.
- Logs, metrics, traces, health/readiness endpoints, request ids, and safe debug exposure are part of the architecture. Package and runtime choices are reproducible: lockfile, dependency groups, lint/type/test commands, container entrypoint.
- Define deployment resources, process model, worker concurrency, canary/smoke checks, rollback, and migration order before launch.
- When comparing against a mature internal reference, list the gaps in platform capabilities, including partial ones, not source code to copy. A placeholder or README-only package is not implementation evidence; check nested repositories, non-default branches, and tags before calling a capability absent. Anything taken from internal repositories must pass the sanitization gate of `skill-extraction-workflow` before it lands.

### 6. Decision record

For anything beyond a low-risk explanation, the output states: assumptions, alternatives considered, tradeoffs, acceptance checks, verification evidence, rollback or migration path, and named handoffs to the implementation, testing, platform, or product-workflow owners. A new or migrated HTTP gateway/framework additionally needs a decision record that others can cite, with separate sections for capability justification, contract source, middleware order, generated artifacts, observability, and tests.

A design document also says how the service meets its runtime contract. Walk this list and answer each item in the document, or say why it does not apply:

1. Each call to an external dependency: its deadline or timeout, and how that deadline reaches the call (in Go, through `context.Context`).
2. Where each dependency client is constructed and how handlers receive it: built in startup or app-factory code and injected, with no network I/O at import time.
3. Where storage access sits: behind a DAL or repository boundary that handlers and transport code do not bypass.
4. The dependency direction: source dependencies point inward. Inbound adapters (handlers, consumers) call the service or domain layer, outbound adapters implement interfaces that layer owns, and that layer must not import the database driver, the HTTP framework, or a vendor SDK.
5. Where untrusted input is validated at run time, at the boundary that owns it.

The designer must settle everything that the design can settle, and not leave that work to the reader:

1. The document answers the design-time security questions from the requirement and the code. Do not ask the requester to answer them.
2. Give each open point a default and the reason for it. List separately only a point that the requester alone can answer, and say what changes if the answer differs. Do not end by waiting for a default to be confirmed.
3. A handoff names the next stage (implementation, testing, release), never a person or a role. Do not invent an approver, a reviewer, or a sign-off for the design that the request did not name. An approval this skill or the repository requires before a runtime action, such as a destructive migration on shared data, is part of the design and stays.

## When patterns conflict

- Prefer current contracts and requirements over old habits in the code.
- For auditable state, prefer a relational database over Redis alone as the source of truth.
- Prefer explicit schema/config contracts over reflection, hidden globals, untyped dictionaries, or conventions hidden in strings.
- Prefer idempotency and durably recording accepted work over designs that only retry.
- Prefer fail-closed for auth, permission, critical state transitions, and data-integrity paths; fail-open only for non-critical cache/telemetry paths when availability requires it.
- Combine patterns only when both are generic and complement each other. Otherwise keep the simpler product-agnostic rule.
- Keep only reusable mechanics. Do not copy product nouns, service names, package paths, provider names, environment names, IDs, dashboards, or organization-specific habits into the architecture.

## Stack defaults

Each section covers only what differs by stack. The full per-stack wording, including the platform contract tables, is in `references/service-design-rules.md`.

### Go

- Protobuf IDL is the default contract format, for RPC and optionally HTTP; ownership of the IDL is centralized, and business services import versioned generated artifacts. Repository layout does not change contract ownership.
- GORM is the default MySQL DAL for new services unless the repo already standardizes another query layer or the architecture records a deliberate alternative. GORM, sqlx, and raw SQL stay behind DAL or repository boundaries.
- Make dependencies visible with dependency injection or provider sets (Wire). Handlers never construct DB/MQ/RPC clients. Keep IDL, generated contracts, HTTP route generation, DB model generation, and DI generation explicit.
- All internal RPC clients go through a discovery/resolver abstraction; runtime wrappers give HTTP, RPC, and workers the same identity, registration, context propagation, metrics, timeout and circuit-breaker behavior, and safe debug exposure. `context.Context` carries correlation id, trace context, lane, and deadline through every hop.
- Dependency platform layers own SDK lifecycle, credentials, readiness, shared timeouts, close hooks, and test substitution; feature adapters own feature schemas, indexes, queries, object names, the meaning of event payloads, and repair semantics.
- RPC services own domain operations and internal contracts; background workers own event processing, retries, idempotency, and backfill/repair.
- Repository health checks can prove the contract boundary: they verify the IDL source location, generation command, generated package version, whether service code imports the generated contracts, and CI checks for breaking changes.
- Implementation owner: `go-microservice-dev`.

### Python

- Pydantic/OpenAPI is the default HTTP contract surface; framework-native schemas when the repository standard already exists. Protobuf/gRPC for RPC only when the integration requires it; protobuf as an HTTP contract source only for a documented cross-language consumer set, with owner, consumers, generated artifacts, compatibility policy, migration path, framework binding, and wire format recorded first.
- Choose FastAPI, Flask, Django, or another framework by request model, admin needs, async needs, ecosystem constraints, and team familiarity. Before you reuse a pattern, check what kind of code it comes from: only current, deployable service code sets the defaults for services.
- SQLAlchemy 2.x plus Alembic is the default for new relational services unless a deliberate alternative is recorded; Django ORM and migrations in Django services; SQLModel when chosen or already in use. New MySQL async services prefer `asyncmy`, sync services `mysqlclient`; never mix async drivers inside one service or replace a working driver only to match the default.
- Use async only when the call chain and libraries are truly non-blocking; isolate blocking CPU/GPU or sync I/O through workers, process pools, or `asyncio.to_thread`.
- Assemble clients and middleware in explicit app factories or startup code; no network I/O at import time, no import-time singletons or hidden global clients. Typed settings (Pydantic Settings or equivalent) fail closed when required production config is missing.
- In Django, keep framework conventions where they improve clarity, but do not hide domain rules in views, serializers, or settings side effects.
- AI/RAG service hosts separate service wiring from inference design, which belongs to `llm-inference-integration`.
- Implementation owner: `python-service-dev`.

### Node.js / TypeScript

- **Before you write a plan or a design, read `references/node-ts-architecture-playbook.md`.** You must not settle the structure from the bullets below alone: the page has the way to decide, the usual mistakes, and the checks for services, command-line tools, and desktop host processes. The document then answers these four questions, for the parts that the task adds or changes, and adds no part that neither the task, one of these answers, nor a rule on safety, limits, or data needs:
  1. the modules, each with its concept, its rules, and the modules it may depend on; for a restructuring, or a new program with more than a handful of modules, also the check in CI that compares this with the real imports;
  2. for each important thing its states as one value, and the one module that changes them; new knowledge about a thing extends that module and does not start a second one;
  3. for each operation with an effect outside the process, what a second caller, a cancellation, and the end of the process leave behind between its steps;
  4. what survives a restart, and where it is stored.
- First identify the existing runtime contract, and preserve it unless migration is explicit: supported and deployed Node.js release line, package manager and authoritative lockfile, ESM or CommonJS, and the JS/TS execution and type-check path. A move to another runtime (Bun, Deno) is a `product-rd-workflow` decision, not a drop-in swap.
- TypeScript types are erased at run time. Validate untrusted data with a runtime schema at the owning boundary, and keep a real type-check gate separate from execution.
- One event loop serves every request: keep callbacks short, bound fan-out, queues, retries, payloads, and buffering, and use streams with backpressure for large or unbounded data. Measured CPU-intensive work goes to a bounded `worker_threads` pool or a separate worker boundary, never the request path.
- Cancellation and deadlines propagate to the underlying work; a wrapper timeout that leaves work running is not cancellation. Request context (correlation, tenant, deadline) rides `AsyncLocalStorage` established at the owning boundary; if a value that matters for security cannot be read, because it is missing or there is no context, fail closed.
- Treat the outbound HTTP client as a bounded resource: pool size, layered timeouts, and response-body consumption are part of the dependency contract.
- Prefer explicit dependencies and startup wiring over mutable process-wide singletons. Do not add blanket retries, speculative caches, generic base layers, or process-level exception recovery without observed need and an owning contract.
- The Go and Python defaults above do not transfer: their RPC, storage, and code-generation contracts are stack-specific. Use the method, this section, the playbook, and the pages that the reference index names for Node.js/TypeScript. Most of these pages were written for Go: take their rules on contracts, states, data, and failure, and leave out what they say about goroutines, `pprof`, generated Go code, protobuf and gRPC details, fixed ranges of error codes, and panic recovery. Timeouts and retries are in the page on async work named at the end of this item. A Node.js process must not catch an unexpected exception and go on; it ends and is started again (`nodejs-service-dev/references/async-lifecycle-and-performance.md`).
- Implementation owner: `nodejs-service-dev`, which carries the mechanics (`nodejs-service-dev/references/runtime-and-project-contract.md`, `nodejs-service-dev/references/async-lifecycle-and-performance.md`).
- If you implement boundary types or runtime schemas, you must also load `typescript-dev` (`typescript-dev/references/type-design-and-boundaries.md`), which owns the type design and schema-to-type mechanics; this section decides where each boundary sits and which side owns the contract.

## Reference index

Read a page if it stands in the column of your stack or under "Shared". One exception: `service-design-rules.md` holds the full wording for Go and Python only, and its transport default does not apply to Node.js/TypeScript. All of them are directly under `references/`.

| Topic | Shared | Go | Python | Node.js/TypeScript |
|---|---|---|---|---|
| Full rule wording, platform contract | `service-design-rules.md` | | | |
| Boundaries, layering, dependency direction | | `go-architecture-playbook.md` | `python-architecture-playbook.md` | `node-ts-architecture-playbook.md` |
| Frameworks, scaffolding, DI | | `service-scaffold.md`, `developer-tooling-architecture.md` | `web-framework-boundaries.md`, `packaging-runtime-readiness.md` | |
| Contracts and schema evolution | | `protobuf-contract-architecture.md`, `http-gateway-architecture.md` | `api-contract-and-schema.md` | |
| Public API, callbacks, authorization scope | | `go-api-security-boundaries.md` | `python-api-security-boundaries.md` | `go-api-security-boundaries.md` |
| Errors, timeouts, retries | | `error-contract-architecture.md` | `reliability-and-error-contract.md` | `error-contract-architecture.md` |
| Data modeling and migrations | | `go-data-modeling-and-migrations.md` | `python-data-modeling-and-migrations.md` | `go-data-modeling-and-migrations.md` |
| Data platform: engines, HA, replicas, sharding, backup | `data-platform-architecture.md` | | | |
| Multi-tenant isolation | `multi-tenant-isolation.md` | | | |
| Event-driven boundaries, outbox, sagas, replay | `event-driven-architecture.md` | `mq-consumer-architecture.md` | | `mq-consumer-architecture.md` |
| Redis cache, locks, limits, idempotency | | `go-redis-cache-coordination.md` | `python-redis-cache-coordination.md` | `go-redis-cache-coordination.md` |
| Workflow and task state | | `go-workflow-state-architecture.md` | `python-workflow-state-architecture.md` | `go-workflow-state-architecture.md` |
| Concurrency, jobs, batch, bulk | | `bulk-workflow-architecture.md` | `async-execution-model.md`, `background-jobs-and-scheduling.md`, `batch-and-pipeline-architecture.md` | `bulk-workflow-architecture.md` |
| Config, secrets, dependency clients | | `dependency-platform.md`, `config-rule-routing-architecture.md` | `config-secrets-runtime.md` | `config-rule-routing-architecture.md` |
| Observability and operations | | `runtime-observability.md`, `ops-checklist.md`, `cross-cutting-concerns.md` | `observability-and-ops.md` | |
| Release, capacity, launch readiness | | `release-runtime-readiness.md`, `performance-capacity-architecture.md` | `packaging-runtime-readiness.md` | `performance-capacity-architecture.md` |
| Audit and history | | `go-audit-history-architecture.md` | `python-audit-history-architecture.md` | `go-audit-history-architecture.md` |
| Notifications and webhooks | | `go-notification-architecture.md` | `python-notification-architecture.md` | `go-notification-architecture.md` |
| Replay, shadow, comparison | | `go-replay-comparison-architecture.md` | `python-replay-comparison-architecture.md` | `go-replay-comparison-architecture.md` |
| Generated files and artifacts | | `artifact-generation-architecture.md` | | `artifact-generation-architecture.md` |
| LLM/RAG service boundaries | | | `ai-service-integration-boundaries.md` | |
| Where the rules come from, and how to extract them again | `method-grounding.md` | `go-source-evidence-map.md` | `python-source-evidence-map.md` | |
