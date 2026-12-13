---
name: dotnet10-coding-standards
description: |
  Enforces .NET 10, C# 14, and Native AOT coding standards for Sandvisor,
  synthesizing Microsoft official .NET coding conventions, dotnet/runtime rules,
  Framework Design Guidelines, Microsoft Native Interop best practices, and
  Google C# Style Guide clarity principles. Use whenever writing, reviewing, or
  refactoring C# code, MSBuild configuration, .editorconfig, or Win32/COM/HCS/HCN
  interop code in this repository.
---

# .NET 10 & C# 14 Coding Standards (Sandvisor)

This standard synthesizes Microsoft's official .NET 10 / C# 14 coding conventions (`dotnet/runtime`, Framework Design Guidelines, Native Interop Best Practices) with Google's C# Style Guide clarity and API-surface principles. Where Microsoft and Google differ on surface formatting (such as 2-space K&R vs. 4-space Allman), this project adopts Microsoft's formatting so `dotnet format`, Roslyn analyzers, and IDE defaults stay aligned without friction.

## 1. Compiler, Analyzer, and Project Baseline

Every `.csproj` (via `Directory.Build.props`) must enforce strict compile-time correctness:

- `<TargetFramework>net10.0-windows</TargetFramework>` (or `net10.0` for OS-agnostic logic) with `<LangVersion>14</LangVersion>` and `<Nullable>enable</Nullable>`.
- `<AnalysisLevel>10.0-recommended</AnalysisLevel>` and `<EnforceCodeStyleInBuild>true</EnforceCodeStyleInBuild>` so both `CAxxxx` quality rules and `IDExxxx` style rules run on `dotnet build`.
- `<PublishAot>true</PublishAot>` on executable projects (`Sandvisor.Service`, `Sandvisor.GuestAgent`, `Sandvisor.Cli`, `Sandvisor.App`) and `<IsAotCompatible>true</IsAotCompatible>` on libraries (`Sandvisor.Core`).
- `<BuiltInComInteropSupport>false</BuiltInComInteropSupport>` across all projects; zero `IL2xxx` / `IL3xxx` trimming or AOT warnings.
- Enable `<AvaloniaUseCompiledBindingsByDefault>true</AvaloniaUseCompiledBindingsByDefault>` and `<EnableAvaloniaXamlCompilation>true</EnableAvaloniaXamlCompilation>` on UI projects.

## 2. Formatting and Layout

- **Indentation and braces**: 4 spaces (no tabs), Allman brace style (opening and closing braces on their own lines), file-scoped namespaces (`namespace Sandvisor.Core.Hcs;`), UTF-8 without BOM.
- **Braces on control flow**: Always use braces for multi-line or compound `if`/`else`/`for`/`foreach`/`while` blocks. Never write single-line `if (x is null) throw ...;` on one line.
- **Blank lines and width**: At most one consecutive blank line; keep lines readable (~100–120 columns); break long calls cleanly before binary operators or align multi-line arguments.
- **File layout**: One primary type per file; filename matches the primary type name in `PascalCase.cs`. Place `using` directives at the top of the file outside the namespace, sorted alphabetically with `System.*` first.
- **Explicit visibility & modifier order**: Always state explicit access modifiers (`public`, `internal`, `protected`, `private`), ordered strictly as:
  `public protected internal private new abstract virtual override sealed static readonly extern unsafe volatile async`.
- **Member ordering inside types** (Google + Microsoft clarity):
  1. Nested types, enums, delegates, events
  2. `const`, `static readonly`, and instance fields (at top of type)
  3. Constructors
  4. Properties
  5. Methods (grouped public -> internal -> protected -> private; keep interface implementations grouped)

## 3. Naming Conventions

- `PascalCase`: Namespaces, classes, records, structs, methods (including local functions), properties, events, enum types and members, and ALL constants (`public`, `internal`, `private`, and local `const`).
- `I`-prefix: Interfaces (`ISandboxRuntime`).
- `Attribute`-suffix: Custom attributes. `Async`-suffix: Asynchronous methods returning `Task` / `ValueTask`.
- `camelCase`: Parameters, local variables, and primary constructor parameters.
- `_camelCase`: Private and internal instance fields (`private readonly IHcsClient _hcsClient;`).
- `s_camelCase` / `t_camelCase`: Private and internal `static` / `[ThreadStatic]` fields (`static readonly`, never `readonly static`).
- **Acronyms**: Two-letter acronyms stay uppercase (`IO`, `IP`, `OS`, `UI`); three-or-more-letter acronyms use `PascalCase` (`HcsClient`, `HcnNetwork`, `RdpSession`, `VhdxDifferencingDisk`, `AclRule`). Exception: P/Invoke interop signatures and Win32 constants match the exact native C SDK symbol names.
- **Clarity**: Avoid abbreviations and single-letter names (except simple loop indices); prefer `nameof(...)` over string literals; avoid `this.` unless disambiguating.

## 4. C# 14 & Modern .NET 10 Language Guidelines

