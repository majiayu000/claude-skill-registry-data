---
name: swiftui-expert
description: Use when writing, reviewing, debugging, or refactoring iOS/iPadOS/macOS SwiftUI or Swift mobile app code — state and @Observable data flow, view composition, lists, navigation, sheets, performance, animations, accessibility, SwiftData/CloudKit sync, TCA, Liquid Glass, security, and Apple-platform correctness. Do not use for cross-platform design-system audits — use `mobile-design-systems`; do not use for platform-neutral offline protocol design — use `mobile-data-offline`; do not use for release governance — use `mobile-release-security`.
personas:
  - MOBILE
  - UX
  - DEV
triggers:
  - swiftui
  - swift ui
  - ios
  - iphone
  - ipad
  - xcode
  - swiftdata
  - cloudkit
  - tca
  - composable architecture
  - liquid glass
  - keychain
tech_stack:
  - swift
  - swiftui
  - ios
  - xcode
---

# SwiftUI Expert

## Objective

Build correct, fast, native Apple-platform interfaces and mobile app logic. Optimize first for correctness of state ownership, identity, invalidation boundaries, platform conventions, and user privacy. Do not impose a single architecture; use the architecture already in the project unless there is a demonstrated reason to migrate.

## Required workflow

1. **Detect versions and architecture before writing.** Read `project.pbxproj`/package manifests for deployment target, Swift version, SwiftUI lifecycle, TCA or service architecture, SwiftData/CoreData/CloudKit usage, and existing dependency injection. Gate version-specific APIs with `#available` plus real fallbacks.
2. **Design data flow first.** Identify owned state, injected state, persistent state, and derived values. Keep mutable dependencies close to the smallest view subtree that reads them.
3. **Prefer native SwiftUI.** Bridge to UIKit/AppKit only when the native API cannot meet the need. Prefer SF Symbols, semantic colors, system materials, system fonts, and platform chrome unless the product intentionally defines a custom language.
4. **Apply the correctness checklist.** Violations in `references/correctness.md` are bugs, not stylistic preferences.
5. **Measure performance before optimizing.** For slow scrolling, hitches, hangs, high CPU, slow launch, or excess updates, capture evidence with Instruments/os_signpost/Xcode metrics. Treat optimization advice as hypothesis until measured.
6. **Review privacy/security as part of mobile implementation.** Keychain, file protection, backup exclusion, ATS/pinning, biometrics, and data minimization are implementation requirements, not post-release additions.

## Hard correctness rules

- `@State` is always `private` unless there is a demonstrated cross-view ownership reason.
- Use `@Binding` only when a child mutates parent-owned state.
- iOS 17+: prefer `@Observable` models; use `@State` for view-owned observable objects and `@Bindable` for injected observables that need bindings.
- Pre-iOS 17 ownership: `@StateObject` for view-owned objects, `@ObservedObject` for injected objects.
- Never store changing parent-owned inputs as fresh `@State` unless deliberately seeding one-time local state; document that seed explicitly.
- `ForEach` identity must be stable and independent of mutable content. Never use `.indices` or offset identity for dynamic data.
- `List` rows are unary; keep a constant number of views per element.
- `.animation(_:value:)` must include `value`; avoid unconditional implicit animation.
- Use `Button` for tappable elements; do not build buttons from bare gestures when a button can do the job.
- Do not double-apply safe-area insets from `GeometryProxy` when SwiftUI already lays out relative to the safe area.
- Read display scale from `@Environment(\.displayScale)`, not process-global screen state.
- Custom environment/focused values must have stable defaults and must not store closures.
- Previews use self-contained mock data; never live network, credentials, or production services.

## Architecture guidance

- Modern SwiftUI apps may use `@Observable` services injected through the environment instead of MVVM view-model-per-screen. Do not force view models onto a codebase that intentionally avoids them.
- Never nest independent `@Observable` objects inside one another in a way that hides invalidation ownership; inject dependencies explicitly.
- If TCA is present, respect its model: reducers own state transitions, effects are controlled/tested, dependencies are injectable, and shared logic is exposed through methods rather than action misuse. See `references/state-architecture.md`.
- Keep business logic out of views for testability, but do not prescribe MVVM/VIPER/TCA unless the project already chose it or the user asks.

## Reference router

| Need | Read |
|---|---|
| Hard correctness checklist and review patterns | `references/correctness.md` |
| State ownership, services, TCA, dependency injection | `references/state-architecture.md` |
| Scrolling, identity, invalidation, image and rendering performance | `references/performance-lists.md` |
| NavigationStack, sheets, split views, large screens, safe areas, Liquid Glass | `references/navigation-layout.md` |
| Keychain, files/backups, ATS/pinning, biometrics, CloudKit sync | `references/platform-security-data.md` |

## Completion checklist

- [ ] Version/API availability is correct and fallback behavior exists.
- [ ] State ownership and invalidation boundaries are explicit.
- [ ] Dynamic identity is stable; no index-keyed dynamic lists.
- [ ] Layout respects safe areas, Dynamic Type, accessibility, dark mode, and platform conventions.
- [ ] Effects/tasks are cancellable and do not outlive their owner unintentionally.
- [ ] Sensitive data uses Keychain or protected storage; secrets and credentials are not in code, logs, previews, or test fixtures.
- [ ] Relevant tests/previews were added or updated; performance claims are measured rather than assumed.

## Cross-references

- Design language and Liquid Glass rules: `mobile-design-systems`
- Offline/sync/database choices: `mobile-data-offline`
- Release/security gate: `mobile-release-security`
