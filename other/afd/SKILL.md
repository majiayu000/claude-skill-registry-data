---
name: afd
description: >
  Agent-First Development (AFD) rules: the honesty check, jobs (JTBD scenarios)
  before commands, CommandResult and errors, naming, meta-tools and the CLI. Use
  when planning a feature, designing commands or asking how AFD works; for code,
  use afd-typescript, afd-python, afd-rust or afd-cpp.
---

# Agent-First Development

Agents are first-class users. Every capability is a command before any UI exists, and the UI is a
thin caller of the same commands.

## The honesty check

> "If it can't be done via CLI, the architecture is wrong."

No UI-only code paths: business logic lives in handlers, and people and agents run the same
commands, so what you prove at the CLI is exactly what the UI and every agent get. Ephemeral or
derived UI state (hover, focus, local sorting) is not a command; see
[command-schema.md](references/command-schema.md).

## Workflow

1. **Start from the jobs.** Before specifying a feature's commands, write each job it serves as
   a `*.scenario.yaml` against the drafted commands, and change the plan where a job cannot be
   written. The steps and the checks are in [jobs-first.md](references/jobs-first.md).
2. **Define** the command: input schema, description, the error codes it returns, and the
   metadata agents plan with (`output`, `examples`, `requires`, `contexts`, `mutation`,
   `destructive`, `approval`).
3. **Validate** it with `afd call` and `afd validate --surface`. Don't start the UI until the CLI
   call works.
4. **Surface** it: the UI calls the command and shows its `reasoning`, `confidence` and `warnings`.

To fix a bug, reproduce it with `afd call`, fix it in the handler, and confirm it at the CLI before
looking at the UI.

## Command rules

- **Names** are `domain-action` kebab-case with at least two segments (`todo-create`,
  `user-get`), the same in every language (`validateCommandName`). No dots, camelCase or
  underscores. TypeScript's `defineCommand` only warns on a bad name; `afd validate --surface`
  reports it as an error.
- **Results**: `success(data, { reasoning, confidence, warnings, suggestions })` or
  `error(code, message, { suggestion, retryable, details })` (`failure()` takes a whole
  `CommandError`); Python, Rust and C++ have equivalents. Normative JSON Schemas for
  `CommandResult`, `CommandError`, `BatchResult`, `PipelineResult` and `StreamChunk` live in
  [`spec/schema/`](https://github.com/lushly-dev/afd/blob/main/spec/schema/README.md). Every error emitted by a command or engine
  should carry a `suggestion` saying how to recover: `Use todo-list to see available todos` (it is
  optional in the wire schema so consumers tolerate compact errors). Where the step is one a
  program can take, also set `recovery` ([`spec/recovery.md`](https://github.com/lushly-dev/afd/blob/main/spec/recovery.md)):
  `{ kind: 'call', command: 'todo-list' }`, `fix-input`, `retry` (with `retryable: true`),
  `external` or `stop`. Name in `recovery.command` only a command the caller can call, and name
  the same command in the prose.
- **Error codes** come from the shared catalog first: `ErrorCodes` / `ERROR_CODE_CATALOG` in
  `packages/core/src/errors.ts`, with meaning, retryability, profile and the reserved `HOST_`
  host-code prefix in [`spec/error-codes.md`](https://github.com/lushly-dev/afd/blob/main/spec/error-codes.md). Add an application
  code (the todo example's `NO_CHANGES`) only when none fits.
- **Exposure**: a command is private to MCP until it sets `expose: { mcp: true }`. Over MCP a
  private command answers `COMMAND_NOT_FOUND`, exactly like an unknown name.
- **`requires`** is planning metadata. Nothing enforces it at runtime.

## Meta-tools

| Tool | Does |
|------|------|
| `afd-call` | Runs any exposed command: `{ command, input }` |
| `afd-batch` | Runs several commands in one call |
| `afd-pipe` | Chains steps; inputs reference `$prev`, `$steps.alias`, `$input` |
| `afd-discover` | Lists commands by category, tag or search, paginated |
| `afd-detail` | Full schemas, examples and metadata for 1 to 10 commands |
| `afd-help`, `afd-docs`, `afd-schema` | Bootstrap tools: list, document, export schemas |
| `afd-context-list`, `-enter`, `-exit` | Context scoping, when the server configures contexts |

Every tool strategy (`individual`, `grouped`, `lazy`, `hybrid`) routes all five meta-tools,
listed or not. On large surfaces an agent runs `afd-discover` → `afd-detail` → `afd-call`. The
default in this checkout is `individual`. Earlier releases, including Python 0.14.0, default
to `grouped`. See [MCP integration](references/mcp-integration.md).

## CLI

| Task | Command |
|------|---------|
| Connect | `afd connect http://localhost:3100/mcp` |
| List tools | `afd tools` (`-c <category>`, `-f json`) |
| Call | `afd call todo-create '{"title":"Test"}'`, or `afd call todo-create title=Test` |
| Call in-process | `afd call <name> '<json>' --module ./dist/registry.js` (runs approvals locally) |
| Lint the agent contract | `afd validate --surface` |
| Replay a journal | `afd replay session.jsonl --module ./dist/registry.js` |
| Read the outcome | Run the CLI with `AFD_FORMAT=json`: JSON output, and exit 0 success, 1 failed, 2 usage, 3 not connected, 4 `OUTCOME_UNKNOWN` |

See the [CLI reference](https://github.com/lushly-dev/afd/blob/main/packages/cli/README.md) for all options.

## Parity

Languages share capabilities and agent-visible behaviour, not identical API names. The capability
matrix and the intended gaps are in [`docs/language-parity.md`](https://github.com/lushly-dev/afd/blob/main/docs/language-parity.md).
The command layer stays framework-agnostic: React and browser integrations belong in ecosystem
layers (UI packages, adapters, examples), outside the core parity target.

## References

| Read | When |
|------|------|
| [jobs-first.md](references/jobs-first.md) | Proposing or specifying a feature that adds or changes commands: jobs as scenario files, checking them before anything is built, what a scenario cannot express |
| [command-schema.md](references/command-schema.md) | `CommandResult` fields, error shape, confidence, batch results, tags, `requires`, what is not a command |
| [mcp-integration.md](references/mcp-integration.md) | Tool strategies, grouped tools, `_meta`, bootstrap and context tools, HTTP endpoints |
| [command-trust-config.md](references/command-trust-config.md) | `destructive`, `confirmPrompt`, `approval`, `expose`, `undoable` |
| [surface-validation.md](references/surface-validation.md) | Reading and fixing `afd validate --surface` findings |
| [telemetry.md](references/telemetry.md) | TypeScript default middleware, middleware order, telemetry sinks |
| [handoff-pattern.md](references/handoff-pattern.md) | A command that hands off to WebSocket, SSE or WebRTC |
| [platform-utils.md](references/platform-utils.md) | `exec`, `findUp` and the GitHub and package-manager connectors |
| [philosophy.md](references/philosophy.md) | Explaining why AFD to a person |

JTBD scenario files, fixtures and test helpers are documented in `packages/testing/README.md`.
In-process agents: afd-directclient. Sign-in: afd-auth.
