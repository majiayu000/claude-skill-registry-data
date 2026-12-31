---
name: flutter-rust-and-ffi
description: >-
  Use when bridging Rust or C/C++ with Dart or Flutter: flutter_rust_bridge
  (flutter_rust_bridge.yaml, frb_generated, RustLib.init, #[frb(sync)] vs async,
  RustAutoOpaque/RustOpaque lifetimes, StreamSink, Cargokit/Native Assets,
  WASM/Web), dart:ffi and package:ffigen (FfiGenerator, NativeFinalizer),
  Native Assets hooks (hook/build.dart, hook/link.dart, record_use), or
  Pigeon/MethodChannel native boundary contracts.
license: MIT
compatibility: Dart SDK; Rust toolchain and pinned flutter_rust_bridge_codegen for Rust bridges; clang/C toolchain for ffigen and native_toolchain_c.
metadata:
  version: "1.4.0"
  family: "engineering-guardrails"
---

# Rust Bridges, C/C++ FFI, and Native Assets Contracts

Treat every Dart/Flutter ↔ native boundary as **one shared contract** spanning both languages, build configuration, and packaging. Apply alongside `flutter-engineering-guardrails` (R0a, R1–R4, R7–R10). Never turn a localized fix into a cross-language rewrite or bridge migration unasked.

## 1. Choose the Right Bridge Mechanism (R2-Aware)

Use the bridge the repository already uses. When introducing a new native boundary, pick the smallest tool that matches the contract:

| Boundary Need | Preferred Mechanism | Trade-off |
| --- | --- | --- |
| Rust crate ↔ Dart/Flutter (structs, enums, `Result`, streams, opaque handles, async, Web/WASM) | `flutter_rust_bridge` (FRB) | Generates safe Rust + Dart glue, async pool, and codecs; requires pinned `flutter_rust_bridge_codegen` |
| C/C++ library with `.h` headers, or minimal stable `extern "C"` Rust ABI | `package:ffigen` + Native Assets (`hook/build.dart`) | Thin zero-runtime-overhead ABI; manual ownership, error codes, and async marshaling |
| OS platform SDK APIs (camera, Bluetooth, Keychain, Windows WinRT) | `Pigeon` (or existing `MethodChannel` / `EventChannel`) | Type-safe host-platform messaging without bundling a C/Rust toolchain |

## 2. `flutter_rust_bridge` Engineering Workflow

### Contract and Codegen Discipline (R0a & R1)
1. **Inspect both sides before editing:** `flutter_rust_bridge.yaml`, `pubspec.yaml` / `pubspec.lock`, `Cargo.toml` / `Cargo.lock`, the **pinned** `flutter_rust_bridge_codegen` version, Rust API modules, and generated outputs (`frb_generated.*` on both Rust and Dart sides).
2. **Trace callers on both sides:** search symbol names in both Rust and Dart whenever signatures, **semantics**, error encoding, ordering, config, or generator version change.
3. **Regenerate cleanly:** run the project's pinned generator version only when inputs, semantics, config, or generator version require it. Review generated diffs separately from hand-written code. **Never hand-edit generated `frb_generated.*` files** and never regenerate unrelated bindings.
4. **Compatibility:** preserve released signatures and behavioral contracts, or explicitly version/document the migration when older callers or persisted payloads may still interact.

### Sync vs Async, Isolates, and Tokio Safety
- **Keep blocking and CPU-heavy Rust work off the UI isolate.**
- Reserve `#[frb(sync)]` strictly for fast, bounded, in-memory, non-blocking calls.
- Use FRB's default async worker dispatch (or an explicit Rust runtime) for file/network I/O, compression, crypto, indexing, or heavy compute. Remember: a Dart `Future`-returning signature alone does **not** prove work runs off the UI thread or without blocking an async executor.
- **Inside Tokio/async Rust:** never run blocking syscalls or long CPU loops directly on async worker threads—offload via `tokio::task::spawn_blocking` or a dedicated thread pool so concurrent streams and heartbeats do not stall.

### Ownership, Lifetimes, and Opaque Handles
- Give every `RustAutoOpaque<T>` / `RustOpaque<T>` handle a **single clear Dart owner** with deterministic teardown (`dispose()` / `close()`).
- Do **not** rely solely on GC finalizers for scarce OS resources (file descriptors, sockets, DB connections, locks, GPU buffers). Treat finalizers as a safety backstop only.
- Guard against double-dispose and use-after-dispose (return a clear typed error or no-op only where documented by the contract; never silently access dropped state).
- Avoid holding `RustAutoOpaque` write locks across `.await` points or re-entrant Dart callbacks—deadlocks across the bridge are hard to diagnose.

