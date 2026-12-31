---
name: flutter-engineering-guardrails
description: >-
  Use when creating, reviewing or refactoring Dart libraries, packages, CLI tools,
  services or Flutter apps. Applies to Dart types, public APIs, Futures/Streams,
  resource ownership, isolates and dependency migrations, as well as Flutter
  widgets, state, navigation, lifecycle, layout and performance.
license: MIT
compatibility: Dart SDK for Dart checks; Flutter SDK for Flutter packages. Bundled auditor requires Dart >=3.13.0 <4.0.0 (independent of target SDK).
metadata:
  version: "1.4.0"
  family: "engineering-guardrails"
---

# Dart and Flutter engineering guardrails

**Simplicity first — flat by default, minimal hops:** write direct, concrete Dart/Flutter with the fewest justified moving parts. Keep each flow readable top-to-bottom in under 30 seconds instead of defaulting to `View → ViewModel → UseCase → Repository → DataSource → Entity/DTO Mapper` chains, single-implementation `abstract interface` wrappers, pass-through classes, DI containers, or empty subfolder trees (`types/`/`interfaces/`/`usecases/`/`mappers/`). Start with local state or 1–2 flat colocated files per feature ([Progressive Structure Ladder](references/architecture-and-modularity.md#progressive-structure-ladder)) and pass the [Abstraction Budget Gate](references/architecture-and-modularity.md#abstraction-budget-gate) before adding any new layer, interface, or package. In repos that already use layered folders, keep their convention, copy the simplest sibling rather than the most elaborate one, and keep legitimate UI-vs-I/O and native/FFI boundaries intact. Test directly with `WidgetTester` and real contracts or thin fakes at the I/O edge instead of inventing `UseCase`/repository seams just to mock.

Work from the affected pubspec, callers and resolved SDK. Keep pure Dart independent of Flutter. Trace resource ownership through cancellation, errors and disposal. When listeners or writers can call back into a controller, publish consistent state before invoking them. Handle immediate success, synchronous throws and delayed completion; a finite chain of legal retries must finish without growing the stack.

Test the public contract across both immediate and deferred scheduling. To exercise a join, hold the first write open with a Completer and wait for the writer-start event before joining. A synchronous throw may already have finished when flush returns; a later call can legitimately be a new attempt. Await an observable event before inspecting calls.

## Run the checks

`<skill-dir>` is the folder that holds this file (the "Base directory" line, when the host prints one). The user's project is somewhere else, so give the launcher its full path and run it from the project root. On a host without a POSIX shell use `scripts/run-audit.ps1` with the same arguments.

| Need | Command |
|---|---|
| Leads the analyzer has no lint for (`--changed` limits it to the current diff) | `sh "<skill-dir>/scripts/run-audit.sh" --root . --format agent` |
| Trace UI/ViewModel action hops and flag `PINBALL_INDIRECTION` | `sh "<skill-dir>/scripts/run-audit.sh" trace --root . --format agent` |
| Done-check: format, analyze, tests, audit, test count | `sh "<skill-dir>/scripts/run-audit.sh" gate --root .` |
| Playbook for one reported rule | `sh "<skill-dir>/scripts/run-audit.sh" explain <rule>` |
| Read, or record with `--add "..."`, the project's own rules | `sh "<skill-dir>/scripts/run-audit.sh" rules --root .` |

The launcher sets memory limits and resolves its own dependencies on first use. An audit exits 0 whatever it finds; `gate` exits 1 when a check fails. `gate` runs the project's tests and keeps its state in `.flutter-guardrails/` in the project, so use it when you may write there and mention the folder in your report. Exit 75 or 127 means the auditor could not start: continue with the project's own analyzer and tests and the searches in [refactor-audit](references/refactor-audit.md). For `watch`, `doctor`, `init` and PR output, run it with `--help`.

Read auditor results with `--format agent` or `gate`. The `json`, `sarif` and `guardrails` formats are for CI: send them to a file with `--output FILE`.

## Pick a mode

Load only the active one: [audit](modes/audit.md) to review or diagnose, [implement](modes/implement.md) for a feature or bug fix, [refactor](modes/refactor.md) for cleanup that keeps behavior, [deep-refactor](modes/deep-refactor.md) for architecture work the user asked for. When the skill is invoked with arguments, a leading mode name selects the mode and the rest is the scope.

Open [engineering-guide.md](engineering-guide.md) only for wider audits, R0a version migrations, or cross-cutting architecture; for [lifecycle](references/async-lifecycle-and-errors.md) or [native bridges](references/native-bridge-contracts.md), read only the relevant section. Keep audits read-only unless edits are requested. Confirm a defect with a reachable trigger, violated contract and failing outcome; check the nearest valid case. Report what ran and any uncovered scope. A review can finish with zero confirmed defects.

## Use what the host offers

- **Dart/Flutter MCP or LSP tools available:** use them for symbol lookup, references and the source of resolved packages.
- **A running Flutter app is reachable and the change affects UI:** hot reload, read the runtime errors and look at the screen before calling it done.
- **Orchestration & subagents:** stay single-agent for focused single-package edits. For multi-package audits (one read-only subagent per package; verify every P0/P1 claim against code yourself), parallel worktree writers (`--write-scope` + `--no-update-baseline`), clean-context adversarial review, or compaction recovery, load [agent-workflow](references/agent-workflow.md).
- **Independent checks:** run them at the same time when the launcher recommends `-j 2` or more; run them one after another at `-j 1`.

## Companion skills

This suite also ships 8 self-contained specialist skills (installed alongside this core skill by default):

- `flutter-layout-and-previews`: adaptive layouts (`LayoutBuilder`, `MediaQuery.sizeOf`), constraint/overflow debugging, and `@Preview` / `MultiPreview`.
- `flutter-routing`: R2-aware `go_router`, `StatefulShellRoute`, path URL strategy, and Android/iOS deep links.
- `flutter-localization`: `flutter_localizations`, `l10n.yaml` (no `synthetic-package`), ARB/ICU formatting, and R0a-aware delegates.
- `flutter-testing`: `package:test`, `package:checks`, leak-free `WidgetTester` tests, R2-aware mocking, `integration_test`, and LCOV.
- `flutter-data-and-networking`: injected/closed `http.Client`, timeouts, no `dart:io` in UI/Web, `dart:convert` + pattern matching, `Isolate.run`/`compute`, cached futures.
- `dart-modern-idioms`: Dart 3.13 primary constructors, pattern matching/`sealed` ADTs, strict types, `pub` conflicts, Effective Dart `///` + `{@example}`.
- `dart-cli`: pure-Dart CLIs without `exit(N)`, `CommandRunner<int>`, POSIX exit codes, signals, AOT, and `package:path`/`package:file`.
- `flutter-rust-and-ffi`: `flutter_rust_bridge` contracts/codegen/lifetimes/`StreamSink`/WASM/Release parity, `package:ffigen`, raw `dart:ffi` (`NativeFinalizer`), Native Assets hooks, and `Pigeon`/`MethodChannel` selection.
