---
name: kotlin-architect
version: 1.3.1
description: Kotlin 2.5 language and toolchain standards - K2 compiler, explicit API and null safety, sealed errors, structured concurrency and Flow, kotlinx.serialization, Gradle Kotlin DSL and version catalogs, KSP, ktlint and detekt, KMP-ready day-one library choices and seams. Use when writing, reviewing or scaffolding Kotlin JVM or multiplatform code.
---

# Kotlin Architect

Language and toolchain conventions for Kotlin services, CLIs, libraries and multiplatform modules. Targets **Kotlin 2.5.0** on the K2 compiler with Gradle 9 and JDK 17 or newer to run the compiler. Framework rules belong to their own skills: link [rest-api-architect](../../protocols/rest-api-architect/SKILL.md), [grpc-architect](../../protocols/grpc-architect/SKILL.md), [sql-architect](../../databases/sql-architect/SKILL.md) and [repo-tooling-architect](../../tooling/repo-tooling-architect/SKILL.md). Pinned versions in [STACK.md](STACK.md).

## 1. Language defaults

- **K2 only.** Kotlin 2.4 removed K1; do not keep `-language-version 1.x` or legacy compiler flags. Upgrade the Kotlin plugin instead of pinning old frontend behaviour.
- **`val` first, `var` only for local mutation.** Prefer immutable collections (`listOf`, `mapOf`, `setOf`) and `copy` on data classes over mutating shared state.
- **`sealed interface` for closed hierarchies**, so `when` is exhaustive without `else`. Use `enum class` with `entries` (never `values()`) when every case shares one shape and carries no payload.
- **`data class` for value carriers**, not for entities with behaviour or invariants that a constructor must reject. Use a regular class with a private constructor plus a factory when validation is needed.
- **`@JvmInline value class` for domain ids and units** (for example `UserId`, `DurationMs`), with one factory that validates. Experimental full value classes (`-Xfull-value-classes`) are not production defaults.
- **Context parameters** are stable since 2.4. Use them for cross-cutting receivers; keep required dependencies as explicit parameters on public APIs.
- **Name-based destructuring** uses `(val x, val y)` and is stable in `only-syntax` mode; positional `val (x, y)` keeps position semantics. Prefer component names that match property names.
- **Keep the unused return value checker on** (default in `check` mode since 2.5): a call whose non-`Unit` result is discarded is a warning, not an invitation to add `also {}`. In `when` branches, use an empty block (`null -> {}`), never bare `Unit` (`null -> { Unit }`), which fails under `-Werror` as an unused expression.
- **Type discriminators instead of ints or raw strings:** use `enum class` or named `object` constants for tab indexes, picker sheets, status filters, wire field keys, and deep-link hosts rather than `Int` offsets or repeated string literals.
- **Explicit API mode for libraries** (`explicitApi()`): every public declaration states its visibility and return type. Applications may leave it off.
- **Expression bodies for single expressions**, block bodies for anything with more than one statement. Name arguments when a call has three or more parameters of the same type.
- **Named parameters at call sites**, trailing commas, 4-space indent, one statement per line. Public declarations carry KDoc; private helpers rarely do.

## 2. Null safety and errors

- **No `!!`** unless an invariant was just checked and the check cannot be expressed in the type system; put the reason in a comment. Prefer `?.`, `?:`, `checkNotNull`, `requireNotNull`.
- **No platform types across Java boundaries.** Annotate Java APIs with nullability (JSpecify on new code) so Kotlin sees `String?` or `String`, never `String!`.
- **Expected failures are sealed results**, for example `sealed interface ParseResult { data class Ok(...) ; data class Invalid(val error: DomainError) }`, not exceptions. Exceptions are for programmer errors and unrecoverable invariants.
- **`require`/`check`/`error`** express preconditions (`require` argument, `check` state, `error` unreachable). Do not catch them in production code.
- **`runCatching` swallows `CancellationException`.** Never wrap suspending work without rethrowing cancellation; use `try`/`finally` or `catch (e: CancellationException) { throw e }`.
- **Do not create exceptions for control flow.** A missing optional value is `null` or a sealed result, not a thrown "NotFound".
- **Override `equals`/`hashCode`/`toString`** through `data class` where possible; never rely on identity equality for domain values.

## 3. Coroutines and Flow

