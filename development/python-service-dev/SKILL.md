---
name: python-service-dev
description: "Write or change Python code: APIs, jobs, CLIs. Load before reading code. Triggers: FastAPI, Django, Celery, 迁移, 队列, pytest 命令, 用 Python 写个命令行工具, Python 文件/类/函数内部重构. Service design or refactor → software-architecture."
---

# Python Service Dev

Use this skill to implement backend products in Python: services, microservices, AI-service hosts, workers, packages and batch tools. For a new product, implement the smallest deployable unit or package that ownership, data boundaries, runtime isolation, scaling, release cadence and rollback needs justify. Adapt to the repository in front of you; the workflow itself does not depend on any earlier codebase. After code/test edits, self-check and invoke `code-review` automatically before completion.

## Skill Routing

- Use this skill for Python implementation, scaffolding, handlers/routes/views, schemas, services, microservices, repositories, migrations, Redis, queues, workers, clients for external or other internal services, configuration, observability, packaging and tests.
- Use `product-rd-workflow` first if the request is to deliver a product or feature end to end, turn a product idea into an implementation plan, run a release workflow, coordinate more than one skill, write a bug postmortem, or make a lasting process improvement.
- Use `defect-diagnosis` first if the task is to reproduce, isolate, instrument, fix or verify a backend defect, regression, repeated failure, review finding or failing test, or to find its root cause.
- System design, service boundaries, contract strategy, storage ownership, reliability design, or architecture review without code changes must go to `software-architecture`.
- Use `testing-strategy` if the main question is which layer should prove the behavior: unit, integration, contract or E2E. Then return here for the implementation in Python.
- Use `test-artifact-management` if the user wants structured test cases written from a requirements document or the code before implementation begins, or asks about the test report.
- Use `llm-inference-integration` to design inference, RAG, prompts, model routing, evaluation, replay, token cost and batch inference. Return here to implement the Python API, worker, adapter, persistence and observability.
- Use `go-microservice-dev` for Go services. Do not load the Go rules for Python work, unless the task is explicitly about a cross-language contract or the integration of a generated client.
- Use a skill written for one codebase only if the task is explicitly about an existing repository.
- If the work involves any of these risks, apply the high-risk resilience gates of `product-rd-workflow` and let `testing-strategy` design the test layers: money, billing, quotas, permissions, isolation of tenant or user data, high-impact AI, repeated writes, async finality (whether async work reaches one final state), or incidents that must be explained afterwards.
- When a change can alter what a client renders or which state, action, or decision path it offers—including strings/templates/config/flags and API/event/schema fields, enums, status/progress, permission/capability signals, defaults, or result shapes—load `../product-ui-ux-design/references/delivery-contract.md`, create the applicable full or lightweight record in that contract, and follow its canonical consumer-universe classification, design/test/client handoffs, and terminal-status rules.
- For that record, this skill returns only its `producer_record` delta: immutable binding, identity of the build/schema/config artifact, exact command/environment, and API/event/log/output observation.
- For a standalone Python CLI, this skill owns how the parser and the libraries are implemented in Python. Any change to a user-facing command tree, subcommand, flag/default/action path, help/output/exit behavior, confirmation, progress, or recovery path also loads `terminal-cli-dev`, which owns the terminal contract and its UI/UX/testing handoff. Only an internal refactoring of the parser that is proven to keep all user-visible behavior may skip that skill.

## Generalization Discipline

- Work in the repository in front of you. Do not bring in product terms, service names, package paths, provider names, IDs, dashboards or the habits of one organization from earlier codebases.
- Turn a pattern from one domain into a reusable mechanism: the shape of a route, schema validation, the boundary of a repository or unit of work, the scope of a transaction, a strategy for cache keys, idempotency, a job lease, a config object, trace context, a fake client or a test style.
- If a pattern works in only one product domain, discard it; do not turn it into a rule.
- If patterns conflict, choose the safer general default: explicit schemas over dicts, typed settings over ad hoc reads of the environment, reviewed migrations over blind autogeneration, bounded async concurrency over an unbounded `gather`, dependency injection over clients created at import time, and, by default, focused pytest tests over tests that need live infrastructure. Auth, permission and data-integrity paths fail closed.
- When you add or change lasting guidance for Python, check whether the lesson is general practice for backend services. If so, decide whether `go-microservice-dev` and `nodejs-service-dev` need it too, or whether it belongs in a shared workflow skill instead. Even if the lesson is only about Python, record a decision for each of these two skills (`update`, `unchanged` or `route-to-shared`); do not leave one unexamined. If the rule depends on Python tooling, FastAPI/Flask/Django, Pydantic, asyncio, pytest or the layout of Python packages, keep it here and do not force a matching rule on Go or Node.js.