- **Built-in type keywords**: Always use C# keywords (`int`, `uint`, `string`, `nint`, `nuint`) instead of BCL names (`Int32`, `UInt32`, `String`), including static calls (`int.Parse`). Use `int` by default; use unsigned types (`uint`, `ushort`, `ulong`) only when matching Win32/HCS/HCN schemas or bitmasks.
- **Judicious `var` and target-typed `new()`**: Use `var` ONLY when the concrete type is explicitly visible on the right-hand side (`var options = new SandboxOptions();`). Never hide non-obvious method return types behind `var`. Use target-typed `new()` only when the type is stated on the left-hand side of the same statement.
- **Seal by default**: Mark internal and private classes `sealed` (or `static`) unless explicitly designed for inheritance. Sealing improves both clarity and Native AOT devirtualization.
- **C# 14 features**:
  - Use the `field` contextual keyword for properties that only need guard logic or normalization without declaring manual backing fields.
  - Use null-conditional assignment (`session?.State = SandboxState.Draining;`) when skipping work on null receivers improves clarity.
  - Use collection expressions (`[]`, `[a, b]`) and first-class `Span<T>` / `ReadOnlySpan<T>` conversions for zero-allocation buffer and path handling.
  - Use `nameof(List<>)` for unbound generic diagnostics.
  - Use primary constructors only on small, concise types; in larger services, assign parameters explicitly to `private readonly _fields`.
- **Container & API surface discipline** (Google C# Style Guide + Framework Design Guidelines):
  - Input parameters accept the least capable interface needed (`IReadOnlyList<T>`, `IReadOnlyCollection<T>`, `ReadOnlySpan<T>`). Accept `IEnumerable<T>` ONLY if the method iterates at most once.
  - Prefer `List<T>` / `IReadOnlyList<T>` over mutable arrays in public APIs; use arrays only for fixed-size buffers or interop.
  - Prefer named `record` / `record struct` / `class` types over `Tuple<>` or multi-element value tuples in public signatures.
  - Use `extension` members / extension methods sparingly — ONLY for types whose source you do not own, and only for general, core operations.
  - Keep LINQ concise; switch to straightforward imperative loops rather than deeply chained LINQ queries.
  - Promote non-trivial or repeated lambdas (>2 statements) to named methods or local functions.
  - Use `struct` only for small, immutable value semantics (`readonly record struct`); use `class` or `record class` by default.
  - Prefer `const` or `readonly` everywhere; never scatter magic numbers or raw GUID literals inline.

## 5. Error Handling, Async, and Resource Lifetimes

- **Exceptions**: Catch only specific exceptions you can meaningfully handle or translate at a boundary. Never write bare `catch (Exception)` blocks that swallow failures silently. Throw specific standard or domain exceptions with actionable messages (include Win32 `HRESULT` / HCS JSON error details when native calls fail).
- **Async / Cancellation**: Use `async`/`await` for all I/O, HCS/HCN, Named Pipe, and HvSocket operations. Accept `CancellationToken cancellationToken = default` on all async methods. Never block synchronously on tasks (`.Result`, `.Wait()`). Use `.ConfigureAwait(false)` in non-UI projects (`Sandvisor.Core`, `Sandvisor.Service`, `Sandvisor.GuestAgent`).
- **Unmanaged resources**: Wrap every OS handle (`HCS_SYSTEM`, `HCS_OPERATION`, `HCN_NETWORK`, `HCN_ENDPOINT`, VHD handle, Job Object handle) in a dedicated `SafeHandle` subclass. Never write raw finalizers (`~Foo()`) to clean up unmanaged handles. Dispose deterministically with `using` / `await using`.

## 6. Native AOT & Windows Interop Rules

- **Zero runtime reflection**: All JSON serialization (especially HCS/HCN documents, IPC envelopes, and persisted configs) MUST use `[JsonSerializable]` source-generated `JsonSerializerContext` overloads. Never call reflection-based `JsonSerializer.Serialize` / `Deserialize`.
- **Source-generated P/Invoke**: Use `[LibraryImport]` or `CsWin32` configured with `"allowMarshaling": false` and `[assembly: DisableRuntimeMarshalling]`. Avoid legacy `[DllImport]` unless required by `SYSLIB1054`. Group native imports into internal static classes named after the target DLL (`ComputeCore`, `ComputeNetwork`, `VirtDisk`, `Kernel32`).
- **Native callbacks**: Use unmanaged function pointers (`delegate* unmanaged[Stdcall]<...>`) and `[UnmanagedCallersOnly]` with strictly blittable parameter and return types (no `bool` or `char` in unmanaged export signatures) instead of marshaled `Delegate` instances.
- **Source-generated COM**: Use `[GeneratedComInterface]` / `[GeneratedComClass]` / `ComWrappers` (including `Devolutions.MsRdpEx` generated mode). Never use legacy `[ComImport]` (`IL3052`).
- **Compile-time DI & MVVM**: Register dependencies explicitly at startup or via compile-time source generators; use `CommunityToolkit.Mvvm` source generators (`[ObservableProperty]`, `[RelayCommand]`) with compiled XAML bindings.

## 7. Clean Refactoring & Upgrade Discipline

- **Never add speculative internal shims or dead wrappers.** Do not keep obsolete internal abstractions, unused dual-path wrappers, or speculative fallback branches when refactoring in-memory contracts, internal services, or IPC messages compiled together in one release.
- **Complete atomic internal refactors.** When updating an internal contract, model, or IPC message, update every producer, consumer, and test cleanly in one single pass and delete the obsolete code immediately.
- **Protect persisted user state and release upgrades.** For persisted user state (`state.json`), SQLite telemetry schemas, VHDX storage chains, GuestAgent hot-updates, hibernated `.vmrs` files, and Setup installer upgrades across releases, follow `.claude/skills/sandvisor-upgrade-lifecycle/SKILL.md`.