- **Structured concurrency is mandatory.** Launch inside an owned `CoroutineScope` (injected lifecycle, request or service scope), never `GlobalScope`.
- **`coroutineScope` waits and propagates failures; `supervisorScope` isolates independent children.** Choose the failure model explicitly instead of catching around `launch`.
- **Inject dispatchers** (`CoroutineDispatcher` or `Dispatchers` wrapper) so tests substitute `StandardTestDispatcher`. Use `Dispatchers.IO` for blocking I/O, `Dispatchers.Default` for CPU work, `Dispatchers.Main` only for UI.
- **`runBlocking` only in `main` entry points and tests.** Test coroutines with `runTest`, advance virtual time, and never sleep.
- **Suspending code is cooperative:** long CPU loops call `ensureActive()` or `yield()`; blocking calls run on `Dispatchers.IO` or via `runInterruptible`.
- **`Flow` is cold; `StateFlow` is hot state; `SharedFlow` is hot events.** Expose `Flow`/`StateFlow` from APIs, not `Channel` unless you need a single-consumer queue. Collect in the caller's scope, not a fire-and-forget `launch` inside the producer.
- **`flowOn` changes only upstream context.** Downstream collection runs in the collector's context; do not add `flowOn(Dispatchers.IO)` expecting to move the consumer.
- **Timeouts and cancellation propagate:** use `withTimeout` around slow operations, let `CancellationException` unwind, and close resources in `finally` or `use`.

## 4. Serialization and boundaries

- **kotlinx.serialization only in new Kotlin code.** `@Serializable` DTOs live at the edge (HTTP, queue, file, config) and map into domain types; do not annotate domain entities with wire concerns.
- **Configure `Json` once**, explicitly: `ignoreUnknownKeys`, `encodeDefaults`, `explicitNulls` set on purpose. Defaults change behaviour silently across versions.
- **Name wire fields with `@SerialName`** when the contract is `snake_case`; keep Kotlin property names idiomatic. `@Transient` is the explicit exclusion.
- **Sealed polymorphism** uses a stable class discriminator (`@JsonClassDiscriminator`) and only sealed/object or registered subclasses. Avoid open polymorphism unless a custom module is required.
- **No Gson, Jackson or Moshi in new Kotlin code** (reflection and null-platform leaks); keep them only for Java-interop modules already using them.
- **Value classes need a serializer** when they appear in DTOs; give the id type one serializer module rather than unwrapping it across the boundary.
- **OpenAPI Generator Kotlin clients:** guard `Serializer.kotlinxSerializationJsonConfiguration` with an `AtomicBoolean` (setting it twice throws `IllegalStateException`); pass `enumPropertyNaming = UPPERCASE` (prevents `"value"` colliding with `val value: String`) and map `AnyType -> JsonElement` (prevents serialization ICEs). Isolate generated code in its own module and disable `explicitApi` / `allWarningsAsErrors` strictly there if generator templates emit JDK deprecations (such as `URLAdapter.kt`).
- **R8 keep rules for `kotlinx.serialization`:** keep `**$$serializer`, `Companion`, and `serializer(...)` for both generated DTOs and internal `@Serializable` cache/local-persistence models, or release builds silently break serialization.
- **Escape tabular exports:** when writing CSV/TSV without a library, quote fields per RFC 4180 (commas, quotes, CR/LF) and share column headers as constants.

## 5. Structure and dependencies

- **Package by feature, then by layer inside a feature.** A pure domain package has no framework imports and no annotations from DI, serialization or transport.
- **Ports are interfaces declared where consumed** (see [hexagonal-architecture](../../design/hexagonal-architecture/SKILL.md) and [ddd-architect](../../design/ddd-architect/SKILL.md)); adapters implement them with technology names.
- **Constructor injection over service locators.** Prefer **Koin 4 or manual DI** in any code that may later share a Kotlin Multiplatform module; treat Hilt/Dagger as Android/JVM-only adapters pinned to the platform edge, never in the domain.
- **`internal` for module internals.** A published library exposes only its public API; do not rely on `@PublishedApi`.
- **Singletons are `object` only when stateless and side-effect free on class load.** Stateful singletons are injected instances.
- **No `utils`/`common` dumping ground.** Top-level functions are fine for stateless extensions in the owning package; move shared behaviour to a named type once it has dependencies or meaning.

## 6. Gradle and build

