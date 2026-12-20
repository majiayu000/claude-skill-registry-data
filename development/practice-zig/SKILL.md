---
name: practice-zig
description: 'Use when writing, reviewing, or refactoring Zig code against the current stable toolchain. Not for C or C++ sources.'
---

# Zig practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill changes how an agent writes Zig for the 0.17 toolchain: the `Init`, `Io`, unmanaged container, and builtin forms that replaced the 0.14 APIs, and the gates that prove the result.

## Before you write

Grounded on 2026-12-12 against Zig 0.17.1.

Read `build.zig`, `build.zig.zon`, and `src/root.zig` first. The `.minimum_zig_version` field and the pinned toolchain win over this skill. Never raise a pin unless asked.

- Run `zig version`. Keep ZLS on the release for the same Zig minor, and upgrade both together: the 0.17.0 maker and configurer split broke the old ZLS integration.
- `.fingerprint` identifies the package; never edit it by hand.
- `zig fetch --save <url>` records a dependency in `build.zig.zon`; `zig build --fetch` resolves the tree before an offline build.
- The `zig init` template ships a `std.testing.fuzz` case driven by `std.testing.Smith`.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Linter | Compiler diagnostics from `zig build` and `zig ast-check`, with matching ZLS | `zlint`, `ziglint`, `zigvet` | The compiler ships with both commands. Each third-party linter sets its own minimum Zig version; see `references/versions-and-sources.md`. |
| Property testing | `std.testing.fuzz` with `std.testing.Smith` | `minish`, `zigcheck` | Part of the standard library, and the init template teaches it. Both others are third-party packages. |
| CLI parsing | `zig-clap` (the version in `references/versions-and-sources.md`) | hand-rolled argument loops | The standard library ships no argument parser. |
| C interop | The official ZSF `translate-c` package | `@cImport`, `b.addTranslateC` | `@cImport` was removed and `std.Build.Step.TranslateC` is deprecated in 0.17. |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| `pub fn main() !void` that reads argument or environment globals | `pub fn main(init: std.process.Init) !void`; `init.gpa`, `init.arena`, `init.io`, `init.minimal.args`. `Init.Minimal` gives raw args and environment only. `iterate()` on args does not compile on Windows or WASI; use `iterateAllocator(gpa)` | 0.16 |
| Blocking or nondeterministic call with no `Io` parameter | Pass one `Io` value into every such function; tests use `std.testing.io` | 0.16 |
| `std.io.getStdOut().writer().print(...)`, `std.io.bufferedWriter` | `Io.File.Writer` with `io` and a buffer; print through `&writer.interface`; call `flush()` | 0.15 |
| `file.writer(&buf)` | `file.writer(io, &buf)`, then `.interface` | 0.16 |
| `std.fs.File`, `std.fs.Dir`, `std.fs.path` | `std.Io.File`, `std.Io.Dir`, `std.Io.Dir.path`; `std.fs.path` is deprecated | 0.16 |
| `dir.readFileAlloc(gpa, path, max)` | `dir.readFileAlloc(io, path, gpa, .limited(n))` | 0.16 |
| `std.fs.getAppDataDir` | Removed; the 0.16 notes say applications should keep this logic themselves, or use a third-party known-folders package | 0.16 |
| Managed `std.ArrayList` or `std.array_list.Managed` | `std.ArrayList(T) = .empty`; pass `gpa` to each call; `defer list.deinit(gpa)`; `Managed` is deprecated | 0.17.1 std source |
| `getLast`, `getLastOrNull` | `last()` returns `?T`; `lastPtr()` returns `?*T`; both old names are deprecated | 0.17 |
| `std.mem.indexOf`, `BoundedArray`, `containsAtLeastScalar(T, slice, count, value)` | `std.mem.find`, `findScalar`; `BoundedArray` is removed; `containsAtLeastScalar(T, list, element, minimum)` with swapped arguments | 0.17 |
| `std.heap.stackFallback`, `StackFallbackAllocator` | `std.heap.BufferFirstAllocator` over a caller buffer | 0.17 |
| `std.heap.DebugAllocator`, `ThreadSafeAllocator` | `SafeAllocator`; `DebugAllocator` is deprecated; `ThreadSafeAllocator` is absent from `std.heap`; `ArenaAllocator` is thread safe when its child allocator is | 0.17 |
| Generic `DoublyLinkedList(T)` | Non-generic; embed `std.DoublyLinkedList.Node` and recover the owner with `@fieldParentPtr` | 0.17.1 std source |
| `errdefer \|err\| ...` with a capture | `errdefer` with no capture; wrap the call in a function with `catch` and log there | 0.17 |
| `@Type(...)` | `@Int`, `@Struct`, `@Enum`, `@Union`, `@Tuple`, `@Pointer`, `@Fn`, `@EnumLiteral` | 0.16 |
| `@bitCast` on an `extern struct` or `extern union` | `@ptrCast` to an `*align(1)` pointer, or an `extern union` | 0.17 |
| `void{}`, `i0` | `{}`, `u0` | 0.17 |
| `std.math.divCeil(a, b) catch unreachable` | `@divCeil`, `@divTrunc`, `@divFloor`, `@divExact` | 0.17 |
| `usingnamespace` | Explicit declarations and re-exports | 0.15 |
| `std.lang.OptimizeMode` with `Debug`, `ReleaseSafe`, `ReleaseFast` | `std.lang.Optimize` with `debug`, `safe`, `fast`, `small` | 0.17 |
| `std.meta.fieldInfo`, `fieldNames`, `fieldTypes` | `@typeInfo`; the old names are deprecated | 0.17 |
| `std.fmt.allocPrint` | `allocator.print` on `mem.Allocator` | 0.17 |
| `std.zon.parse.fromSlice` with the old shape | `fromSlice(T, .{ .gpa = gpa, .arena = arena, .source = s, .diagnostics = &d })` | 0.17 |
| `switch` on an error set with an out-of-set prong, or with every capture discarded | Out-of-set prongs with `=> comptime unreachable` are allowed; a prong capture cannot be discarded in every prong | 0.16 |
| `{}` to call a format method | `{f}` calls `format(self, *std.Io.Writer)`; `{t}` prints enum tags and error names; `{b64}` prints base64; `{q}` prints double-quote escaped text | 0.15 for `{f}` |
| `async` and `await` keywords; `std.Thread.Pool` | `io.async` with a held `Future(T)`; settle each task with `await` or `cancel`, since `cancel` also releases it; group siblings with `Group`; use `Queue(T)` for producer and consumer work, `Select` for wait-any, and `Batch` for several operations at once. Cancellation arrives as `error.Canceled`: propagate it, rearm with `io.recancel`, or make it unreachable with `io.swapCancelProtection` | keywords: regressed in 0.11; `Thread.Pool`: 0.16 |
| `@cImport`, `b.addTranslateC` | ZSF `translate-c` package: `zig fetch --save git+https://codeberg.org/ziglang/translate-c#zig-0.17.x`, then `Translator.init` and wire `translator.mod` into the module | 0.17 |
| `findProgram` at configure time for a vendored tool | `findProgramLazy` at make time; only `findProgram` poisons the configure cache | 0.17 |
| `error.SkipZigTest` inside a fuzz case, expected to stop the fuzzer | Discards that input; the fuzzer keeps running | 0.17.1 std source |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run the project's own steps when they exist. Otherwise run each line under `timeout`.

- `timeout 120 zig fmt --check src build.zig build.zig.zon`
- `timeout 120 zig ast-check src/root.zig`
- `timeout 600 zig build`
- `timeout 600 zig build test`
- `timeout 900 zig build test --fuzz=10K -Doptimize=fast`

Notes: `--fuzz` with no limit runs forever and turns on the web interface, so a gate always passes a limit (suffixes and the target list: see `references/testing.md`).

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | the task checks a toolchain version, a release date, or a third-party package |
