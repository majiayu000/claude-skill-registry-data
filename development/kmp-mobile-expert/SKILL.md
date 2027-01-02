---
name: kmp-mobile-expert
description: Use when designing, building, reviewing, or migrating Kotlin Multiplatform mobile apps that share code between Android and iOS — KMP source sets, expect/actual, shared data/domain/state, Ktor, Room KMP, DataStore, SQLDelight, Swift interoperability, StateFlow observing in SwiftUI, Compose Multiplatform vs native UI decisions, and KMP production architecture. Do not use for Android-only Compose implementation — use `compose-expert`; do not use for iOS-only SwiftUI implementation — use `swiftui-expert`.
personas:
  - MOBILE
  - DEV
  - ARCH
triggers:
  - kotlin multiplatform
  - kmp
  - kmm
  - compose multiplatform
  - shared kotlin
  - kmp ios
  - kmp android
  - expect actual
  - skie
  - room kmp
tech_stack:
  - kotlin
  - kotlin-multiplatform
  - compose-multiplatform
  - ktor
  - sqldelight
  - room
---

# Kotlin Multiplatform Mobile Expert

## Objective

Share exactly the right amount of Kotlin between Android and iOS without compromising native UX, platform correctness, or build maintainability. KMP is a spectrum: share only data/domain logic, share application state, or share UI with Compose Multiplatform. Make that boundary explicit before implementation.

## Required workflow

1. **Declare the sharing boundary.** Choose one of:
   - `shared data/domain only`: networking, persistence, business rules; fully native SwiftUI/Compose UI.
   - `shared state`: repositories plus ViewModel/store/state machines; native UI subscribes to shared state.
   - `shared UI`: Compose Multiplatform UI where product/platform tradeoffs justify it.
   Do not drift into sharing UI accidentally.
2. **Inspect exact versions and target layout.** Read `libs.versions.toml`, Kotlin/KGP versions, Android plugin type, iOS targets, framework export configuration, CocoaPods/SPM/Xcode integration, Room/DataStore/SQLDelight/Ktor versions, and whether SKIE or another Swift interop layer exists.
3. **Design common APIs as Kotlin APIs first.** `commonMain` must not leak Android/iOS platform types. Use `expect/actual` or injected factories at narrow platform boundaries.
4. **Keep native UX native unless shared UI was explicitly selected.** KMP does not require compromising SwiftUI or Jetpack Compose conventions.
5. **Verify both platforms from a clean checkout.** Android Gradle success is not evidence that the iOS framework, Xcode project, or Swift observing layer works.

## Non-negotiable rules

- Do not use archived templates or stale KMM examples as the project baseline. Use the current Kotlin Multiplatform wizard/docs and inspect actual plugin versions.
- `commonMain` APIs must be platform-neutral; no `android.*`, `platform.*`, UIKit, or Android Context types in shared public signatures.
- Use `expect/actual` for small platform capabilities, not as a dumping ground for large divergent implementations.
- Platform engines/drivers belong in platform source sets: for example Ktor OkHttp on Android and Darwin on iOS where applicable.
- Room KMP/DataStore/SQLDelight schema and migration rules remain production rules; sharing code does not remove platform file-location and backup differences.
- Coroutine scopes and cancellation must be explicit. SwiftUI observation wrappers must not leak subscriptions or duplicate collection.
- Exported frameworks must export the public dependency types needed by Swift callers; missing exports are a common iOS integration failure.
- Shared ViewModels/state are optional. If used, define lifecycle ownership on both platforms rather than assuming Android lifecycle semantics exist on iOS.
- Compose Multiplatform UI is a product decision. Do not use it merely because KMP exists; do not avoid it merely because native UI is traditional.

## Reference router

| Need | Read |
|---|---|
| Targets, source sets, Gradle, framework export, wizard/template cautions | `references/project-setup.md` |
| What to share, Redux/ViewModel/store boundaries, expect/actual design | `references/sharing-architecture.md` |
| SwiftUI interop, StateFlow observation, ViewModelStoreOwner, SKIE, memory/cancellation | `references/ios-interop.md` |
| Ktor, Room KMP, DataStore, SQLDelight, offline sync in shared modules | `references/data-networking.md` |

## Completion checklist

- [ ] Sharing boundary is explicit and matches product/platform requirements.
- [ ] `commonMain` public API is platform-neutral.
- [ ] Platform-specific implementations are narrow and injected/expected correctly.
- [ ] iOS framework builds and exports required dependency types.
- [ ] SwiftUI observation cancels correctly and does not duplicate subscriptions.
- [ ] Database migrations/file locations/backup behavior are correct on both platforms.
- [ ] Tests exist in common plus platform-specific layers where behavior differs.
- [ ] Clean-checkout Android and iOS builds both pass.

## Cross-references

- Android UI/details: `compose-expert`
- iOS UI/details: `swiftui-expert`
- Offline consistency and migrations: `mobile-data-offline`
- Overall mobile architecture: `mobile-architect`