## Development Workflow

Before you edit code, generated files, migrations, configuration or tests, analyze and plan enough that the change can be reviewed. How much planning you need depends on the risk:

- A simple, low-risk change in one package can have a short inline plan.
- Work needs an explicit plan if it changes more than one file, data or a schema, or async behavior; if its effect is visible through a contract; if it is a release, a bug fix, or work on a branch or MR; or if its risk is high or unclear. Before the first edit, the plan must list the task breakdown, acceptance checks, verification commands, rollback or stop conditions, and named handoffs to the skills for architecture, testing or diagnosis.

The agent contracts in the repository (`AGENTS.md` at the root and in source directories) are part of the delivery contract. If a change affects a stable boundary, a generated surface, a workflow or a directory-level rule, update the nearest contract in the same MR, and keep the `AGENTS.md` coverage in sync, as the spec / repo-contract sync gate of `product-rd-workflow` requires.

1. Find out what kind of project this is.
   - Find the nearest `pyproject.toml`, the lockfile, the package root, the app entrypoint, the framework app, the settings, migrations and tests, and the documented commands.
   - Is it an HTTP API microservice, an internal microservice, a worker, a service for scheduled jobs, an SDK or package, a CLI, an AI-service host or a batch tool?
   - Check whether markers separate unit, integration, contract, API, E2E and live-infrastructure tests.

2. Start from contracts and data.
   - Update Pydantic/OpenAPI, Django serializer/form, or protobuf/gRPC contracts before you change request or response behavior.
   - Define the changes to ORM models and migrations before you write repository code.

3. Keep the layers separate.
   - Transport layer: framework mapping, validation, auth context, response mapping.
   - Application/service layer: use-case orchestration and transactions.
   - Domain layer: rules and invariants.
   - Infrastructure layer: DB, Redis, MQ, HTTP clients, object storage, inference clients.
   - Generated code: never edit generated clients or protobuf output by hand. Migration files are source code that can be reviewed.

4. Wire up dependencies explicitly.
   - Constructors and dependency providers should declare what they need.
   - Prefer small interfaces or protocols at boundaries where tests or adapters matter.
   - If clients need fakes, keep the dependency graphs of production and tests separate.

5. Verify at the right scope.
   - Run focused pytest tests for changed packages.
   - When you write the test code itself (structure, naming, smells, fixtures, behavior versus state, coverage, isolation, parameterization), pick the matching section from the decision table in `testing-strategy/references/test-code-authoring-patterns.md`. A machine can decide some of the smells: conditional logic, sleeps, and tests without assertions. Turn on the lint rules that `testing-strategy/references/fitness-functions.md` §4.1.4 lists for Python (for example Ruff `TID251` banning `time.sleep`), and review the test yourself for a smell that has no rule there.
   - Run async tests with the repository's configured `pytest-asyncio` mode.
   - Run integration tests only if the services and credentials they need are available.
   - **TC traceability and the deprecation cascade** are mandatory if the repository has test cases (`test/cases/all.md`). Before you add a test, check which test cases are already covered. Before you delete a test, run the steps that show whether the code it tests still has callers. The details (registering markers, searching for coverage, the four-step deprecation cascade, the limits with dynamic imports) are in `references/testing-and-quality-patterns.md` (TC Traceability And Deprecation Cascade).
   - Run ruff, mypy or pyright, the formatter, and the checks for code generation and migrations if the repository uses them.
   - Keep fast tests deterministic. Put tests that need live infrastructure, long sleeps, generated files or external credentials behind markers.

## Implementation Rules