- **Kotlin DSL only** (`.gradle.kts`), Gradle 9.x, Kotlin Gradle plugin 2.5.0 matching the compiler.
- **Version catalogs in `gradle/libs.versions.toml`** for every dependency and plugin; no hardcoded coordinates or dynamic versions (`latest.release`, `+`).
- **`jvmToolchain(21)` or the oldest JDK your deployment supports** (25 LTS is the current LTS). The Kotlin 2.5 compiler itself requires JDK 17+; do not run builds on 8/11.
- **Repositories in `settings.gradle.kts`** under `dependencyResolutionManagement` with `FAIL_ON_PROJECT_REPOS`; plugin repositories in `pluginManagement`.
- **Convention plugins in an included `build-logic` build** instead of `subprojects {}` or copy-pasted blocks. Keep modules small; share configuration, not source.
- **KSP over KAPT.** KAPT is legacy; migrate annotation processors to KSP and version it independently of the Kotlin plugin (see [STACK.md](STACK.md)).
- **Gradle 9 + codegen ordering:** OpenAPI Generator 7.28+ takes a `DirectoryProperty` for `outputDir`; wire `mustRunAfter(syncTask)` (or invoke codegen and `check` separately) so Gradle 9 does not fail on implicit input/output dependencies.
- **Default-parameter visibility under `-Werror`:** when a public constructor parameter defaults to a type from an `implementation` dependency (for example `CookieJar.NO_COOKIES`), caller modules hit `-Werror` warnings unless the dependency is exposed as `api` or declared in callers.
- **Turn on `allWarningsAsErrors = true`** and configuration cache; opt in to experimental compiler features per declaration with `@OptIn`, not with repo-wide `-opt-in`. Check R8/AGP compatibility before advancing Kotlin ahead of bundled R8 (newer Kotlin triggers R8 metadata warnings).
- **Compose compiler is a Kotlin plugin** (`org.jetbrains.kotlin.plugin.compose`, 2.0+), not a separate compiler version; Android/Compose UI rules live in [android-architect](../../frameworks/android-architect/SKILL.md).
- **Applications pin and verify dependencies** (`dependencyLocking` and/or Gradle verification metadata); libraries publish with explicit API and Dokka-generated docs.

## 7. Testing

- **`kotlin.test` with JUnit 5** (or Kotest 6 when the team already uses it). Put shared test fixtures in a test-only module or `testFixtures`, not in `main`.
- **Coroutine tests use `runTest`** with injected `TestDispatcher`s. `delay` is virtual; never add wall-clock sleeps to wait for a coroutine.
- **Flow assertions with Turbine** (`test { awaitItem() ... awaitComplete() }`) instead of collecting into a list and polling.
- **Fakes over mocks at boundaries.** MockK only for interfaces or final classes you cannot fake; never mock data classes or value objects. For HTTP repository tests on JVM without extra dependencies, JDK `com.sun.net.httpserver.HttpServer` works well as a loopback fake inside `runTest`.
- **Integration tests own their data** and use Testcontainers or a temporary directory; no shared mutable database. See [test-designer](../../quality/test-designer/SKILL.md) for tiering and parallelism.

## 8. Tooling and gates

- **Format with ktlint**, lint with detekt; both run in the editor and in CI, not in commit hooks. Commit the config files (`.editorconfig`, `detekt.yml`). On Kotlin 2.5 + Gradle 9, Detekt 2.x (`dev.detekt`) replaces 1.x: use `config.validation: true`, `LongMethod.allowedLines` (not `threshold`), drop the legacy `build:` block, and place `@file:Suppress("MatchingDeclarationName")` at file scope (class-level suppression is ignored).
- **Watch ktlint vs Detekt length:** ktlint wrapping long named-argument calls easily pushes functions past Detekt's 80-line `LongMethod` limit; decompose sub-helpers early. For Roborazzi on Gradle 9+, set `separateOutputDirs.set(true)` to avoid task-input collisions.
- **CI runs `./gradlew check`** (compile with warnings as errors, tests, ktlint, detekt) as separate jobs or distinct steps; pass `--no-daemon` in containers and keep the Gradle cache warm.
- **Pin the toolchain with mise or wrapper**: Gradle wrapper checked in, JDK version in `mise.toml` (see [repo-tooling-architect](../../tooling/repo-tooling-architect/SKILL.md)).
- **`explicitApi()` and `-Xexplicit-api=strict`** for published libraries; consumers should never need reflection to discover the public surface.
- **Warnings are not debt:** treat deprecations from the Kotlin/JDK toolchain as failures before upgrading, not after.

## 9. Java interop

- **Use `@JvmStatic`, `@JvmOverloads`, `@JvmField` and `@JvmName` only at the Java boundary**, in a small compat layer. Idiomatic Kotlin callers should not need them.
- **Default arguments do not generate Java overloads**; annotate with `@JvmOverloads` when Java callers must omit parameters.
- **Kotlin read-only collections are not immutable at runtime.** If an API promises immutability, copy on entry or document the guarantee; do not expose a mutable backing collection.
- **Never return platform types or expose Kotlin `Nothing`/unsigned types blindly to Java**; map them at the boundary.

## 10. Kotlin Multiplatform

