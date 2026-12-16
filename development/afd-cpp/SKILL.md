---
name: afd-cpp
description: >
  Writes AFD commands in C++20 (packages/cpp): designated-initializer defs,
  registry order, DirectClient, no-exceptions, no-RTTI and macro hygiene. Use
  when embedding, building or debugging afd-cpp; for Rust, use afd-rust.
---

# AFD C++ Implementation

Patterns for implementing AFD commands in C++ with `afd-cpp` (`packages/cpp`). The design is in
[proposal.md](https://github.com/lushly-dev/afd/blob/main/docs/features/complete/cpp-support/proposal.md).

## Parity

The behavioral reference is the TypeScript server engine; gaps and intended differences are in [docs/language-parity.md](https://github.com/lushly-dev/afd/blob/main/docs/language-parity.md).

- **Wire shapes** must round-trip every `spec/wire` fixture (`tests/wire_fixtures_test.cpp`).
- **Behavior vectors** in `spec/vectors`, generated from TypeScript, must pass: pipeline references and conditions (`tests/vectors_test.cpp`), and batch and pipeline controls on a `ManualClock` (`tests/batch_vectors_test.cpp`).
- **Error codes, messages and suggestions** in results are copied verbatim from TypeScript.
- **Names follow TypeScript,** in snake_case for functions and PascalCase for types (`alfred parity` compares them). There are two exceptions:
  - `requires` is `prerequisites`, because `requires` is a C++20 keyword.
  - The context's `interface` is `surface`, because `<windows.h>` defines `interface` as a macro.
- **Host-agnostic:** nothing specific to an engine, framework or async runtime goes in `afd-cpp`. Hosts build adapters on the public API (see [Building host integrations](#building-host-integrations)).

## Build and Include

```cmake
include(FetchContent)
FetchContent_Declare(afd
    GIT_REPOSITORY https://github.com/lushly-dev/afd.git
    GIT_TAG cpp-v<version>
    SOURCE_SUBDIR packages/cpp)
FetchContent_MakeAvailable(afd)
target_link_libraries(my_app PRIVATE afd::afd)
```

afd-cpp is on no registry: a release is a `cpp-v<version>` tag. Read the version from `project(... VERSION ...)` in `packages/cpp/CMakeLists.txt` and the contract from `spec/VERSION` (`afd::contract_version`). An installed package provides `find_package(afd <major>.<minor> CONFIG REQUIRED)`, which accepts only the same major and minor version before 1.0. A source checkout can use `add_subdirectory(path/to/afd/packages/cpp afd)`.

```cpp
#include <afd/afd.hpp>   // the whole public API
```

Presets live in `packages/cpp/CMakePresets.json`:
- `dev` and `release`;
- `asan` and `tsan` (`asan` is unsupported on macOS: it hangs at startup before any test runs, even with `ASAN_OPTIONS=detect_leaks=0`; rely on CI's Linux `linux-clang-sanitize` job, #331);
- `noexcept-nortti`;
- `emscripten`, configured with `emcmake cmake --preset emscripten`.

`nlohmann/json` is the only runtime dependency, and `afd::Json` is `nlohmann::json`.

## Command Results

```cpp
afd::CommandResult ok = afd::success({{"id", "todo-1"}, {"title", "Buy milk"}},
                                     {.confidence = 0.95, .reasoning = "Created todo"});

afd::CommandResult missing = afd::failure(afd::not_found_error("Todo", "42"));
// {"success":false,"error":{"code":"NOT_FOUND","message":"Todo with ID '42' not found",
//   "suggestion":"Verify the todo ID exists and try again","retryable":false,"details":{...}}}

afd::CommandResult custom =
    afd::error("NO_CHANGES", "No fields to update",
               {.suggestion = "Provide at least one of: title, description, completed, priority"});
```

- **Options are partial designated initializers:** `ResultOptions` and `ErrorOptions`, written as `{.suggestion = ...}`. Fields must follow declaration order.
- **`data` is a `std::optional<afd::Json>`.** `null` is a value; `std::nullopt` means absent. On the wire, unset fields are omitted, never written as `null`.
- **Error constructors** carry TypeScript's exact text: `validation_error`, `not_found_error`, `rate_limit_error`, `timeout_error`, `internal_error`, `wrap_error` and `create_error`. The codes live in `afd::error_codes`, for example `afd::error_codes::NOT_FOUND`.

## Command Definition

```cpp
afd::CommandDefinition create{
    .name = "todo-create",                       // domain-action kebab-case
    .description = "Create a new todo item",
    .category = "todo",
    .input_schema = afd::Json::parse(R"({
        "type": "object",
        "properties": {
            "title": {"type": "string", "minLength": 1, "maxLength": 200},
            "priority": {"enum": ["low", "medium", "high"], "default": "medium"}
        },
        "required": ["title"]
    })"),
    .handler = [](const afd::Json& input, afd::CommandContext&) {
        return afd::success({{"title", input["title"]}, {"priority", input["priority"]}});
    },
    .version = "1.0.0",
    .mutation = true,
    .expose = {.mcp = true},
};
```

- **Handler signature:** `afd::CommandResult(const afd::Json& input, afd::CommandContext& context)`, the `afd::CommandHandler` type. Handlers are synchronous.
- **The handler receives parsed input.** Defaults are applied and undeclared members stripped, as Zod does for TypeScript handlers.
- **The input schema is a JSON Schema subset** (see `afd/schema.hpp`): `type`, `properties`, `required`, `default`, `enum`, `items`, min/max bounds, `additionalProperties`, and local `$ref`.
  - Any other keyword (`pattern`, `format`, `oneOf`, …) **fails registration**, so a schema is never silently under-enforced.
- **`examples` are validated at registration.**
- **Metadata fields:** `mutation` (`std::optional<bool>`: unset claims nothing, `false` emits `readOnlyHint: true`, `true` emits `readOnlyHint: false` + `destructiveHint`), `destructive`, `confirm_prompt`, `undoable`, `prerequisites`, `contexts`, `errors`, `handoff`, `handoff_protocol`, `execution_time`, `output_budget`, `tool_meta` (extra reverse-DNS or `ui` `_meta` entries validated against `spec/mcp-resources.md` T2), and `advertised_input_schema` (shown on tools, grouped actions, `afd-detail`, `afd-schema` and `afd-docs` while `input_schema` still validates calls).

## Command Registry

```cpp
auto registry = std::make_shared<afd::CommandRegistry>(
    afd::CommandRegistryOptions{.middleware = afd::default_middleware()});

if (auto problem = registry->register_command(create)) {
    // invalid/reserved/duplicate name, no handler, unsupported schema, or a failing example
}

afd::CommandResult result = registry->execute("todo-create", {{"title", "Buy milk"}});
```

`execute` runs in the TypeScript engine's order:
0. **App-to-app calls** (`context.surface == Interface::apps`) run only when the command sets `expose.apps = true` and `call_grant` (`CommandRegistryOptions::call_grant` or `set_call_grant`) returns `true`; anything else, a missing command included, is one fixed `CALL_NOT_GRANTED` (`spec/app-calls.md`). `DirectClient` refuses `Interface::apps`.
1. **Lookup.** An unknown name gets COMMAND_NOT_FOUND with "did you mean" matches.
2. **Exposure**, when `context.surface` is set: COMMAND_NOT_EXPOSED.
3. **Context:** COMMAND_NOT_IN_CONTEXT.
4. **Validation** of the input, then of the declared context fields in `context.extra`: VALIDATION_ERROR, with `details.errors`, `missingFields` and similar lists. Declare fields in `CommandRegistryOptions::context_fields` and build with `CommandRegistry::create`, which returns the declaration error; a registry constructed with a bad declaration fails every call.
5. **Middleware**, then the handler.
6. **Metadata stamping:** `executionTimeMs`, `commandVersion`, and `traceId` read after middleware ran.
7. **`on_command`.**

An exception escaping a handler becomes COMMAND_EXECUTION_ERROR. Details appear only with `.dev_mode = true`.

### Middleware

```cpp
afd::CommandMiddleware audit = [](std::string_view name, const afd::Json& input,
                                  afd::CommandContext& context, const afd::Next& next) {
    // before: may inspect or short-circuit (return without calling next)
    afd::CommandResult result = next();   // may call next() again to retry
    return result;
};
registry->use(audit);   // the first middleware added is outermost
```

`default_middleware()` gives trace ID, logging and timing. Each can be disabled through `DefaultMiddlewareOptions`. `afd/middleware.hpp` also provides `compose_middleware`, `create_retry_middleware` (returns `Expected`, capped exponential backoff, jitter, cooperative cancellation; repeats a `natural` command, a `keyed` one only when the call carries an idempotency key, and any other unless it is a `mutation`, unless `retry_mutations` is set), `create_rate_limit_middleware` (returns `Expected`, thread-safe fixed windows with bounded `max_keys`) and `create_telemetry_middleware` with `afd/telemetry.hpp` (`TelemetryEvent`, `TelemetrySink`, `ConsoleTelemetrySink`). `CommandRegistry::list_by_tags(tags, TagMatchMode::all | any)` filters registered commands by tags.

## In-Process Agents: DirectClient

```cpp
afd::DirectClient agent(registry, {.surface = afd::Interface::agent});
afd::CommandResult r = agent.call("todo-crate");   // UNKNOWN_TOOL, data lists close matches
afd::CommandContext timed;
timed.timeout_ms = 500;                          // late finish -> TIMEOUT
afd::CommandResult t = agent.call("todo-create", {{"title", "x"}}, timed);
```

The client sees only commands exposed to its surface, and further filtered by `allow`. `pipe()` runs pipelines through `call`.

For approvals, configure trusted `DirectClientOptions::on_approval_needed`. The hook receives
`DirectApprovalRequest` with command, input, summary, expiry, reason and cancellation, never
the token. Only true permits one private retry; errors or decline retain the token-free hold.
Caller context evidence is ignored on call/pipe. Synchronous hooks must cooperate with
`request.cancellation`; the call never retries a late answer. Raw registry execute remains a
trusted host API for out-of-band approval tokens.

## Batch, Pipeline and Stream

```cpp
afd::BatchResult batch = registry->execute_batch(afd::Json::parse(R"({
    "commands": [{"command": "todo-create", "input": {"title": "a"}}],
    "options": {"stopOnError": true, "timeout": 5000}})"));

afd::PipelineResult pipeline = registry->execute_pipeline(afd::Json::parse(R"({"steps": [
    {"command": "todo-create", "input": {"title": "Buy milk"}, "as": "created"},
    {"command": "todo-get", "input": {"id": "$steps.created.id"},
     "when": {"$exists": "$prev.id"}}]})"));

std::vector<afd::StreamChunk> chunks = registry->execute_stream("todo-list");
```

- **One executor.** `afd::execute_batch`, `afd::execute_pipeline` and `afd::execute_stream` take any `CommandExecutor`. The registry and `DirectClient` delegate to them.
- **Deadlines are cooperative.** A handler sees the deadline on `context.cancellation.is_cancelled()`. A late finish is reported as BATCH_TIMEOUT or PIPELINE_TIMEOUT, and nothing is interrupted.
- **Parallelism:** pass `CommandRegistryOptions{.runner = std::make_shared<afd::ThreadTaskRunner>()}` for real overlap. Handlers must then be thread-safe. The default runner runs commands one at a time.

## JSON and the Wire

```cpp
auto parsed = afd::parse_bounded(untrusted_text);        // depth 256, 16 MiB, never throws
if (!parsed) {
    // parsed.error().kind: too_large, too_deep or malformed
} else if (auto result = afd::CommandResult::from_json(*parsed)) {   // never throws
    afd::Json out = *result;                              // camelCase, unset fields omitted
    std::string text = afd::wire::serialize(out);         // invalid UTF-8 replaced, not fatal
} else {
    // result.error() names the first problem: "error.code: expected a string"
}
```

- **Numbers:** `wire::number(double)` writes integral values as integers, as `JSON.stringify` does.
- **Timestamps:** `wire::iso8601_utc(ms)` matches `Date#toISOString`.

## Runtime Seams (for Tests and Hosts)

- **`Clock`:** `SystemClock`, or `ManualClock` (`fixed_clock(ms)`) for tests, which move time explicitly with `advance(ms)` and `set(ms)`.
- **`RandomSource`:** `SystemRandom` (the default), or `SeededRandom("seed")` for reproducible tests and replays. `SeededRandom` gives the same sequence as TypeScript's `seededRandom`.
- **On the context:** handlers read `context.clock` and `context.random` instead of the system clock or `<random>`. The registry fills them from `CommandRegistryOptions` when the caller did not, and times the handler with `context.clock`.
- **`context.actor`:** who is calling (`Actor{.kind = ActorKind::agent}`). `DirectClient` defaults to `human`; a host's MCP loop should set `agent`. The registry stamps the kind (never the id) as `metadata.actorKind`.
- **Journal and replay** (`afd/journal.hpp`, `spec/journal.md`): `create_journal_middleware(sink)` records each call with its clock/random tape; `replay_journal(registry, entries)` restores the tape and diffs results. Add the middleware last. `FileJournalSink` is the optional `afd/journal_file.hpp` (`AFD_JOURNAL_FILE`). Only the names of `context.extra` members enter the context digest, never their values.
- **Output budgets** (`afd/output_budget.hpp`, `spec/output-budgets.md`, B1–B8): set `CommandDefinition::output_budget = OutputBudget{.default_bytes = ..., .max_bytes = ...}` (checked at `register_command`), pass an in-process ask via `CommandContext::output_budget_ask` (or `_meta["dev.afd/outputBudget"]` / meta-tool `meta` on `afd::mcp_stdio`), and read `context.output_budget` in the handler to fit results structurally (never truncate JSON). `run_handler` enforces B5–B6 (over-budget reads become `OUTPUT_BUDGET_EXCEEDED`, mutations keep their result with a `caution` warning, buffered `execute_stream` skips B5 per B7), and the journal records and replays `output_budget`. `tests/output_budget_vectors_test.cpp` loads `spec/vectors/output-budgets.json`.
- **Approvals** (`afd/approval.hpp`, `spec/approvals.md`, "Approvals"): `CommandDefinition::approval` (an `ApprovalDecision` or a function), `create_approval_middleware({.secrets})` returns an `Expected`; evidence goes in `CommandContext::approval`, set only by trusted surface code, never from tool arguments. Tokens match TypeScript's byte for byte; `canonical_json` refuses an integer beyond 2^53 − 1 unless it is spelled as JavaScript writes its double. Install it after any middleware that sets the actor.
  - **A declared policy holds without the middleware** (#1886). `CommandRegistry::execute` runs a command whose policy is not `not_required`, or that the middleware's `commands` list gates, only when the approval middleware admitted that call, once, on that validated input; otherwise `APPROVAL_UNAVAILABLE` before the handler. Install one approval middleware per registry: two that both gate a command's own policy each ask for it. A registry with no approval middleware, a journal replay target included, must register such commands without their policy (as the todo backend does with `APPROVALS=off`).
  - **The middleware reads the policy of the command each call runs,** so `.commands` is optional; a policy given there also holds. Middleware that retries or changes the input goes before it: one admission runs one handler. A list-only gate holds for a call renamed on its way to the middleware; the gate stops the model, not host middleware that replaces `approval_admission`.
- **The dispatch id** (`spec/dispatch.md`, "The dispatch id"): `context.dispatch_id.value()`, set by `CommandRegistry::execute` for every call, batch item, pipeline step and nested call, from `std::random_device` (or `CommandRegistryOptions::random_bytes`), never `context.random`. `DispatchId` has no setter, assignment leaves it unchanged and a copy has none, so a copied context (a direct `handler(input, copy)` call) carries no id. Not on results, journal entries or digest keys; `dispatchId`/`dispatch_id` are reserved field names.
- **The approval summary:** `ApprovalMiddlewareOptions::on_approval_accepted(const ApprovalSummary&, std::string_view dispatch_id)` returns `std::nullopt` to admit or a message to refuse. A refusal throws `std::runtime_error` in builds with exceptions (a middleware exception: `COMMAND_EXECUTION_ERROR`, `on_error`, no `on_command`) and is reported the same way without them; a link outside cannot turn it into a success, a retry the hook admits clears it, and the token stays spent. `ApprovalVia` is `token`, `elicitation` or `direct` (no `HumanRelay`, so no `relay`); `ApprovalRequest::approval_id`, `DirectApprovalRequest::approval_id` and `afd::approval_id(key)` give the id up front.
- **Idempotency keys** (`afd/idempotency.hpp`, `spec/idempotency.md`): declare `CommandDefinition::idempotency` (`natural` or `keyed`) on every `mutation`. The key is `CommandContext::idempotency_key` (or `_meta["dev.afd/idempotencyKey"]` on `afd::mcp_stdio`); the registry checks its form before middleware, so a malformed one is `VALIDATION_ERROR`, and a nested call never inherits it. `CommandRegistryOptions::idempotency` adds the step, which acts only on a `keyed` command with a key, after the approval admission and before the handler. C++ waits for a late handler, so its result is already stored when the caller gets `TIMEOUT`, which then carries a `retry` recovery.
- **Approver clients and approval display** (`afd/approval_display.hpp`, `afd/mcp_stdio.hpp`, `spec/approvals.md`): check inputs before showing them to a human with `afd::approval_display` (`hides_characters`, `is_hidden_code_point`, `approval_display_limits`, `ApprovalDisplayRefusal`). In `afd::mcp_stdio`, set `StdioServerOptions::approver` and populate verified `CommandContext::credentials` (`afd::PrincipalCredentials`) in `context_hook`: an approver gets a principal-bound `details.approvalToken` (never form elicitation) and retries one 2026-07-28 command with `_meta[afd::mcp::approval_meta_key]` (`"dev.afd/approval"`); the key on `afd-batch`/`afd-pipe`/2025 is refused, and the key anywhere in tool arguments is refused with `VALIDATION_ERROR` for every caller.
- **`CancellationSource` and `CancellationToken`:** cooperative cancellation, optionally with a deadline or a parent token.
- **`TaskRunner`:** `InlineTaskRunner`, or `ThreadTaskRunner` when `AFD_ENABLE_THREADS` is set (off for Emscripten).

## Embedding Constraints

`afd::afd` and `afd::mcp_stdio` are **static-only** (`POSITION_INDEPENDENT_CODE ON`) and version their symbols in `inline namespace v0_3` (`AFD_ABI_NAMESPACE`). Configure exception and RTTI modes with `AFD_ENABLE_EXCEPTIONS` and `AFD_ENABLE_RTTI` (both propagate `PUBLIC` flags and `JSON_NOEXCEPTION`; mismatched TUs fail with `#error`). `Expected<T, E>` provides `value_or`/`and_then` and aborts with a stderr diagnostic on wrong-side `value()`/`error()` in every build.

Library code must build and pass its tests:
- with `AFD_ENABLE_EXCEPTIONS=OFF -DAFD_ENABLE_RTTI=OFF` (`noexcept-nortti` preset);
- as a CMake unity build;
- with the macro-hygiene prelude force-included.

In practice, for library code:
- **Never call a throwing accessor on unchecked data** (`at`, `get<T>`, `std::regex`). Parse with `allow_exceptions = false` or `parse_bounded`.
- **Write `(std::min)(a, b)` and `(std::numeric_limits<T>::max)()`,** because `<windows.h>` defines `min` and `max` as macros.
- **Never name anything `check`, `verify`, `require` or `interface`.**
- **Guard catch blocks** with `#if AFD_HAS_EXCEPTIONS`, from the private `src/detail/exceptions.hpp`. It checks both `__cpp_exceptions` and MSVC's `_CPPUNWIND`.
- **No global mutable state, and no dependence on static-initialization order.**

## Building Host Integrations

Engine and framework adapters (Unreal, Unity, Godot, Qt, …) are **not** part of afd-cpp. Build them in your application on these extension points:
- **`TaskRunner`:** run batch workers on a host job system.
- **`Clock` and `RandomSource`:** host time and randomness, including deterministic simulation.
- **`CommandMiddleware`:** host logging, authorization and telemetry.
- **`CommandContext::extra`:** host data a handler needs.
- **MCP over stdio:** link the opt-in `afd::mcp_stdio` target (`AFD_BUILD_MCP_STDIO`) rather than writing a loop. Check these when you use it:
  - Commands need `expose = {.mcp = true}`.
  - Set the caller's identity in `StdioServerOptions::context_hook`, never `approval`.
  - Approval elicitation needs the middleware's `relay = ApprovalRelay::mcp_elicitation`.
  - Contexts need both `afd::register_context_commands(registry, contexts)` and the same list in `StdioServerOptions::contexts`; `create` fails without the commands. Never set `CommandContext::context_scope` yourself: the server does, and in process the context tools answer `SESSION_REQUIRED`.
  - A command's `output_schema` becomes the tool's top-level `outputSchema`, which clients check `structuredContent` against, so `data` must match it; `advertise_output_schema = false` drops it.
  - Opt-in resources and Agent Skills (`spec/mcp-resources.md`): set `StdioServerOptions::resources` (`ResourceProvider`) and/or `StdioServerOptions::skills` (`SkillCatalog`, optionally populated with `skill_from_directory` and `directory_read = true`). Capabilities declare `resources` and `extensions["io.modelcontextprotocol/skills"]` only when configured, and never `prompts`.
  - Opt-in resource subscriptions (`spec/resource-subscriptions.md`, RS1–RS6, stdio scope): set `StdioServerOptions::resource_subscriptions` (`ResourceSubscriptionConfig{.enabled = true, ...}`) alongside `StdioServerOptions::resources` (construction fails without a `ResourceProvider`, including skills-only servers, or on non-positive bounds). Advertises `capabilities.resources = {subscribe: true, listChanged: false}` and `_meta["dev.afd/contract"].profiles["resource-subscriptions"] = {version: "1.0"}`. Serves modern `2026-07-28` `subscriptions/listen` (verbatim `io.modelcontextprotocol/subscriptionId`, `notifications/subscriptions/acknowledged`, `notifications/resources/updated`, `notifications/cancelled`, and graceful `SubscriptionsListenResult` via `StdioServer::close_subscriptions()`) and legacy `2025-11-25` stateful stdio `resources/subscribe`/`resources/unsubscribe`. Call `StdioServer::notify_resource_updated(uri, options)` to publish (fail-fast R2/`skill://` and `ResourceUpdateAudienceDescriptor` validation, `PrincipalCredentials::scopes`, bounded `max_pending_events` slow-reader overflow, and `StdioServerOptions::on_error` for fail-closed hook errors). `tests/resource_subscriptions_vectors_test.cpp` loads `spec/vectors/resource-subscriptions.json`.
  - For another transport, wrap `CommandRegistry::execute` and use `command_to_mcp_tool` (`afd/mcp.hpp`) for the tool list.

## Testing

```cpp
#include <afd/afd.hpp>
#include <doctest.h>

TEST_CASE("todo-create validates and stamps metadata") {
    auto clock = std::make_shared<afd::ManualClock>();
    afd::CommandRegistry registry(afd::CommandRegistryOptions{.clock = clock});
    REQUIRE_FALSE(registry.register_command({.name = "todo-create", .description = "Create",
        .handler = [&](const afd::Json& input, afd::CommandContext&) {
            clock->advance(5);
            return afd::success(input);
        }}).has_value());
    const afd::Json result = registry.execute("todo-create", {{"title", "x"}});
    CHECK(result["metadata"]["executionTimeMs"] == 5);
}
```

- **Library tests:** `packages/cpp/tests`, run with `ctest --preset dev`.
- **Conformance:** `pnpm --dir packages/examples/todo test:conformance:cpp`.
- **Benchmarks:** `cmake --preset release -DAFD_BUILD_BENCHMARKS=ON`, build `afd_benchmarks`, run `build/release/benchmarks/afd_benchmarks [filter]`. Manual evidence with no thresholds; CI uploads a run as the `cpp-benchmarks` artifact. Baseline in `packages/cpp/README.md`.
- **Formatting:** use the pinned clang-format, never the system one. The version is `CLANG_FORMAT_VERSION` in `.github/workflows/cpp.yml`, and `packages/cpp/README.md` ("Formatting") has the `uvx --from clang-format==<version>` command.

## What C++ Does Not Have

The full list is in [docs/language-parity.md](https://github.com/lushly-dev/afd/blob/main/docs/language-parity.md); `alfred parity` budgets the missing names (`alfred/tests/test_parity.py`). What a caller trips over:
- **No MCP client or JSON-RPC types.** The only MCP server is the opt-in `afd::mcp_stdio`: stdio, the individual (default), grouped, lazy and hybrid strategies (hybrid needs `first_class_tools`, checked by `create`), the meta-tools, the context tools and the bootstrap commands. Other transports live in hosts.
- **No tracing middleware,** connectors, `CommandParameter` builders or streamable-command metadata.
- **`output_schema` is stored but never emitted, and `prerequisites` only as `requires` in tool `_meta` and `afd-help`.**
- **The JSON Schema subset rejects `pattern`, `format`, `const` and the combinators.** Rust's whole-schema path accepts `const`; C++ does not.
- **By design:** pipeline conditions stay validated JSON (no typed condition structs), `CancellationSource` replaces timeout controllers, and there is no `createCommandRegistry`.