- Validate inputs at framework boundaries.
- Use typed Pydantic or framework schemas for public APIs.
- Pass the request or trace context through external calls where the stack supports it. Only a function with no side effects at all may omit it: neither its body nor anything it calls makes an external call, starts a task, touches the file system or the environment, uses the clock or random numbers, logs, or looks up a trace, a tenant or a feature flag. A mapper or helper that does any of this, or starts to do it later, takes the context. Whether it needs the context depends on its behavior, not on its name.
- Set timeouts for HTTP/DB/Redis/MQ/inference calls.
- Respect cancellation and request deadlines in async code.
- Do not block the event loop with sync clients, CPU-heavy processing, large file I/O, or GPU work.
- Use SQLAlchemy/Django transactions for multi-step writes inside one database.
- Keep SQLAlchemy, SQLModel, the Django ORM and raw SQL inside repository or data-access modules. Routes, views and business services should not have SQL or ORM queries scattered through them.
- Treat queue delivery as at-least-once; consumers must be idempotent.
- Treat retries of a write as unsafe by default. Add an automatic retry only if the operation has a durable idempotency key, a unique constraint, a state machine, a dedupe table or equivalent proof, and test how it behaves on a duplicate submission, callback or queue message and on a job restart.
- For money, quotas, entitlements, permissions, isolation of tenants or users, privacy and sensitive state changes: if anything is uncertain, fail closed and return the canonical error before any side effect.
- On high-risk paths, do not fill in a default for a missing tenant, actor, subject or resource scope. Reject the request before any side effect, unless the code is an explicit bootstrap, seed or maintenance path with separate approval.
- Give every Redis lock a unique value, and release it with compare-and-delete.
- Keep configuration typed and specific to each environment.
- By default, use fakes or mocks for external clients in pytest. Test against live dependencies only in explicit integration gates.
- For high-risk user-visible operations, synchronous or async, read `references/state-machine-task-patterns.md`.
- For registering a service, serving a model or starting a worker (be ready before you register; shut down within a time limit), read `references/ai-service-wiring-patterns.md`.
- For runtime configuration, readiness, entrypoints and rollback controls that matter to a release, and for release gates that need live infrastructure, read `references/testing-and-quality-patterns.md`.

## Reference Loading

- When you audit this skill or derive it again from its sources, read `references/source-evidence-map.md` for its sources, the limits of the current extraction, and what was kept, merged or discarded.
- For feature implementation steps, read `references/feature-playbook.md`.
- For project layout, package roots, uv/poetry/pip, import mode, and tooling, read `references/project-structure-and-tooling.md`.
- For FastAPI, Flask, Django, routes/views, dependencies, and app factories, read `references/web-framework-patterns.md`.
- For Pydantic/OpenAPI/schema validation, protobuf/gRPC handlers or adapters, manual population of generated DTOs, and generated clients, read `references/schema-and-validation-patterns.md`.
- For public API implementation, partner app auth, signature verification, callback handling, authorization scope, and API security tests, read `references/public-api-security-patterns.md`.
- For SQLAlchemy/Django ORM, Alembic, migrations, repositories, and transactions, read `references/sqlalchemy-and-migrations-patterns.md`.
- For asyncio, blocking work isolation, concurrency limits, and cancellation, read `references/async-and-worker-patterns.md`.
- For Redis, cache, locks, idempotency, counters, and rate limits, read `references/redis-cache-lock-patterns.md`.
- For Celery/RQ/arq, queues, scheduled tasks, and job execution, read `references/background-job-patterns.md`.
- For durable task state machines, status transitions, leases, terminal states, and scheduled repair jobs, read `references/state-machine-task-patterns.md`.
- For audit logs, operation records, resource history, and change tracking, read `references/audit-history-patterns.md`.
- For notification delivery, operator alerts, outbound webhooks, and realtime client channels, read `references/notification-patterns.md`.
- For replay jobs, shadow execution, response comparison, and migration verification, read `references/replay-comparison-patterns.md`.
- For external HTTP clients, SDKs, generated clients, service discovery, and dependency adapters, read `references/dependency-client-patterns.md`.
- For errors, exception mapping, response envelopes, and validation errors, read `references/error-handling-patterns.md`.
- For logs, metrics, traces, health checks, and instrumentation, read `references/observability-implementation-patterns.md`.
- For pytest, async tests, fakes, fixtures, markers, ruff, mypy/pyright, and CI gates, read `references/testing-and-quality-patterns.md`.
- For Python API/worker wiring around LLM/RAG/inference systems, read `references/ai-service-wiring-patterns.md`.
- For import/export, backfill, repair scripts, generated artifacts, and batch reports, read `references/batch-and-artifact-patterns.md`.
