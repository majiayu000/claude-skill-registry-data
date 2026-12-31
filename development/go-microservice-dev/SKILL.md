---
name: go-microservice-dev
description: "Write or refactor Go services, APIs and CLIs. Triggers: Kitex, Hertz, protobuf, Wire, GORM, MQ, errgroup, 用 Go 写接口, 用 Go 写个命令行工具, 拆 Go 大文件. Service design or refactor → software-architecture."
---

# Go Microservice Dev

Use this skill to implement new backend products and services in Go. Adapt to the repository in front of you; the workflow itself does not depend on any earlier codebase. After code/test edits, self-check and invoke `code-review` automatically before completion.

## Skill Routing

- Use this skill for implementation, scaffolding, code generation, handlers, RPC methods, the data access layer (DAL), Redis, message queues (MQ), jobs, external clients, dependency injection (DI) and tests.
- Use `product-rd-workflow` first if the request is to deliver a product or feature end to end, turn a product idea into an implementation plan, run a release workflow, coordinate more than one skill, write a bug postmortem, or make a lasting process improvement.
- Use `defect-diagnosis` first if the task is to reproduce, isolate, instrument, fix or verify a backend defect, regression, repeated failure, review finding or failing test, or to find its root cause.
- System design, service boundaries, contract strategy, storage ownership, reliability design, or architecture review without code changes must go to `software-architecture`.
- Use `testing-strategy` if the main question is which layer should prove the behavior: unit, integration, contract or E2E. Then return here for the implementation in Go.
- Use `test-artifact-management` if the user wants structured test cases written from a requirements document or the code before implementation begins, or asks about the test report.
- Use a skill written for one codebase only if the task is explicitly about an existing legacy or workspace repository.
- The references here turn an architecture that is already chosen into code, tests and generated artifacts. If a change still needs a choice of ownership, security model, source of truth or release governance, apply `software-architecture` first.
- If the work involves any of these risks, apply the high-risk resilience gates of `product-rd-workflow` and let `testing-strategy` design the test layers: money, billing, quotas, permissions, isolation of tenant or user data, high-impact AI, repeated writes, async finality (whether async work reaches one final state), or incidents that must be explained afterwards.
- When a change can alter what a client renders or which state, action, or decision path it offers—including strings/templates/config/flags and API/event/schema fields, enums, status/progress, permission/capability signals, defaults, or result shapes—load `../product-ui-ux-design/references/delivery-contract.md`, create the applicable full or lightweight record in that contract, and follow its canonical consumer-universe classification, design/test/client handoffs, and terminal-status rules.
- For that record, this skill returns only its `producer_record` delta: immutable binding, identity of the build/schema/config artifact, exact command/environment, and API/event/log/output observation.
- For a standalone Go CLI, this skill owns how the parser and the libraries are implemented in Go. Any change to a user-facing command tree, subcommand, flag/default/action path, help/output/exit behavior, confirmation, progress, or recovery path also loads `terminal-cli-dev`, which owns the terminal contract and its UI/UX/testing handoff. Only an internal refactoring of the parser that is proven to keep all user-visible behavior may skip that skill.

## Generalization Discipline

- Work in the repository in front of you. Do not bring in product terms, service names, package paths, provider names, IDs, dashboards or the habits of one organization from earlier codebases.
- Turn a pattern from one domain into a reusable mechanism: the shape of a handler, the evolution of a contract, the repository pattern, a transaction boundary, a strategy for cache keys, idempotency, a job lease, configuration, observability or a test style.
- If a pattern works in only one product domain, discard it; do not turn it into a rule.
- If patterns conflict, choose the safer general default: explicit contracts over hidden conventions, database constraints over correctness that rests only on a cache, typed configuration over ad hoc strings, idempotent consumers over consumers that only retry, and, by default, focused unit tests over tests that need live infrastructure. Auth, permission and data-integrity paths fail closed.
- Combine two patterns only if neither is tied to a product and together they make the implementation less ambiguous; otherwise keep the simpler rule.
- When you add or change lasting guidance for Go, check whether the lesson is general practice for backend services. If so, decide whether `python-service-dev` and `nodejs-service-dev` need it too, or whether it belongs in a shared workflow skill instead. Even if the lesson is only about Go, record a decision for each of these two skills (`update`, `unchanged` or `route-to-shared`); do not leave one unexamined. If the rule depends on Go tooling, protobuf/Kitex/Hertz, Go concurrency or the layout of Go packages, keep it here and do not force a matching rule on Python or Node.js.
- Example: one project formats its Redis keys inline, and another wraps them in typed builders. Implement typed builders, and do not keep the inline formatting as a reusable pattern.

