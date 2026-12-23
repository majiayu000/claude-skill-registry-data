---
name: practice-dart
description: 'Use when writing, reviewing, or refactoring Dart code such as CLIs, servers, packages, and SDK upgrades. Not for Flutter widget trees or store deployment.'
---

# Dart practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill lists the Dart 3.10 to 3.14 changes an agent would miss, the analysis options to enable, and the packages to pick, so that the code passes the analyzer on the first run.

## Before you write

Grounded on 2026-12-12 against Dart SDK 3.14.3, `package:test` 1.34.0, `very_good_analysis` 11.1.0, and `package:http` 1.7.0.

Read the `pubspec.yaml` SDK constraint and the nearest `analysis_options.yaml` before changing any Dart file. The constraint gates which language features compile, so code that uses a newer feature than the constraint allows fails analysis. The project's pinned SDK and dependency versions win: never raise a constraint unless the task asks, and run `dart migrate` only when the task names an SDK upgrade. You touch only the files the task names, plus the `pubspec.yaml` and `analysis_options.yaml` that cover them, and you change nothing remote.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Linter | `very_good_analysis` | `package:lints` recommended set | a stricter maintained set that rejects more weak programs before they run; 11.1.0 requires SDK `^3.14.0` |
| Analysis options | analyzer `strict-inference` with `strict-casts` and `strict-raw-types`, or the 3.13 lint rules `no_dynamic_casts` and `no_raw_types` | default lenient inference | implicit casts out of `dynamic` and raw generic types fail at analysis time. `very_good_analysis` 11.1.0 sets the three analyzer options and does not enable the lint rules; both forms are current, so follow the form a project already uses |
| Property testing | `package:kiri_check` | `package:glados` | a stable 1.x package with generators, shrinking, and stateful testing integrated with `package:test`; `glados` stopped on SDK `<3.0.0` |
| Error handling | `sealed` failure hierarchies with an exhaustive `switch`, and `on` clauses for exceptions | `package:dartz` `Either` | first-party `sealed` hierarchies are checked for exhaustiveness |
| HTTP client | `package:http` | `package:dio` | the Dart-team client covers the same calls with a smaller maintained surface |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Area | Stale form | Current form | Since |
|---|---|---|---|
| Non-declaring parameters | `void f(final int x)` or in-body `C(final int x)` | `void f(int x)`; `final` and `var` are reserved for primary-constructor declaring parameters, so write `class C(final int x);` to declare a field | 3.13 |
| Primary constructors | used under an SDK constraint below 3.13 | the constraint must be 3.13 or later, or analysis fails | 3.13 |
| Construction | factory-heavy code with manual field copies | primary constructors that declare fields in the header; the `use_declaring_parameters` lint points at candidates | 3.13 |
| Optional fields | positional fields with nullable sentinels | private named parameters through `this._field`; the leading `_` is omitted at the call site | 3.12 |
| Non-future values | `Future.value(42)` | `Future.syncValue(42)`; the `future_sync_value` lint added in 3.14 flags `Future.value` on sync values; keep `Future.sync(() => work())` when synchronous code can throw | 3.10 method, 3.14 lint |
| Yield point | `Future.delayed` with no callback | `Future.pause` | 3.13 |
| Construction site | repeating the type name | dot shorthands that omit the type where context makes it clear | 3.10 |
| Unmodifiable collections | `List.unmodifiable(items)`, `Map.unmodifiable(entries)` | `List.unmodifiableOf(items)`, `Map.unmodifiableOf(entries)`, which keep element types | 3.13 |
| `NetworkInterface.addresses` overrides | `List<InternetAddress>` return type | `List<InterfaceAddress>`; 3.13 narrowed the return type, so old overrides no longer satisfy the interface | 3.13 |
| `dart:js_util` and `package:js` | imported in web code | `dart:js_interop`; `dart2wasm` dropped both in 3.10 and rejects their imports at compile time since 3.11 | 3.10, 3.11 |
| JS type checks | `is` on JS interop types | `isA<JSObject>()`, which also handles prototype-less objects; parse JS values into typed models at the boundary | 3.12 behavior; method since 3.4 |
| Dart functions passed to JS | `allowInterop` casts or `JSExportedDartFunction` | `Function.toJS` and `Function.toJSCaptureThis` with statically known signatures | 3.10 |
| SIMD output | assertions on `toString` lane dumps | `Float32x4`, `Int32x4`, and `Float64x2` print `V128`; `min` and `max` on `Float32x4` and `Float64x2` follow IEEE 754 NaN rules | 3.14 |
| `Process.start` on macOS | a relative executable name | an absolute path; the parent `PATH` now resolves the lookup, so a relative name can launch a different binary | 3.14 |
| Running programs | the VM binary run directly | `dart run`; the `dart` CLI and the VM are separate executables | 3.10 |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run each command under `timeout`, and prefer the project's own scripts when they exist.

```sh
timeout 300 dart analyze
timeout 120 dart format -o none --set-exit-if-changed .
timeout 600 dart test
```

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