- **Pick KMP-compatible libraries on day one, even in a single-target app.** It is cheap now and a rewrite later: Ktor over Retrofit/OkHttp for shared networking; `kotlinx.serialization` over Gson/Moshi; Koin or manual DI over Hilt/Dagger; Room with its KMP-compatible setup or SQLDelight over Android-only Room patterns; `kotlinx-datetime` over `java.time`/`java.util.Date`; `Long` minor units or a pure-Kotlin/KMP decimal library (for example `ionspin/bignum`) over `java.math.BigDecimal`; DataStore over `SharedPreferences`; AndroidX `ViewModel` over `AndroidViewModel`.
- **Never pass `android.content.Context` into repositories, API clients or ViewModels.** Keep Android-only APIs (Keystore, BiometricPrompt, Glance, WorkManager) behind small interfaces implemented in the platform module so the domain and common code only see the port.
- **Keep platform-only types at the edge.** If a hard JVM/Android requirement forces `java.time`, `BigDecimal`, an OkHttp-specific type or a platform storage API, wrap it in a domain-owned type or interface; `commonMain` must not import `java.*` or `android.*`.
- **Refactor shape:** create `:shared` with `commonMain`, `androidMain` and `iosMain`; move models, networking, persistence ports, repositories and ViewModels into `commonMain`; implement platform interfaces in each platform source set. Keep Compose in the Android app for a SwiftUI iOS path, or move Compose screens into `commonMain` for Compose Multiplatform.
- **Do not start multiplatform without a second real target.** Share a pure `commonMain` domain module first; keep platform code in `jvmMain`/`iosMain`/`androidMain`.
- **`commonMain` uses Kotlin stdlib and `kotlinx` libraries only** (`kotlinx-coroutines`, `kotlinx-serialization`, `kotlinx-datetime`), not `java.*`.
- **Prefer interfaces plus injected platform implementations over `expect`/`actual`.** Reserve `expect`/`actual` for thin platform bindings with no sensible common abstraction; keep them in `platform/` packages.
- **Use the default hierarchy template** and declare only deltas per target. Kotlin 2.5 publishes libraries in the Kotlin Archive (KAR) format; consumers on older toolchains may need the compatibility publication until they upgrade.
- **Swift export is Beta in 2.5**, not a default consumer contract; keep Objective-C/Swift interop behind a narrow facade.

## 11. UI mockups and redesign limits

The design rules themselves (navigation, reach, gestures, surfaces, keyboard, mobile accessibility) are [ui-ux-architect MOBILE.md](../../frontend/ui-ux-architect/MOBILE.md); this section is only the mockup workflow and what a redesign may touch.

- **Mockups use the HTML workflow** in [mockup-architect](../../frontend/mockup-architect/SKILL.md): dated round, self-contained pages with tokens, `pv-bar` axes for palette, corners, accent, type scale and theme, one question per page. The mockup never imports app code.
- **Mirror Compose theme roles as tokens.** Map CSS variables to `MaterialTheme.colorScheme`, `typography`, `shapes` and density so the chosen option maps directly to Compose changes. Phone frames use 360dp Android and 390 iOS widths; desktop uses 1440px.
- **Existing screens are captured, not redrawn.** `snapshot.py` expects a URL; for Android use an emulator/device screenshot (`adb exec-out screencap -p`), for Compose Desktop capture the window, for Compose for Web/Wasm use the URL flow. Modify only the structural changes on top of the baseline.
- **Component catalogues use Compose previews**, `@Preview` plus Paparazzi or Roborazzi screenshot tests, not HTML. HTML decides the design; Compose previews prove implementation.
- **Verify every variant** for WCAG 2.2 AA, light/dark, 200% font scaling, RTL, long strings, insets and gesture navigation before approval.
- **Redesign room is layered:**
  - App content drawn with Compose or Views: full control over layout, colour, typography, shape, spacing, motion and custom drawing. Prefer Compose over XML Views for substantial redesigns.
  - Material 3 components: restyle through theme tokens or replace with Compose components; replacements must keep accessibility semantics, text scaling, RTL, focus and tests.
  - System bars and splash: edge-to-edge and bar icon appearance only; Android 12+ restricts splash to icon, background and branding.
  - Notifications, widgets, Quick Settings, share sheet and permission dialogs: OS templates and `RemoteViews` subsets, limited to supported fields and assets.
  - Keyboard, system dialogs, gesture navigation chrome and launcher icon masking: fixed, adapt rather than redesign.
  - Compose Multiplatform: full control inside Compose content; window chrome, status bar, keyboard and native pickers stay platform-owned. Kotlin/Native non-UI components have no visual mockup; use API and state specs instead.

## 12. Out of scope

- **Android UI, Jetpack Compose, storage, auth and lifecycle** → see [android-architect](../../frameworks/android-architect/SKILL.md); keep domain and data modules free of `android.*`.
- **HTTP frameworks (Ktor, Spring) and persistence (Exposed, JDBC)** → use [rest-api-architect](../../protocols/rest-api-architect/SKILL.md), [grpc-architect](../../protocols/grpc-architect/SKILL.md) and [sql-architect](../../databases/sql-architect/SKILL.md) for the contract; this skill covers the Kotlin layer.
- **Gradle internals and publishing pipelines** → [repo-tooling-architect](../../tooling/repo-tooling-architect/SKILL.md); **container images** → [docker-architect](../../infra/docker-architect/SKILL.md).