### Error Mapping and Panic Safety
- Return `Result<T, E>` (prefer typed error enums with context over opaque strings; use `anyhow::Result` only when the app treats errors as displayable diagnostics). Map errors to typed Dart exceptions—never swallow native failures or collapse distinct failure modes into `null`.
- **Never let a Rust panic unwind across an `extern "C"` boundary** (undefined behavior). On raw FFI wrappers, wrap entrypoints in `std::panic::catch_unwind` and convert panics into a documented error code/payload. Avoid `.unwrap()` / `.expect()` on untrusted or external inputs inside exported bridge functions.

### Types, Precision, and Streams
- **Integer widths on Web/WASM:** `i64` / `u64` / `usize` exceed JavaScript's safe 53-bit integer range—verify FRB's `PlatformInt64` / `BigInt` mapping and test large boundary values (e.g., `> 2^53`).
- **Schema parity:** verify `Option<T>`, enums/discriminants, byte buffers (`Vec<u8>` ↔ `Uint8List`), UTF-8 strings, and missing/unknown fields in serialized payloads with a real cross-language round-trip test.
- **`StreamSink<T>` lifecycle:** define ordering, bounded backpressure or explicit drop/coalesce policy, cancellation propagation back to the Rust producer, and awaited producer shutdown. A Dart timeout or `subscription.cancel()` alone does **not** prove the Rust task stopped—verify late events cannot write to a closed sink or disposed handle.

### Loading, Packaging, Web/WASM, and Release Parity
- **Initialization & tests:** initialize via `RustLib.init()` once at startup; use `ExternalLibrary` overrides in desktop/VM tests to load the freshly built local artifact explicitly.
- **Build pipeline:** verify how each target builds and bundles the Rust artifact (Native Assets hook vs Cargokit vs CMake/Gradle/Xcode), including target triples, Cargo features, and `debug` vs `release` profiles.
- **Web / WASM:** multithreaded `wasm32` builds require cross-origin isolation headers (`Cross-Origin-Opener-Policy: same-origin` and `Cross-Origin-Embedder-Policy: require-corp`). Verify single-threaded fallback or surface a clear error when headers are absent.
- **Release identity:** connect the exact Cargo lock/features/profile to the DLL/so/dylib/wasm loaded at runtime—a passing Debug VM or widget test does **not** prove Release installer/mobile packaging works.

## 3. C/C++ FFI (`package:ffigen`), Raw `dart:ffi`, and Native Assets

### Generated Bindings with `package:ffigen`
- Do **not** hand-write `DynamicLibrary.lookup`, `@Native` externs, or raw `Struct` layouts when C/Objective-C headers exist.
- Place the `FfiGenerator` script at `tool/ffigen.dart`, keep third-party headers under `third_party/` (or `src/`), and emit `.g.dart` outputs (e.g., `lib/src/third_party/<lib>.g.dart`).
- Apply tight positive inclusion filters (`Functions.includeSet` / selective `include` closures) rather than binding entire system libraries.
- Provide an `Output.preamble` carrying the upstream library copyright/license and an auto-generation warning. Regenerate after header changes and verify with `dart analyze`.

### Raw Pointer Ownership and `NativeFinalizer`
- Allocate temporary C buffers with `calloc`/`malloc` (`package:ffi`) and **always** free them in `try`/`finally` on the owning side.
- For long-lived native handles wrapped in a Dart class, attach a `NativeFinalizer` as a leak backstop **and** expose an explicit `close()`/`dispose()` that detaches the finalizer (`detach`) before freeing to prevent double-free or use-after-free.
- Never retain pointers into Dart-managed memory or stack buffers after a callback returns.

### Native Assets Hooks (`hook/build.dart` & `hook/link.dart`)
- Use `package:hooks` and `package:native_toolchain_c` to build C/C++ sources into **Code Assets** automatically during `dart run`, `dart test`, `dart build`, and `flutter run`.
- When downloading precompiled dynamic libraries instead of compiling locally, validate SHA-256 checksums, pin immutable URLs/versions, and support offline user-define overrides.
- For production size reduction, enable `recordUse: (_) => true` under `Functions`, configure `Output.recordUseMapping` (`.g.dart`), and strip unused native symbols in `hook/link.dart`.
- Confirm host C compiler toolchains (MSVC/clang/gcc) exist before relying on local compilation.

## 4. Cross-Boundary Verification Contract

Run and report **both** sides separately using `PASS` / `FAIL` / `UNVERIFIED` / `N/A`:

1. **Native side:** `cargo test` (and `cargo clippy` / `cargo check --target <triple> --features <features>`) for Rust; C unit tests/build for C/C++.
2. **Dart/Flutter consumer side:** run real integration tests loading the compiled native library (round-trip types, errors, opaque disposal, stream cancellation/teardown, and large-value/UTF-8 edge cases).
3. **Target parity:** record which OS, architecture, Cargo/build profile (Debug vs Release), and packaging path were actually executed. Mock-only Dart tests and inspected-only native files **never** establish ABI compatibility or Release parity.
