---
name: afd-rust
description: >
  Writes AFD commands in Rust (afd crate): Cargo features, CommandRegistry
  order, approvals, output budgets, `server` MCP and `server-auth`. Use when
  writing, embedding or debugging Rust/Wasm AFD code; for C++, use afd-cpp.
---

# AFD Rust

The `afd` crate lives in `packages/rust`. It is an in-process library: a validating `CommandRegistry`, batch, pipeline and stream executors, bootstrap and context commands, an approval-aware `DirectClient`, and an optional MCP server. It has no remote client.

- **Version and MSRV.** Read the current version from `packages/rust/Cargo.toml`; don't copy one. The `rust-version` field and its comment give the minimum Rust: 1.85 for the crate, 1.88 with `server` or `server-auth`, 1.89 with `journal-file-shared`.
- **Install** with `cargo add afd` (to pin, use the version `Cargo.toml` shows), or `afd = { path = "../afd/packages/rust" }` for a checkout.
- **References.** `packages/rust/README.md` is the API tour. [docs/language-parity.md](https://github.com/lushly-dev/afd/blob/main/docs/language-parity.md) lists Rust's gaps against the TypeScript reference.

## Feature flags

| Feature | Default | What it adds |
|---|---|---|
| `native` | yes | Deadlines (`CommandContext::timeout_ms`, batch `timeout`, pipeline `timeoutMs`, `StreamExecutorOptions::timeout_ms`) through `tokio::time::timeout`, the retry middleware's default wait, and with `journal-file` `AsyncFileJournalSink`. Tokio's `time`, `rt` and `sync` features are enabled; the application provides the runtime. Without it, a deadline returns `UNSUPPORTED_OPTION` and the retry middleware needs `RetryOptions::sleep`. |
| `journal-file` | yes | `FileJournalSink`, through blocking `std::fs`; with `native`, `AsyncFileJournalSink` runs it on Tokio's blocking pool (use it on an async server). `with_sync_data(true)` waits for the device after each append; otherwise a power loss can lose the latest entries. The rest of the journal works without it. |
| `approval` | yes | `create_approval_middleware`, `ApprovalMiddlewareOptions`, `canonical_json`: HMAC-SHA256 tokens and OS-random nonces. Policies (`with_approval`, `_meta.approval`) need no feature. |
| `journal-file-shared` | no | `FileJournalSink::shared` and `JournalFileLock`: several sinks and processes append to one file under an exclusive OS lock, keeping the open handle across appends and reopening on rotation, replacement or deletion. Local file systems only. |
| `wasm` | no | `wasm32-unknown-unknown`: random bytes from `crypto.getRandomValues`, for the dispatch id and approvals; without it calls there have no dispatch id. Durations go through `web-time` on that target either way, because `std::time::Instant::now()` traps there. |
| `frontmatter` | no | `afd::frontmatter::parse`, a YAML 1.2 core-schema reader. `server` enables it. |
| `server` | no | `afd::server::McpServer` (`McpHttpService` wrapper plus explicit `afd::server::rmcp` re-export): stdio and Streamable HTTP. Enables `native` and `frontmatter`. |
| `server-auth` | no | `afd::server::auth`: OAuth 2.1 resource-server authorization over HTTP (`BearerLayer`, `JwtVerifier` on `jsonwebtoken`'s `aws-lc-rs` backend, a C build). Enables `server`. |

- **WebAssembly.** Build with `--no-default-features --features wasm`. That also drops `approval` and `journal-file`; add `approval` back (`--features wasm,approval`, which CI checks) for approvals in the browser. Its nonce then comes from `crypto.getRandomValues`.
- **Panics.** Only unwinding panics become results. A `panic = "abort"` build, and `wasm32-unknown-unknown`, which cannot unwind, still abort the process.

## Commands and the registry

```rust
let registry = Arc::new(CommandRegistry::new());     // `register` takes &self
registry.register(
    CommandDefinition::new("todo-create", "Create a todo", params, CreateTodo)
        .with_expose(ExposeOptions::new().with_mcp(true))   // MCP is opt-in
        .with_requires(["workspace-open"])                  // metadata only
        .as_mutation(),
)?;
register_bootstrap_commands(&registry)?;            // afd-help, afd-docs, afd-schema
let result = registry
    .execute("todo-create", json!({"title": "x"}), Some(CommandContext::new().with_timeout(5_000)))
    .await;
```

- **Handlers** implement `CommandHandler` with `#[async_trait]`: `async fn execute(&self, input: Value, context: CommandContext) -> CommandResult<Value>`.
- **`ExposeOptions::default()`** is `palette` and `agent` on, `mcp` and `cli` off.
- **`register` rejects** a name that isn't `domain-action` kebab-case (TypeScript only warns), a duplicate, an invalid `with_tool_meta` key, an invalid output budget and an invalid parameter schema. It does not reserve the meta-tool names: a command named `afd-call` registers, but over MCP the meta-tool wins.
- **Bootstrap commands.** `register_bootstrap_commands(&registry)` is the only way to get `afd-help`, `afd-docs` and `afd-schema`; the MCP server doesn't add them. It fails if one of their names is taken.
- **Whole schemas.** `register_with_schema(command, schema)` validates against a whole input JSON Schema instead of `parameters` (and legacy `parameters` are converted to whole schemas and compiled once at registration too). `pattern` regexes are compiled once per node, `format` is treated as an annotation, and `anyOf`/`oneOf`/`allOf`/`not` and `multipleOf` are refused at registration. `register_with_schemas(command, validation, advertised)` validates with one schema and shows another; keeping `validation` no wider than `advertised` is your job.
- **Tool export.** `registry.get_tool(name)` is the authoritative MCP tool: whole schema, `annotations`, and `_meta` with `approval`, `dev.afd/outputBudget` and `with_tool_meta` entries. `command_to_mcp_tool` converts legacy parameters only.
- **What the definition doesn't check.** Examples are stored, not validated. Results get no `executionTimeMs` or `traceId` stamping, and there are no `onCommand` hooks.

`CommandRegistry::execute` runs, in order:

0. **An app's call** (`CommandInterface::Apps`) runs only when the command sets `ExposeOptions::apps` and `set_call_grant`'s check returns `true`; anything else, a missing command included, is one fixed `CALL_NOT_GRANTED`. The caller is the host's context field in `context.extra` (`spec/app-calls.md`).
1. **Lookup.** An unknown name gets `COMMAND_NOT_FOUND`, with up to three close matches drawn only from commands the caller could call, and a pointer to `afd-help` when it is callable (`afd-discover` over MCP).
2. **Exposure,** when the context names an interface: `COMMAND_NOT_EXPOSED`. Remote (MCP) callers get `COMMAND_NOT_FOUND` instead.
3. **Active context:** `COMMAND_NOT_IN_CONTEXT`. Set it with `CommandContext::with_active_context` or `with_context_stack`.
4. **A deadline without `native`:** `UNSUPPORTED_OPTION`.
5. **Input validation** against `parameters` or the whole schema. It fills defaults and drops undeclared keys, as Zod does, and returns `VALIDATION_ERROR` ("Input validation failed") with the issues in `suggestion` and `details.errors`.
6. **Declared context fields** (`set_context_fields`), then the output budget ask: both fail with `VALIDATION_ERROR`.
7. **Middleware, then the handler.** With `set_idempotency`, the idempotency step sits between the approval admission check and the handler, never as a middleware. With `timeout_ms`, a late finish is `TIMEOUT`. A panic becomes `COMMAND_EXECUTION_ERROR`, "An internal error occurred", and the payload is never shown, since Rust has no dev mode.

- **The handler isn't called when any check fails.** `CommandDefinition::execute` calls it directly and skips every check, so call commands through the registry.
- **Stream executor:** `execute_stream` (or `CommandRegistry::execute_stream`) runs the command once and streams its result as a lazy `Stream` of chunks; the call's cancellation signal and `StreamExecutorOptions::timeout_ms` stop it.
- **Stock middleware** is in `afd::middleware`: `default_middleware` (trace ID, logging, timing), retry (add it before the approval middleware), rate limit, telemetry and `compose_middleware`; there is no tracing middleware.
- **Middleware** (`add_middleware`; the first added is outermost) gets the name, the validated input (an `Arc<Value>`, shared by every layer), the context and `next`. Call `next(context)`: the context passed is the one the later layers and the handler see, so a middleware may refine it (a trace ID, an actor). Clone it only to read it after `next` or to call `next` again. The input cannot be changed.
- **Context defaults.** Handlers always get `context.clock()` and `context.random()`; use `with_clock(fixed_clock(ms))` and `with_random(seeded_random(seed))` in tests. An actor (`with_actor(ActorKind::Human)`) is reported as `metadata.actorKind`, never its id.
- **Idempotency keys** (`spec/idempotency.md`). The key travels on `context.idempotency_key` (`with_idempotency_key`); the registry checks its form before step 5 and derives `<key>:<i>` and `<key>:step:<i>` itself, so don't build derived keys by hand: a caller's key with `:` fails K2. `registry.set_idempotency(IdempotencyOptions::new())` acts only on a `with_idempotency(IdempotencySupport::Keyed)` command's non-task call that carries a key. The engine drops a call at its deadline, so a handler that outlived it leaves the reservation live for `lease_ms`, then `OUTCOME_UNKNOWN`: a command that may run as a task answers repeats in its handler.
- **Dispatch id.** `context.dispatch_id()` (`spec/dispatch.md`, "The dispatch id") is set by `execute` for every call, batch item, pipeline step and nested call, from the OS random source, never `context.random()`. Nothing can set it: a context a middleware passes on gets it back and `extra["dispatch_id"]`/`["dispatchId"]` are removed. Key a host's own record of a call by it; it is not on results, journal entries or the context digest, and is `None` outside the registry (and on `wasm32-unknown-unknown` without `wasm`).

## Output budgets

The contract is [spec/output-budgets.md](https://github.com/lushly-dev/afd/blob/main/spec/output-budgets.md). `tests/output_budget_vectors.rs` loads `spec/vectors/output-budgets.json`.

```rust
let search = CommandDefinition::new("doc-search", "Search documents", params, Search)
    .with_output_budget(16_000, 64_000);            // default_bytes, max_bytes; checked at register
// In the handler: context.output_budget() -> Option<u64>, None without a declaration.
let context = CommandContext::new().with_output_budget_ask(32_000);
// Over MCP: _meta["dev.afd/outputBudget"] = { "maxBytes": n }
```

- **The effective budget** is `min(ask, max_bytes)`, or `default_bytes` without an ask.
- **Where the check runs.** It is the innermost link of the chain, right after the handler and before metadata, so middleware and the journal see the checked result. It measures the canonical JSON of the result without `metadata`, and checks only successes.
- **Over budget.** A read becomes `OUTPUT_BUDGET_EXCEEDED`, with `details.limitBytes`, `actualBytes` and `maxBytes`. A mutation (`as_mutation()`) keeps its result, with a warning of that code.
- **Within budget,** the result carries `metadata["dev.afd/outputBudget"] = { limitBytes, usedBytes }`.
- **Fit results structurally.** Return fewer items or a smaller window, and say how to read on. Never truncate JSON to fit.
- **An invalid ask** (0, above 2^53 − 1, or not `{ "maxBytes": integer }`) is `VALIDATION_ERROR`, even for a command with no declaration.
- **Batches, pipelines and the journal.** Each batch item and pipeline step takes the ask. The journal records it, and replay restores it.

## Approvals

```rust
let delete = delete.with_approval(ApprovalPolicy::Required); // or ApprovalPolicy::when(|input, ctx| ...)
registry.register(delete)?;
let options = ApprovalMiddlewareOptions::from_secret(std::env::var("AFD_APPROVAL_SECRET")?);
registry.add_middleware(create_approval_middleware(options)?); // after actor-setting and retrying middleware
// APPROVAL_REQUIRED carries details.approvalToken. Once a human approves, trusted code retries:
let context = CommandContext::new().with_approval(token); // never from tool arguments
```

- **Gating.** The middleware decides from the policy of the command each call runs, also one registered after it was built. `ApprovalMiddlewareOptions::new(secret, commands)` adds the list's policies: either holds the call.
- **The policy holds without the middleware.** `CommandRegistry::execute` dispatches a command whose policy is neither unset nor `NotRequired` only on an approval step's admission of that call, command and validated input, taken once: otherwise `APPROVAL_UNAVAILABLE` before the handler (`details.reason` `no-approval-step` or `admission-mismatch`), also when only the middleware's list gates the command. When the middleware would hold a call whose input has no canonical JSON (an integer beyond 2^53), it answers `APPROVAL_UNAVAILABLE` with `input-not-canonical` and asks nobody, for every batch item, pipeline step and nested call. A policy function is not evaluated then. So a registry with no approval middleware serves gated commands without their policy, and a retrying middleware goes before the approval middleware (a retry after it is refused). Add one approval middleware per registry: a second that does not gate a command admits nothing, but two that both gate a command's own policy each ask (a `DirectClient` approval is taken by the first, and the second holds again).
- **Secrets** must be at least 32 bytes; `create_approval_middleware` returns `Err` otherwise.
- **The approval summary.** `with_on_approval_accepted(|summary, dispatch_id| Box::pin(async { Ok(()) }))` is awaited each time the middleware admits a held call, before the next link, with an `ApprovalSummary` (`via`: `Token`, `Direct`, `Elicitation` (once per up-front batch or pipeline step) or `Relay`; `input_digest`; `approval_id`; times when the evidence has them) and the call's dispatch id. It holds no token, nonce or decision id. An `Err` fails the call with `COMMAND_EXECUTION_ERROR` before the handler, evidence spent. `ApprovalRequest::approval_id` and `DirectApprovalRequest::approval_id` give the asking side the same id; `afd::approval_id(key)` derives it from a nonce or `relay:<decisionId>`.
- **Tokens** are bound to the command, the validated input and the actor. They are single-use by default (`with_replay(ApprovalReplay::WithinTtl)` allows repeats) and have a five-minute TTL. Security time comes from the options' `with_clock` only, never the context clock. By default (Approvals rule 6), `APPROVAL_REQUIRED` omits `details.approvalToken` on MCP (`CommandInterface::Mcp`) for non-approvers and includes it elsewhere; call `with_include_token(true)` to opt in on MCP calls or `with_include_token(false)` to omit it everywhere.
- **Cross-language.** Tokens are byte-compatible with TypeScript's, including `canonical_json`: JavaScript number spelling and UTF-16 key order. An integer beyond 2^53 that a float cannot hold fails the call. See [spec/command-metadata.md](https://github.com/lushly-dev/afd/blob/main/spec/command-metadata.md), "Approvals".

**In-process agents.** Give agent-facing callers `DirectClient::new(Arc<CommandRegistry>)`, never the registry.

- **The approval hook.** `with_on_approval_needed` returns a future of `Result<bool, String>`. Only `Ok(true)` permits one private retry; errors and panics decline. `DirectApprovalRequest` is token-free, caller context evidence is ignored, and results and journals never see the token.
- **Deadlines.** One deadline covers the call, the human wait and the retry, and dropping the future cancels the flow.
- **Interface.** `with_interface` picks the interface, `Agent` by default.
- **What it lacks.** `DirectClient` has `call` only: no `pipe`, remote transport or CLI. `CommandRegistry::execute` stays the trusted host API for out-of-band tokens.

## Journal, batches and pipelines

- **The journal is not a middleware:** it is set on the registry, outside the chain, so it records every accepted call whatever the middleware does. Record with `registry.set_journal(JournalRecorder::new(Arc::new(MemoryJournalSink::new())).with_record_failures(true))`; `FileJournalSink` writes JSON Lines instead. Each accepted call is recorded after validation, around the middleware chain.
- **Replay** with `replay_journal(&fresh_registry, &entries, ReplayJournalOptions::default()).await` and check `report.diverged`. Entries follow [spec/journal.md](https://github.com/lushly-dev/afd/blob/main/spec/journal.md); compare them with TypeScript output as JSON values, because key order differs.
- **Batches.** `registry.execute_batch(request)`, or `execute_batch_with_context` to pass an interface or trace ID. Every item runs through `execute`. `BatchResult.success` is true whenever the batch ran; it is false only for `INVALID_BATCH_REQUEST`. An item without an id is reported as `cmd-<index>`.
- **Pipelines.** `execute_pipeline(&request, &executor, None)` takes a `CommandExecutor` closure, usually wrapping `registry.execute`, and a plain map context. Variables follow [spec/pipeline-variables.md](https://github.com/lushly-dev/afd/blob/main/spec/pipeline-variables.md). An unresolved reference is omitted from objects and is `null` in arrays, and inputs deeper than 64 levels are rejected.
- **Vectors.** `tests/pipeline_vectors.rs` and `tests/batch_controls_vectors.rs` run `spec/vectors`, the latter on Tokio's paused clock.

## MCP server (`server` feature)

```rust
use afd::server::{HttpOptions, McpServer, ToolStrategy};

let server = McpServer::new(registry.clone(), "my-app", env!("CARGO_PKG_VERSION"))
    .with_tool_strategy(ToolStrategy::Hybrid)
    .with_first_class_tools(["todo-list", "todo-create"])
    .with_contexts(vec![ContextConfig::new("planning")])?;   // returns Result
server.clone().serve_stdio().await?;
// or: axum::Router::new().route_service("/mcp", server.try_streamable_http_service(HttpOptions::default())?)
```

The README's "Features" section documents every builder. Behavior an agent would otherwise get wrong:

- **Protocol eras.** One endpoint or connection serves MCP 2026-07-28 statelessly and 2025 `initialize` clients.
- **Listing.** Only `expose.mcp` commands are listed. Unknown and unexposed tools return a `COMMAND_NOT_FOUND` result.
- **Every route** (command tool, grouped tool, `afd-call`, `afd-batch`, `afd-pipe`) ends in `CommandRegistry::execute`, so the registry's middleware, approval included, wraps each call. Calls run as actor `agent`, or with `server-auth` as the actor the verified credentials map to.
- **Strategies** follow [spec/tool-strategies.md](https://github.com/lushly-dev/afd/blob/main/spec/tool-strategies.md). `Individual` is the default, as in every language; `Grouped` is opt-in. Every strategy lists the five meta-tools first (`afd-discover`, `afd-detail`, `afd-call`, `afd-batch`, `afd-pipe`); lazy adds only the context tools, and keeps the default `ttlMs` under contexts (#533).
- **Hybrid lists** the five meta-tools, the context tools when `with_contexts` is set, then at most `MAX_FIRST_CLASS_TOOLS` (8) command tools. The list never varies by context, so `ttlMs` stays 300,000. `ToolStrategy` is `Copy`, so the set is a separate builder, and each of the two requires the other.
- **The set is checked at start** (`McpServer::validate`): entries must be registered, `expose.mcp`, not a meta-tool or context tool, and unrepeated. `serve_stdio` and `try_streamable_http_service` return `Err`, `streamable_http_service` panics, and other transports answer `-32603`.
- **Contexts.** A 2026-07-28 request selects one with `_meta["dev.afd/context"]`; an unknown name is `-32602`. A 2025 stdio connection keeps one stack. Stateless 2025 HTTP has no session, so entering a context returns `SESSION_REQUIRED`. With contexts, `ttlMs` defaults to 0, and no strategy sends `notifications/tools/list_changed`.
- **Confirmations.** `with_confirmations(ConfirmationMode::Enforce)` gates commands with `confirm_prompt`: an elicitation when the client supports it, otherwise `CONFIRMATION_REQUIRED` until the call carries `confirm: true`. `RequireHuman` accepts the elicitation only. A batch or pipeline checks confirmations for every command before any runs.
- **Host-verified commands** (`with_confirmation_mode(CommandConfirmationMode::HostVerified)`; not the server's `ConfirmationMode`) are confirmed only by the host's `HumanRelay` (`with_human_relay`), whatever `with_confirmations` says, `Off` included: no form, no `confirm`, no form answer, and `CONFIRMATION_REQUIRED` without a relay. Only one command per call on MCP 2026-07-28 relays; `afd-batch`, `afd-pipe` and 2025 requests are refused. The relay gets `afd::input_digest` of the validated input and must keep the guarantees on the `HumanRelay` docs (a state bound to the command, digest and `RelayCall::principal_binding`; `Approved` once per decision; an `https` URL holding no identity). `Approved` sets crate-private relay evidence that the approval middleware spends once as `relay:<decisionId>`: a relay sharing the nonce store must spend another key. For a client without URL-mode elicitation, a relay may answer `pending_list` (default `None`, today's refusal): `PendingListOutcome::Pending(RelayPending)` refuses with `CONFIRMATION_REQUIRED`, `retryable`, naming the decision, its page and the list; `Approved` runs as after `resume`. Bind the lookup to everything a state binds, since no state travels.
- **Approver clients.** `McpServer::with_approver(|context| ...)` names trusted clients (a shell that shows the person the action): they get `details.approvalToken` on every held result, never a form, and retry one command on 2026-07-28 with it in `_meta["dev.afd/approval"]` (`AFD_APPROVAL_META_KEY`); their tokens bind the principal binding (`credentials-mismatch` elsewhere). Read only verified credentials in the predicate. Anyone else's key is ignored; the key in tool arguments is `VALIDATION_ERROR`. Show the action with `afd::approval_display`, which refuses what a person cannot read in full.
- **Form-mode approval relay.** `ApprovalMiddlewareOptions::with_relay(ApprovalRelay::McpElicitation)` asks the human behind the client with a form for a call to one command, and once up front for every gated step of an `afd-batch` or `afd-pipe` (a pipeline whose gated step reads `$prev`, `$first` or `$steps` runs nothing: `reason: "input-not-known"`); it trusts the client application to show it to a person, so leave it off when the agent's own code is the client, and share `with_confirmations_key` (or `with_confirmation_key`) and the nonce store across instances. Confirmation and approval answers share one principal-bound `requestState`.
- **Per process unless shared.** `McpServer::with_instances(ServerInstances::Single | Multiple)` makes per-process elicitation keys and in-memory approval nonce stores explicit: `Multiple` fails `validate()` (and every serve helper) when confirmations or `ApprovalRelay::McpElicitation` lacks a shared confirmation key, or when an approval middleware (directly or inside `compose_middleware`) keeps nonces in memory (`SingleUse`, or any mode beside `HumanRelay`). When omitted, `try_streamable_http_service` / `streamable_http_service` / `authorized_http_service` log one warning per process to stderr; `Single` silences it, and `serve_stdio` logs nothing.
- **Tasks** ([spec/tasks.md](https://github.com/lushly-dev/afd/blob/main/spec/tasks.md), `with_task(TaskSupport::Optional | Required)`). Only a call to that one command on a 2026-07-28 request whose own `_meta` declares `io.modelcontextprotocol/tasks` becomes a task; a 2025 request never does, so `Required` is `-32021` there and in `afd-batch`/`afd-pipe` it fails the whole request. `task` beside `confirm_prompt`, an approval policy or `confirmation_mode` asks through `input_required` (tasks 1.1) when the server asks: `TaskOptions::with_allow_input`, or, unset, `TaskStore::keeps_input` (true for `InMemoryTaskStore`, default false, so a custom store stays 1.0 until it opts in). A server that does not ask refuses gated task commands (including ones listed in `ApprovalMiddlewareOptions::new`) at build, sends its store no `HandlerStarted` or input changes, and advertises `tasks` at 1.0 rather than 1.1. `TaskOptions::allow_input()` is only the explicit `true`; `allows_input_with(store)` is the effective value. `CommandRegistry::set_allow_task_input(false)` refuses them at registration. The owner is the principal binding; anyone else's, an expired and an unknown id all answer `-32602` "Task not found". The server drops the handler future when the task's signal fires (`tasks/cancel`, `max_run_ms` → `TIMEOUT`, `ttlMs`, the token's `expiresAt` → `TASK_TOKEN_EXPIRED`), so spawned work and non-awaiting loops must read `context.cancellation()`; `report_progress` sets `statusMessage` (a phase, never content). `TaskOptions::with_max_run_ms` (1 h) bounds execution and `with_ttl_ms` (1 h) bounds post-completion retention: `CreateTaskResult.ttlMs` starts at `max_run_ms + ttl_ms` and tightens atomically on terminal transition to `(finished_at - created_at) + ttl_ms` (capped at token expiry plus grace when set). `TIMEOUT` and `TASK_TOKEN_EXPIRED` are not retryable for a mutation that may have run. Over HTTP a server creates tasks only with `server-auth` or `TaskOptions::with_callers_identified_by_hook()` plus a hook that maps every distinct caller to a distinct actor; otherwise it hides the extension, runs `Optional` inline and refuses `Required` with `UNAUTHORIZED`. stdio needs neither. The default `InMemoryTaskStore` is per process and bounded (32 per owner, 256 in all, finished tasks dropped to make room, results kept to 1 MiB; 64 running per process); several processes behind one URL need a shared `TaskStore` (`with_task_store`) that keeps `create` durable, `get`/`update` by owner, and limits of its own.
- **The context hook is trust-bearing.** `with_context_hook` sets the per-request context, such as the actor, from verified transport data (`request.http_parts()` over HTTP, `None` on stdio). It runs once per call on every route, before the confirmation gate, and on `tasks/*` with `request.tool` set to the method name, so map the same actor there or the owner check fails. Refuse by returning `Err` with a generic error, because `details` and `cause` are dropped. The server then re-asserts `interface: mcp`, the remote flag and the trace id, and applies the active context, which the hook cannot set.
- **Results and schemas.** Every tool result carries the whole result as `structuredContent`. Under the individual strategy, a command with `returns` advertises a top-level `outputSchema` (`with_advertise_output_schema(false)` removes it). An individual or first-class tool's `_meta` holds only `approval`, `dev.afd/outputBudget`, `scopes`, `confirmationMode`, `task` and `with_tool_meta` entries, with no `category`, `requires` or `outputSchema` as in TypeScript; a grouped tool's `_meta.actions` entries carry the full set.
- **Resources and skills** ([spec/mcp-resources.md](https://github.com/lushly-dev/afd/blob/main/spec/mcp-resources.md)). `with_resources(provider)` serves `resources/*`, and `with_skills(SkillCatalog)` serves the Skills extension. A read runs no command, middleware or journal entry. `SkillCatalog::new` checks frontmatter, names and size limits at build time.
- **Resource subscriptions** ([spec/resource-subscriptions.md](https://github.com/lushly-dev/afd/blob/main/spec/resource-subscriptions.md), `resource-subscriptions` `1.0`). Strictly opt-in via `with_resource_subscriptions(ResourceSubscriptionOptions)` (requires `with_resources`; enabling on an empty or skills-only server or with any zero bound fails construction). Serves modern `2026-07-28` `subscriptions/listen` over Streamable HTTP SSE (`McpHttpService` / `authorized_http_service`) and stdio (`serve_stdio` / `serve_io`, cancelled via `notifications/cancelled`), plus legacy `2025-11-25` stateful stdio `resources/subscribe` / `resources/unsubscribe`; legacy HTTP keeps `subscribe` unset and answers `-32601` (Decision S1). Enforce RS3–RS5 with `with_can_subscribe`, `with_authorizer`, `with_on_error`, `with_bus`, `notify_resource_updated`, and `revoke_resource_subscriptions` (closure predicates fail closed synchronously when a custom multi-process `ResourceSubscriptionBus` is configured).
- **Extra tool `_meta`.** `with_tool_meta(key, value)` takes a prefixed key with two or more labels (not `dev.afd/` or an MCP-reserved prefix), or the MCP Apps key `ui`. Registration refuses any other key.
- **Authorization (`server-auth`, [spec/authorization.md](https://github.com/lushly-dev/afd/blob/main/spec/authorization.md)).** `with_authorization(Authorization::new(ProtectedResource, verifier)?)`, then serve `server.authorized_http_service(HttpOptions::default())?` where it receives both `/mcp` and the `/.well-known/oauth-protected-resource` paths; build it after every other builder. The server accepts only credentials its own layer admitted (`Authorization::admit` for a host's gateway layer), so the plain `streamable_http_service` refuses everything; such a host layer must also run `server.pre_dispatch_check()?.decide(&parts, &body)` after admitting (with `with_challenge(ScopeChallenge)` for its own scheme), or its missing scopes are only `INSUFFICIENT_SCOPE` after routing instead of the bearer layer's 403; stdio through `serve_stdio` is unaffected, and any other transport needs `with_trusted_transport()`. The layer strips the `Authorization` header, so read identity from `context.credentials`, never a header; the hook may map the actor but cannot change the credentials. A host `KeySource` is called with an unverified, caller-chosen `kid`: rate-limit refetches. Introspection is the host's own `TokenVerifier` (pass it to `JwtVerifier::with_introspection`, which returns `Result`) and must apply `check_introspection`; when it says its `rules()`, they must match the JWT verifier's resource, bound-token rule and scope qualifier. Static `scopes` are exact strings; a `ScopeResolver` replaces them per call (`Defer` lets the registry answer), and the required scopes apply either way. The resolver is asked before dispatch on the input as sent and again at execution on the validated input (defaults, resolved `$prev`), so decide on values, not on whether they were sent. Any `Missing` refuses, even an empty one. With `with_filter_tools_by_scope(true)`, a command the resolver's `known` rejects (default: `visible`) is a name that does not exist for that caller on every route, before validation; override `known` to keep a command the caller may step up to (a 403 naming its scope) known while unlisted. `resolve` is never asked about a name that does not exist for the caller (unknown, unexposed or hidden): those need only the required scopes, so put any "every request needs X" rule in the required scopes or a layer of your own. `visible` and `known` are decided once per request as it arrives (tasks reuse that answer), so they may read per-request state but must be pure in the command and credentials.
- **`frontmatter::parse`** returns `Ok(None)` for text without frontmatter and a typed `FrontmatterError` for malformed frontmatter. It sets no size cap and strips no BOM, so cap and clean the input first.

## Gotcha: wrapping external errors

`impl From<sqlx::Error> for CommandError` does not compile in your crate: `From`, `sqlx::Error` and `CommandError` are all foreign to it (the orphan rule). Convert with a local function, or through a local error type, which may implement `From` in both directions:

```rust
fn db_error(err: sqlx::Error) -> CommandError {
    eprintln!("database error: {err}");   // log details; don't send them to agents
    CommandError::internal("Database error")
}

enum AppError { Db(sqlx::Error), NotFound(String) }
impl From<sqlx::Error> for AppError { fn from(err: sqlx::Error) -> Self { AppError::Db(err) } }
impl From<AppError> for CommandError {
    fn from(err: AppError) -> Self {
        match err {
            AppError::Db(err) => db_error(err),
            AppError::NotFound(id) => CommandError::not_found("User", &id),
        }
    }
}
```

`CommandError` is `#[non_exhaustive]`, so build it with `CommandError::new(code, message)` and `.with_suggestion(..)`, `.with_retryable(..)` and `.with_details(..)`, or with the constructors `not_found`, `validation` and `internal`. `is_success` and `is_failure` test only `success`: read `data` and `error` as `Option`, because a result from another peer can be a success without `data`.
