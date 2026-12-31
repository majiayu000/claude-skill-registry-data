---
name: nodejs-service-dev
description: "Write or change Node.js code: APIs, workers, CLIs. Load before reading code. Triggers: Fastify, Express, NestJS, event loop, node:test 命令与 mock. Service design or refactor → software-architecture."
---

# Node.js Service Development

Use this skill to write or change Node.js services: handlers, middleware, adapters, workers, jobs, clients, command-line tools, the main process of an Electron application, runtime and toolchain setup, and focused tests for all of these.

- Code/test changes require self-checks; invoke `code-review` automatically before completion.

## Which other skills to load

- **TypeScript** → `typescript-dev`, which must be loaded together with this skill. It covers the language and the compiler: designing types, `tsconfig` and strictness, declaration files, type-aware linting and type checking. How Node.js runs TypeScript (type stripping, loaders, emitted JavaScript) and resolves modules at run time stays here.
- **A new capability or a multi-stage refactoring** → `product-rd-workflow`.
- **Architecture: the modules of a program, service boundaries, who owns data or state, or a redesign** → `software-architecture`, both its general method and its Node.js and TypeScript playbook, plus the `platform-*` skills that apply. This skill then covers the implementation in Node.js. Do not apply its Go or Python stack defaults to a Node.js service.
- **A defect** → `defect-diagnosis` first. Once the cause is verified, fix it here.
- **Tests:** `testing-strategy` decides on test layers, coverage, the scope of contract and E2E tests, and CI gates. Node.js runners, mocks, fixtures and commands stay here.
- **Command-line tools:** `terminal-cli-dev` owns what the user sees: commands, flags, output. The implementation stays here, even for a standalone tool: language-stack CLI implementation must not be routed back to `terminal-cli-dev`.
- **Logs, metrics and traces** → `platform-observability`.
- **Timeouts, retries and mTLS between services** → `platform-service-connectivity`.
- **Rollout and rollback** → `platform-release-engineering`.
- **Browser UI** → `web-react-dev`.
- **LLM, RAG or agent behavior** → `llm-inference-integration`.

Rules that apply to every language stay in the skill that already owns them.

**Bun and Deno** are not covered. Many services look the same there, but the runtime, packages, permissions and built-in APIs differ, and this skill has not been verified for them. You can reuse the rules about boundaries and lifecycle. Check anything specific to the runtime in its own documentation. Moving a service to another runtime is a decision for `product-rd-workflow`, not a drop-in swap.

## Workflow

### 1. Find out how the project works

Read the nearest `AGENTS.md`. Then look at `package.json`, the lockfile and the package manager's configuration, the files that pin the runtime version, `tsconfig*.json` or `jsconfig.json`, the build and test scripts, the deployment manifests, and the smallest relevant part of the source. Record:

- which versions of Node.js are supported, and which one is deployed
- the package manager, and which lockfile is authoritative
- ESM or CommonJS, JavaScript or TypeScript, how the code is run and how its types are checked
- the framework's lifecycle, the commands that verify a change, which external contracts will change, and what is out of scope

Keep these choices unless a migration is explicitly part of the task. Read [runtime-and-project-contract.md](references/runtime-and-project-contract.md) before you change any of them.

### 2. Define a narrow boundary, then implement it

Before you write code, define inputs, outputs, errors, cancellation, timeouts, idempotency and ownership. Keep established contracts unless the task changes them. Validate untrusted data at the boundary that owns it.

- **Do not block the event loop.** Keep callbacks and worker-pool tasks short. Set limits for concurrency, queues, retries, payloads and buffers.
- **Propagate cancellation and deadlines** to the underlying work. A wrapper that times out while the work keeps running is not cancellation.
- **Use streams with backpressure** for large or unbounded data. Use `worker_threads`, in a bounded pool, only for JavaScript that measurements show to be CPU-bound, not for ordinary async I/O.
- **Preserve the cause of an error,** and map the error once, at the boundary. Do not swallow rejections or resume normal operation after an unknown error that is fatal to the process.
- **Carry request context** (correlation ID, tenant, deadline) in `AsyncLocalStorage`, and set it up at the boundary that owns it. Do not thread it through every function signature or keep it in mutable global state. What to do when a value is missing depends on its purpose: a diagnostic value may have an explicit default, but an operation that needs a security-critical value must fail closed.
- **Treat the outbound HTTP client as a limited resource.** Its connection pool is unbounded by default. Each of its timeouts covers one phase, and together they are not an overall deadline. An unread response body holds its connection open.

Read [async-lifecycle-and-performance.md](references/async-lifecycle-and-performance.md) if you touch concurrency, request context, outbound clients, streams, CPU work, shutdown or performance.

### 3. Make the lifecycle and the attack surface explicit

- **Start:** validate the configuration before the service takes traffic. Never log secrets.
- **Stop:** stop accepting new work, drain in-flight work within a time limit, abort background work that the service owns, and close resources, all within one documented deadline. Handle upgraded connections separately.
- **Health:** readiness and liveness are different contracts.
- **Dependencies:** change as few as possible, update the lockfile, verify with a frozen or immutable install, and review install scripts and transitive dependencies.
- **Input:** limit how much work a single input can cause. The Node.js Permission Model is an optional extra layer of defense, never a complete sandbox.

Read [verification-diagnostics-and-security.md](references/verification-diagnostics-and-security.md) for concrete testing, diagnostics, dependency and security checks.

### 4. Verify, from narrow to broad

Run the repository's own commands, in this order:

1. Focused tests of the behavior and its failure path
2. Linting, type checking and other checks for the packages you changed
3. The test suite of the package or service
4. Build, packaging and startup
5. The gates that the repository requires

Test cancellation, malformed input, cleanup and shutdown where they matter.

A claim about performance or reliability needs a representative load, a measured result and evidence of the cause. Rerun the reproduction after the fix. Reading the code cannot prove that a leak, a stall or a regression is fixed.

## Hard rules

- Keep the module convention of the project, and state the module type of a new package explicitly. Do not rely on Node.js to guess it from the syntax of a `.js` file.
- Built-in type stripping lets Node.js run TypeScript. It does not check types, and it is not a general transpiler. Keep a real type check, and watch for syntax and `tsconfig` settings that type stripping does not support.
- Prefer explicit dependencies, wired together at startup, over mutable global singletons. That way, tests do not have to open ports or change globals.
- Avoid by default: unbounded `Promise.all`, promises that nobody awaits or owns, synchronous APIs on a hot path, a worker or process per request, and buffering a whole stream.
- Do not add general retries, speculative caches, generic base classes or layers, or process-level error recovery, unless there is an observed need and it is clear which contract owns the behavior.

## When you add a rule to this skill

- Solve the problem in the current repository, but keep its product terms, service names, package paths and habits out of general rules.
- A rule belongs here if it depends on how Node.js or its toolchain works, such as module resolution, running TypeScript, the event loop, streams, `worker_threads`, or lockfiles and package managers. General backend practice belongs in the shared skill for workflow, testing or architecture.
- If a lesson also applies to Go or Python, update `go-microservice-dev` or `python-service-dev` in the same change. It works the other way round too: a general backend rule in one of those skills applies here, unless Node.js works differently. Record a decision for each of the other skills: `update`, `unchanged` or `route-to-shared`.

## What to report

Report the runtime, package manager and module system, the behavior you changed, the boundaries you preserved, the exact checks you ran, any measurements, what you skipped, which versions you assume, and the remaining risks.

[source-map.md](references/source-map.md) lists the sources of the technical claims and the limits of its comparisons. For ordinary work, load only the reference for the decision at hand.
