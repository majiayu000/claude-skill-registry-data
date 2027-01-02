---
name: compose-expert
description: Use when writing, reviewing, debugging, or refactoring Android Kotlin/Jetpack Compose apps — state, recomposition, performance, Lazy lists, Material 3, Navigation 2/3, architecture, Room/DataStore/WorkManager, accessibility, security, and production Android correctness. Do not use for cross-platform design-system audits — use `mobile-design-systems`; do not use for platform-neutral offline protocol design — use `mobile-data-offline`; do not use for release governance — use `mobile-release-security`.
personas:
  - MOBILE
  - DEV
  - UX
triggers:
  - jetpack compose
  - compose
  - android
  - kotlin
  - material 3
  - navigation3
  - room
  - datastore
  - workmanager
  - hilt
  - android security
tech_stack:
  - kotlin
  - jetpack-compose
  - android
  - gradle
---

# Compose Expert

## Objective

Build correct, performant, native Android applications with Jetpack Compose and modern Kotlin. Treat state ownership, recomposition behavior, stability, lifecycle, navigation ownership, and platform security as correctness concerns. Prefer official Android architecture guidance unless the existing project has a justified different architecture.

## Required workflow

1. **Detect exact versions first.** Read `gradle/libs.versions.toml`, module Gradle files, Kotlin version, Compose compiler/plugin setup, compile/target SDK, Navigation version, Room/DataStore/WorkManager versions, and whether Compose Multiplatform is involved.
2. **Inspect module architecture.** Follow the existing feature/core module boundaries. In greenfield work use feature-first modules with clear `data`, `domain` where justified, and `ui` boundaries; do not create speculative layers.
3. **Classify state before implementing.** UI-local state, screen state, business state, persisted state, and derived state use different tools. Do not put everything in a ViewModel or everything in `remember`.
4. **Measure Compose performance.** Use compiler reports/metrics, layout inspection, Macrobenchmark, and tracing. Do not annotate every class or wrap every value reflexively.
5. **Choose Navigation 2 vs 3 deliberately.** Navigation 2 is not deprecated. Navigation 3 is a different ownership model, not merely a newer drop-in replacement.
6. **Review Android platform constraints.** Edge-to-edge, predictive back, permissions, background-work limits, keystore, backup rules, targetSdk behavior, large screens, and release minification are part of the implementation.

## Hard correctness rules

- Use primitive state holders (`mutableIntStateOf`, `mutableFloatStateOf`, etc.) where applicable to avoid boxing.
- `remember` is composition-lifetime only; use `rememberSaveable` with valid `Saver`/parcelable state when user input must survive process death/configuration changes.
- Hoist state only as high as sharing requires. Prefer stateless composables plus a small stateful wrapper.
- Do not read fast-changing state in composition when the read can occur in layout/draw (`Modifier.offset { }`, `graphicsLayer { }`, draw lambdas).
- Use `snapshotFlow` when Compose state must be observed from coroutines; do not expect event callbacks to create snapshot dependencies.
- A `LaunchedEffect` captures keys at launch. If a value must retrigger work, make it a key or observe it with `snapshotFlow`.
- Mutating an object inside a `SnapshotStateList` does not emit a structural change. Replace/copy the element or make nested state observable.
- In ViewModels update `MutableStateFlow` atomically with `_state.update { }`; never `_state.value++` or unsynchronized read-modify-write.
- Collect UI flows with `collectAsStateWithLifecycle()` in Android UI.
- Dynamic lazy lists require stable unique keys. Never use index keys for mutable/reorderable data.
- Use `contentType` for heterogeneous lazy lists so recycled composition groups do not compete in one pool.
- Do not allocate expensive objects or non-trivial state inside item content on every recomposition; cache with keys when computation is non-trivial.
- Do not add `@Stable`/`@Immutable` reflexively. Annotate only when the type actually satisfies the contract or compiler evidence shows a real problem.

## Architecture rules

- Follow unidirectional data flow: events flow upward, state flows downward.
- UI state is a sealed or otherwise exhaustive model where useful; loading/error/empty/content are explicit.
- Repositories own data coordination. Network/database/platform SDK types should not leak into UI.
- Use WorkManager for deferrable background work, not ad-hoc foreground coroutines.
- Hilt/dependency injection should improve testability and scoping; do not inject singletons into composables directly when state hoisting or ViewModel ownership is correct.

## Reference router

| Need | Read |
|---|---|
| State, snapshot, lifecycle, correctness anti-patterns | `references/state-correctness.md` |
| Recomposition phases, compiler reports, stability, Baseline Profiles | `references/performance.md` |
| Lazy layouts, scrolling, Navigation 2/3, predictive back, Material 3 motion | `references/navigation-material3.md` |
| nowinandroid-style modules, Room/DataStore/network/sync/testing | `references/architecture-data.md` |
| Keystore, biometric crypto, backups, network security config | `references/security.md` |

## Completion checklist

- [ ] Exact dependency versions were read; no version was assumed.
- [ ] State reads happen in the cheapest correct phase; no avoidable whole-screen recomposition.
- [ ] Lazy lists use stable keys and content types where applicable.
- [ ] Navigation ownership is explicit and process-death/deep-link behavior is considered.
- [ ] Loading/error/empty/content states are handled.
- [ ] Accessibility targets, semantics, text scaling, dark theme, edge-to-edge, and predictive back were tested.
- [ ] Release build was tested with minification/shrinking enabled when relevant.
- [ ] Security-sensitive data uses Keystore-backed protection and correct backup/network configuration.

## Cross-references

- Design language: `mobile-design-systems`
- Offline/data sync: `mobile-data-offline`
- Release/security operations: `mobile-release-security`
