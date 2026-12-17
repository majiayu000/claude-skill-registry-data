---
name: ios-app
description: "Building or changing a native iOS app: structure, data invariants, test-first, layered verification, shipped-experience review."
license: MIT
---

# iOS app work

Use this procedure when building or changing a native iOS app. Fit the workflow to the request: a small bug fix does not need a full discovery phase, while a new feature with uncertain interaction may benefit from a quick visual prototype before SwiftUI implementation.

## Workflow

1. **Understand the user outcome.** Inspect the app structure, current behavior, project configuration, and existing tests before choosing an architecture. Identify the primary flow, empty/loading/error/success states, and any data or platform boundaries the feature touches. Reuse the app's conventions unless there is evidence they cause the problem.

2. **Resolve design uncertainty early.** For new or visually significant work, sketch the key screen and states in the fastest reviewable medium available (for example, a small HTML canvas or a SwiftUI preview). Ask for feedback when a material product choice is genuinely ambiguous. Once direction is clear, translate the hierarchy, spacing, typography, colors, and state behavior into native SwiftUI. Keep the screen focused; expose detailed diagnostics progressively instead of making every internal status equally prominent.

3. **Define observable behavior, then test first.** Turn the request into examples and edge cases before implementation. Add or update a failing test for the smallest meaningful behavior, implement it, and refactor only after it passes. Put deterministic business rules in pure value types or small services; inject clocks, storage, framework clients, and file locations where tests need control. Avoid tests that merely assert a view can be instantiated when a meaningful state or output can be asserted instead.

4. **Protect data invariants.** Decide which store is authoritative, when writes become durable, how retries work, and what happens on interruption, duplicate events, deletion, migration, or partial failure. Make operations idempotent where retries are expected. Advance checkpoints only after the data they represent is safely persisted. For framework callbacks, model batching and completion explicitly rather than assuming one callback per logical result.

5. **Verify in layers.** Run the narrow test first, then the relevant target's full suite and build. Use simulator tests for deterministic logic and UI states; use a physical device for behavior that depends on real permissions, sensors, account state, background scheduling, or cross-device delivery. Report what each environment proves and what remains unverified. Do not claim a coverage target from a partial report or hide untested platform code with exclusions.

6. **Review the shipped experience.** Check launch and navigation, small and large content, loading and failure states, VoiceOver labels, Dynamic Type, safe areas, and the actual target device/simulator when visual changes are involved. Inspect bundle identifiers, executable/product settings, Info.plist values, capabilities, entitlements, and signing configuration when project targets or platform integrations change.

## Load focused field notes

Load focused field notes only for the relevant boundary:

- For HealthKit, background work, route retries, or file export, read [Apple platform field notes](references/apple-platform-field-notes.md).
- For Core Data + CloudKit design, existing-store adoption, cross-device delivery, or large local archives, read [Core Data with CloudKit](references/core-data.md).
- For a React Native app with a Swift core, native views or modules, live audio, SwiftUI hosted in RN, or device installs including a Watch, read [React Native + iOS field notes](references/react-native-ios-field-notes.md).
- Before running hosted simulator tests or installing/relaunching on a device or Mac, read [Apple app validation](references/apple-app-validation.md).

Treat project-specific examples as failure patterns to check for, not architecture requirements for unrelated apps.

## Completion report

Summarize the user-visible result, the tests/build/device checks actually run, and any concrete limitation that affects use. Keep coverage claims tied to the measured target and report; 100% is a measured result, not a proxy for correctness.