## Development Workflow

Before you edit code, generated files, migrations, configuration or tests, analyze and plan enough that the change can be reviewed. How much planning you need depends on the risk:

- A simple, low-risk change in one package can have a short inline plan.
- Work needs an explicit plan if it changes more than one file, data or a schema, or async behavior; if its effect is visible through a contract; if it is a release, a bug fix, or work on a branch or MR; or if its risk is high or unclear. Before the first edit, the plan must list the task breakdown, acceptance checks, verification commands, rollback or stop conditions, and named handoffs to the skills for architecture, testing or diagnosis.

The agent contracts in the repository (`AGENTS.md` at the root and in source directories) are part of the delivery contract. If a change affects a stable boundary, a generated surface, a workflow or a directory-level rule, update the nearest contract in the same MR, and keep the `AGENTS.md` coverage in sync, as the spec / repo-contract sync gate of `product-rd-workflow` requires (tooling: `references/developer-tooling-patterns.md`).

1. Find out what kind of service this is.
   - Is it an HTTP API, an internal RPC service, a worker or consumer, a scheduled task, a command-line tool or a shared library?
   - Find the nearest `go.mod`, the service entrypoint, the configuration files, the IDL, the generated code, the DI setup and the test commands.
   - Check whether fast unit tests are separate from integration tests that need infrastructure.

2. Start from contracts and data.
   - Update the protobuf IDL before you change the shape of a request or response.

3. Keep the layers separate.
   - Transport layer: protocol mapping, validation, auth context, response mapping.
   - Application/service layer: use-case orchestration and transactions.
   - Domain layer: domain rules and invariants.
   - Infrastructure layer: DB, Redis, MQ, RPC/HTTP clients, object storage, third-party APIs.
   - Generated code: never edit it by hand, unless you are explicitly repairing generated output.

4. Wire up dependencies explicitly.
   - Constructors should declare what they need.
   - Prefer small interfaces at boundaries where tests or adapters matter.

5. Verify at the right scope.
   - Run focused unit tests for changed packages.
   - When you write the test code itself (structure, naming, smells, fixtures, behavior versus state, coverage, isolation, table-driven parameters), pick the matching section from the decision table in `testing-strategy/references/test-code-authoring-patterns.md`. A machine can decide some of the smells: conditional logic, sleeps, and tests without assertions. Turn on the lint rules that `testing-strategy/references/fitness-functions.md` §4.1.4 lists for Go (for example `forbidigo` for `time.Sleep` in tests), and review the test yourself for a smell that has no rule there.
   - Run integration-style tests of the wrappers for databases, Redis and MQ only if the environment is available.
   - If the repository has test cases (`test/cases/all.md`, `tc.Mark`, sidecar), apply **TC traceability**. If you remove symbols, methods, tests or packages, run the **import-graph deprecation checks**, which show whether anything still uses them. Read `references/quality-and-testing-patterns.md` for both.
   - If the inputs of the code generation changed, rerun it and the formatter.
   - Keep fast tests deterministic. Isolate tests that need live infrastructure, long sleeps, generated files or external credentials.

## Implementation Rules

- Pass `context.Context` through all external calls. Only a function that is and stays free of side effects may omit `ctx`: neither its body nor anything it calls makes an external call, starts a goroutine, touches the file system or the environment, uses the clock or random numbers, logs, or looks up a trace, a tenant or a feature flag. A mapper or helper that does any of this, or starts to do it later, takes `ctx`. Not every function needs `ctx`; whether it does depends on its behavior, not on its name.
- Set timeouts for RPC/HTTP/DB/Redis/MQ operations.
- Respect the deadline of an existing context if it is shorter than the local default timeout.
- Use one canonical error model and convert errors at transport boundaries.
- Add or keep the trace or log ID on inbound, outbound and async paths.
- Use read/write splitting for the database if the service stack provides it.
- Use transactions for multi-step writes inside one database.
- Keep GORM, sqlx and raw SQL inside DAL or repository modules. Handlers and application services should call intent-revealing repository methods; they should not build queries themselves.
- Treat MQ delivery as at-least-once; consumers must be idempotent.
- Treat retries of a write as unsafe by default. Add an automatic retry only if the operation has a durable idempotency key, a unique constraint, a state machine, a dedupe table or equivalent proof, and test how it behaves on a duplicate submission, callback or MQ message and on a job restart.
- For money, quotas, entitlements, permissions, isolation of tenants or users, privacy and sensitive state changes: if anything is uncertain, fail closed and return the canonical error before any side effect.
- On high-risk paths, do not fill in a default for a missing tenant, actor, subject or resource scope. Reject the request before any side effect, unless the code is an explicit bootstrap, seed or maintenance path with separate approval.
- Give every Redis lock a unique value, and release it with compare-and-delete.
- Keep configuration typed and specific to each environment.
- Keep generated code reproducible, with documented commands.
- When you update shared dependencies, or tag a repository with more than one module that uses a local `replace`, read `references/release-ops-patterns.md`.

## Reference Loading

- When you audit this skill or derive it again from its sources, read `references/source-evidence-map.md` for its sources, the limits of the current extraction, and what was kept, merged or discarded.
- For feature implementation steps, read `references/feature-playbook.md`.
- For generated code, DB, Redis, MQ, and testing patterns, read `references/engineering-patterns.md`.
- For reliability, context, error handling, async jobs, and external calls, read `references/reliability-patterns.md`.
- For service setup, codegen commands, DI wiring, and test-target hygiene, read `references/scaffold-and-codegen.md`.
- For protobuf/IDL implementation, field numbering, enum/message patterns, generation commands, and compatibility tests, read `references/protobuf-contract-patterns.md`.
- For secret clients, service discovery clients, object storage, external HTTP clients, bounded concurrency, and dependency adapters, read `references/dependency-client-patterns.md`.
- For handler/service/DAL feature work, validation, transactions, pagination, and side effects, read `references/domain-feature-patterns.md`.
- For data access, local/Redis cache, locks, idempotency, and query design, read `references/data-access-patterns.md`.
- For public API auth, external app credentials, authorization-scope checks, callback verification, and audit behavior, read `references/public-api-integration-patterns.md`.
- For HTTP gateway handlers, generated route files, middleware hooks, request binding, response mapping, and generated HTTP clients, read `references/http-gateway-client-patterns.md`.
- For release-facing code, deployment config, health endpoints, canary checks, traffic config, approval tasks, and operations notifications, read `references/release-ops-patterns.md`.
- For test strategy, fakes/mocks, traffic replay, generated-output tests, and CI quality gates, read `references/quality-and-testing-patterns.md`.
- For cross-stack unit/integration/E2E test layer selection, fixtures, flake control, and CI gate design, use `testing-strategy`.
- For runtime middleware, context propagation, service discovery clients, logs, metrics, tracing, and request/response logging controls, read `references/observability-implementation-patterns.md`.
- For DDL-first DB implementation, generated models/DAL, sharding-safe queries, migrations, and transaction tests, read `references/db-schema-and-dal-patterns.md`.
- For Redis clients, key builders, local/distributed cache, CAS scripts, locks, rate limiting, counters, and task queues, read `references/redis-cache-lock-patterns.md`.
- For spreadsheet, CSV, file import/export jobs, row validation, slice processing, and error reports, read `references/bulk-import-export-patterns.md`.
- For durable task state machines, allowed transitions, duplicate delivery, retries, and terminal-state behavior, read `references/state-machine-task-patterns.md`.
- For MQ consumers, producers, typed payload decoding, dynamic activation, pre-handling, retry/drop behavior, and latency alerts, read `references/mq-consumer-patterns.md`.
- For audit logs, history records, redaction, async writes, and query APIs, read `references/audit-history-patterns.md`.
- For dynamic config schemas, rule validation, condition evaluation, routing, and rollout ratios, read `references/config-rule-routing-patterns.md`.
- For replay, shadow execution, response comparison, diff scoring, and replay result storage, read `references/replay-comparison-patterns.md`.
- For bounded concurrency, batch jobs, replay/shadow workers, DB performance guards, and stuck-task repair, read `references/performance-capacity-patterns.md`.
- For webhook or notification clients, templates, async delivery, retries, and alert throttling, read `references/notification-patterns.md`.
- For generated spreadsheets, PDFs, CSVs, reports, object upload, and download artifacts, read `references/artifact-generation-patterns.md`.
- For canonical errors, response builders, error wrapping, validation errors, and transport mapping, read `references/error-contract-patterns.md`.
- For developer CLIs, generators, DDL-to-model generation, generated file safety, and command tests, read `references/developer-tooling-patterns.md`.
