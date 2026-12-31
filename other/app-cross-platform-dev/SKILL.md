---
name: app-cross-platform-dev
description: "Build, fix or refactor mobile app screens and ship to the stores. Triggers: Flutter, React Native, RN, iOS, Android, 移动端 App 开发, 离线, 打包上架, 真机验证."
---

# App Cross-Platform Dev

Use this skill to build mobile apps and cross-platform clients. It covers Flutter, React Native, native Android and native iOS. It does not own mini-programs, React web, backend service design, product requirements, or visual design rules. After code/test edits, self-check and invoke `code-review` automatically before completion.

## Routing

- Use `product-rd-workflow` first if the work spans product intent, architecture, design, implementation, testing and release.
- Use `product-ui-ux-design` before or alongside coding for what users see and how they interact with it, visual hierarchy, density, motion, empty and error states, and accessibility acceptance.
- Use `miniapp-product-dev` for WeChat/Alipay/Douyin/Baidu mini-program pages, host-platform APIs, developer tools, real-device previews, review submission and mini-program releases.
- Use `web-react-dev` for React web and for client work that is specific to browsers.
- Use the Go or Python backend skill for server contracts, persistence, queues, auth services and API ownership.
- Use `testing-strategy` to choose the test layer. Return here for the implementation in Flutter, React Native, Android or iOS.
- To check a cross-platform app against team standards, read `references/mobile-quality-release.md`. It also says what a tool checks and what an agent reviews.
- Use `test-artifact-management` for structured test cases that are written from requirements or code before implementation, and for the test report.
- Use `defect-diagnosis` first for bugs, failed tests, flaky behavior, crashes, rendering regressions, build failures, or problems with a store or a release.
- If the work involves any of these, apply the high-risk resilience gates of `product-rd-workflow` before you treat the app flow as complete: money, quotas, permissions, tenant or user data, high-impact AI, repeated submissions, async finality (whether async work reaches one final state), or incidents that support must be able to trace.

## Core Workflow

Before you edit app code, native project files, platform configuration, styles, assets or tests, analyze and plan enough that the change can be reviewed. How much planning you need depends on the risk:

- A simple, low-risk change on one screen can have a short inline plan.
- Work needs an explicit plan if it affects more than one platform; if its effect is visible through an API; if it uses or changes a native capability; if it is a release, a store submission, a bug fix, or work on a branch or MR; or if its risk is high or unclear. Before the first edit, the plan must list the task breakdown, the matrix of target devices, acceptance checks, verification commands, rollback or stop conditions, and named handoffs to the skills for testing, the backend, releases or diagnosis.
- Work that is visible at run time also needs the Design brief and Test selection Phase 0 of the canonical UI/UX delivery contract before the first implementation edit.

The agent contracts in the repository (`AGENTS.md` at the root and in source directories) are part of the delivery contract. If a change moves a stable boundary, or changes a generated surface, a workflow or a directory-level rule, update the nearest contract in the same MR, and keep the `AGENTS.md` coverage in sync, as the spec / repo-contract sync gate of `product-rd-workflow` requires.

1. Find out what kind of app this is.
   - Is it a shared Flutter app, a React Native app, native Android, native iOS, or a mix of native code and a shared module?
   - Which devices, OS versions and form factors does it target? Which app store rules apply, and which native capabilities does it need?
   - Is the feature shared across platforms, or is it intentionally platform-specific?

2. Analyze the existing client surface.
   - Before you edit, find the feature or module that owns the change, the route entry, the owner of the state, the API client, the local storage, the platform adapter and the tests.
   - Use `references/mobile-quality-release.md` at two points. Load TC coverage lookup (`tcTest` / sidecar) before you add or change a test, and import-graph deprecation liveness rules before you delete deprecated coverage or app code.
   - Separate shared behavior from platform-specific behavior, and list the platforms that must be changed and verified.
   - Read the repository's own wrappers first: Flutter/Gradle/Xcode scripts, package managers, CI jobs, test targets, flavors/schemes, and generated files.
   - If there is a design, decide which code owns each visible state and interaction before you implement.
   - For every visible UI change, load `../product-ui-ux-design/references/delivery-contract.md` and consume either its full Design brief + Phase 0 or its valid low-risk copy-only record + lightweight Phase 0 before coding.
     - The lightweight path checks semantics, the accessible name, localization, the rendered extent and the target render. Do not invent matrices that have nothing to do with the change. Copy that carries risk uses the full path.
     - For a full slice, map the structure, the state and adaptation matrices, the behavior and the criteria to the shared or platform code that owns them. Record the build target, device, safe area, keyboard, orientation, text scale, input and lifecycle, and the preserved behavior.
     - For a native WebView, this skill owns the record member for the container and the bridge. `web-react-dev`, or whoever really owns the web content, supplies a separate member for the content. A render of one layer does not close the record of the other.
   - Before the first implementation edit, add the canonical `client_entry` defined there: local rule identifier or short quote and implementation decision, target surface/runtime, planned run/capture command, and behavior that must remain unchanged.

3. Define the client boundary before coding.
   - Screens, routes, tabs, the navigation stack, deep links, and what "back" does.
   - Before you decide on routes, storage, or whether native or hosted code owns something, load the contracts in `references/mobile-platform-boundaries.md` for hybrid and WebView shells (startup, auth, profile) and for precision workspaces.
   - The owner of the UI state, the owner of the domain or data state, and the source of truth.
   - The contract of the API client, request cancellation, retry, auth and session behavior, and error mapping. Apply centralized finite-value mapping in `references/mobile-platform-boundaries.md`.
   - Local persistence, the policy for offline use and caches, invalidation, conflict handling, and what triggers a sync.
   - Platform capabilities, such as the camera, files, notifications, background tasks, payments, the share sheet, sensors, biometrics and permissions.
   - Observability: crash reports, analytics events, logs, performance traces and feature flags. Apply the rules in `references/mobile-quality-release.md` for observing API calls in the central client.
   - How a high-risk submission behaves until it reaches a final state: protection against duplicate taps, what canceling a request means, recovery after being offline or in the background, durable pending and final states, retry rules, and a visible tracking identifier if support or reconciliation may need one.

4. Keep the architecture simple and easy to inspect.
   - Keep the code of views and widgets thin. Move data loading, validation, command handling and mapping out of render code.
   - Let data flow in one direction where practical: user action -> intent/command -> state update -> render.
   - Keep transient UI state separate from durable domain or data state.
   - Keep API clients typed and error envelopes explicit. Do not let raw transport errors leak into the text that users see.
   - Isolate platform-specific code behind adapters, plugins, protocols or modules.
   - Treat the behavior of routes and deep links as a public contract that has tests or a smoke check.

5. Implement by platform.
   - Flutter: use feature-first modules if the repository allows it. Keep widgets declarative, and follow the repository's existing pattern for state management. Isolate platform channels and plugins. Write unit and widget tests, golden or screenshot tests if they are available, and integration tests for critical flows.
   - React Native: keep navigation, storage, native modules, permissions, image and media pickers, and platform branches behind adapters that the repository owns. Verify both the JS behavior and that the native module is available on the affected iOS or Android target. A running Metro bundle does not prove that the native capability works.
   - Android: keep the UI layer and the data layer separate. Use a ViewModel or state holder for screen state, hoist Compose state, and collect state in a lifecycle-aware way. Repositories stay the boundary to the data. Use WorkManager or platform APIs for background work when it is needed.
   - iOS: use SwiftUI for new UI, unless the repository is UIKit-first. Keep views data-driven, and decide deliberately what owns state with State, Binding or Observable-style types. Isolate URLSession and client code. Use async/await where it fits the repository, and bridge UIKit only behind clear boundaries.
   - The container around async content needs a stable layout for loading, error, retry, empty and loaded content. Put retry inside the failed content region, not only in a toast, so users can recover without losing route or scroll context.
   - Treat the safe area, keyboard, orientation, foreground and background, weak networks and app restarts as UX states that the mobile UI must handle from the start, not as bugs to fix later.
   - Generated code: these rules apply to every stack (Flutter `build_runner`/`freezed`/`pigeon`, Android KSP/Hilt/Room/Moshi, iOS `Sourcery` and other generators of accessors or mocks).
     - **Purely generated files:** never edit a file by hand that belongs to the generator alone, and mark it `// DO NOT EDIT`. Put customization in extension points or in handwritten files beside the generated code. You may regenerate such a file freely *only if its working copy is clean and committed*. A dirty or untracked one may hold local edits that a regeneration would silently overwrite, so it needs the snapshot, diff and approval described below.
     - **Files that are generated once and then maintained by hand** are a *different* class. Mark them explicitly `FROZEN` / `HAND-MAINTAINED`, not `DO NOT EDIT`, which tells a reader that they can be regenerated freely. Exclude them from normal regeneration.
     - **Order:** edit the source of truth first (annotations / IDL / `.proto` / templates), then regenerate.
     - **Overwriting:** do not overwrite a file that is maintained by hand or was edited by the user, unless you are explicitly asked to. Even then, compare *before* you overwrite: generate to a temporary or backup path, diff it against the current file, and replace the file only after that diff is reviewed and approved. Delete the backup only once generation has succeeded. Reading the git diff *after* an overwrite in place is too late: edits in dirty or untracked files are silently lost.
     - **After an upgrade of a generator or toolchain**, and not just a change of its input, the shape of the output can change. A cache key that is built only from the input can then silently serve stale output. Force a fresh, full regeneration without the cache, and compare the resulting diff with the drift you expect. An empty diff is a valid result if the upgrade makes no semantic change; what counts is that the regeneration really ran and was not skipped by a stale cache.
     - **Evidence:** if the source of truth, the generator or the toolchain changed, record the command, confirm that it ran fresh and without the cache, and add the generated diff or an explicit note that nothing changed. If you expect a change of shape *or* see one in the diff, also confirm that the runtime or consumer reflects the new schema and, if the artifact carries a version or schema stamp, that the stamp advanced. A clean `build` alone does not prove that the regeneration ran.
     - **An unexpected change of shape in the diff** means: stop and ask for approval. That nobody expected it is no reason to let it through.
     - **Backend code generation** (protobuf, IDL, DI) is not covered here. Load the skill for backend work: `go-microservice-dev` owns the fuller set of rules (never edit generated code by hand, edit the source and then regenerate, back up before you overwrite, a smoke test with a fresh regeneration if a generator changes the shape of its output, regenerate and verify); `python-service-dev` owns the core (never edit generated clients or protobuf output by hand, update the source contract and then regenerate, verify that the generated output is clean or intentionally reviewed).
   - Accessibility is part of the implementation contract. Verify touch target size, focus order, programmatic names for controls that show only an icon, screen-reader labels for compact toolbars, text scaling, contrast, behavior with reduced motion, and that the keyboard and the safe area leave primary and recovery actions reachable. A visible label next to an icon is not enough if a compact mode hides the text.
   - Apply finite-value mapping and the other rules in `references/mobile-platform-boundaries.md`: for hybrid and WebView shells (startup, auth, profile); the contracts for bridges, orientation and the keyboard; the pipelines for media, upload, scan, annotation and review, and for microphone, camera and AI capture; the shells for mobile insights, reports and resources; precision workspaces; restoring interrupted work; tables in landscape; account actions with serious consequences; and safe areas that depend on the pixel ratio (DPR).
   - Apply `references/flutter-dev.md` for the hygiene of what `flutter create` generates, and `references/ios-dev.md` for the registration of iOS simulators.
   - Apply `references/mobile-quality-release.md` for conformance checks, API observability, upload configuration at run time, and update flows of native apps.

6. Debug systematically when behavior is wrong.
   - Reproduce the failure on the smallest affected target: a device, emulator, simulator, preview or focused test.
   - If a device, emulator, simulator, Gradle, Xcode, CocoaPods, adb or NDK blocks the work again and again, that is an app infrastructure defect, not a new one-off gap in the environment. If the same blocker appears again, fix or harden the setup script, the readiness check or the pinned toolchain before you report the app test layer as unavailable.
   - Classify the failure by layer: route/deep link, render/layout, state transition, API/client contract, cache/offline, platform permission/capability, build/signing, or release configuration.
   - Before you change code, look at logs, crash traces, network payloads, lifecycle events, the state of permissions, local storage and feature flags.
   - Prove the cause on each affected platform. Do not assume that a fix in Flutter or shared code covers the behavior of the native host, or the configuration of the store or the runtime.
   - Add regression evidence at the lowest layer that is sufficient, then run broader device and build smoke tests, depending on the risk.

7. Verify on rendered surfaces.
   - Run the repository's formatter, analyzer or linter, type check or build, and focused tests.
   - When you write test code, pick the matching section from the decision table in `testing-strategy/references/test-code-authoring-patterns.md`. Lint it for smells as `testing-strategy/references/fitness-functions.md` §4.1.4 describes.
   - The evidence for a UI/UX redesign includes the target device or form factor, the safe area, keyboard, orientation, dynamic type or text scale, the loading, empty, error and final states, and a screenshot or an equivalent rendered artifact. Mark each dimension as covered, or as `N/A` with a one-line reason.
     - `N/A` is valid only if the reason names a verifiable structural fact, explains why this fact makes the dimension unreachable or unchanged for this slice, and includes a pointer that resolves at review time, such as a file path, config key or commit.
     - Keep the evidence where reviewers can access it. Use sanitized or test accounts, and redact tokens, PII, credentials, private paths and raw personal data. Remove temporary smoke files and scripts before you commit, unless the repository intentionally owns them.
   - Apply `references/mobile-quality-release.md` for **TC traceability** (`tcTest` / sidecar), **import-graph deprecation checks** across Flutter/Android/iOS/KMP, the reusable smoke harness and the recipes for capturing with Android `adb`, checking by serial number that an emulator is ready, and the rules for what structural and functional checks in CI can prove.
   - Inspect the screen on a real device, emulator or simulator, in a preview, or in a captured screenshot for any visible UI change.
   - Return the complete canonical client-record member defined in `../product-ui-ux-design/references/delivery-contract.md` for testing Phase 1 and the design verdict. The member includes its applied rule/decision, affected files/components, preserved behavior, exact command, immutable candidate binding, producer member/version actually exercised, artifacts, tested build/device targets, dimensions/states/input and lifecycle modes, criterion-mapped observations, coverage boundary, and gaps. A screenshot proves only the states of the host or member that were captured; it cannot close a producer member that is not bound. `testing-strategy` records whether the evidence as a whole is sufficient before the design owner records the verdict, which is bound to the candidate.
   - A missing or absent design verdict remains `pending` and blocks the canonical contract's `complete`, MR-ready, merge-ready, and normal MR/handoff readiness states; a mobile screenshot proves only that the app rendered and is never design acceptance. If a criterion for hierarchy, composition, behavior, safe area or keyboard, or one from the brief, fails, return that failure; do not decide questions of taste yourself. Then the design owner applies `delivery-contract.md`'s rejected-candidate path and requires fresh runtime evidence for the revised candidate.
   - If you add a platform, verify each new one with a real platform build and a smoke test that installs and runs the app on the relevant emulator or simulator. Adding the host project, or passing on one platform, does not complete the slice. Record the platform targets, the commands, and a screenshot or runtime evidence.
   - If a change affects what the app does at run time and lower layers cannot prove the behavior, a smoke test on a device, emulator or simulator is a completion gate. This includes changes to native capabilities, callbacks between a WebView and native code, recovery after foreground or background changes, orientation, safe area and keyboard behavior, storage and session restore, route and deep-link behavior, upload and media flows, permissions, and rendered loading, error and final states. If the runner is missing, first attempt normal setup; if still unavailable, stop at `pre-runtime-test-ready` or `blocked` and name the owner, attempted commands, residual risk, and next unblock action. `pre-runtime-test-ready` is handoff-only, not merge-ready, release-ready, or complete.
   - Check accessibility labels, dynamic type or text scale, focus order, what a screen reader can reach, contrast, and touch targets.
   - Where it is relevant, check the effect on startup, scroll and frame stability, image loading, memory, app size, and behavior when the network fails.
   - For release work, verify signing, flavors and schemes, the environment configuration, the effects on the store metadata, crash reporting, the path for a rollback or feature flag, and a smoke test on installable builds.

## Non-Negotiable Rules

- Do not treat one platform that passes as proof that all platforms pass.
- Do not let a list whose items can be reordered, inserted or filtered fall back to the array index as the identity of an item. React Native `FlatList`/`SectionList` take the key from `item.key`, then `item.id`, and only then the array index, so provide an explicit `keyExtractor` (or a stable `item.key`/`item.id`) whenever items lack a stable id. In Flutter, the children of a list need a `ValueKey` or `ObjectKey` based on a stable identity of the item. Without a stable key, the framework reuses the state of an element for the wrong row after a reorder, insert or delete: scroll offset, the contents of a `TextField` or `TextEditingController`, animation progress, and selection or checkbox state move to other rows, and an inline `dispose` can hit the wrong element. It is the same kind of problem as an index used as a key on the web.
- Do not hide a failure on one platform by weakening shared behavior, unless product explicitly accepts the difference.
- Do not let the default fast tests depend on a live network, on credentials, or on anything that only a store provides.
- Do not ship a UI change that affects layout, hierarchy, interaction or visual state without inspecting how it renders.
- Do not add permission prompts, background work, biometric or payment flows, or push or deep-link behavior without explicit states that users can see and explicit handling of failures.
- Do not ship H5 or WebView UI inside an app with a debug console that is visible in production, unbounded fallbacks for the keyboard or layout, or safe-area and orientation behavior that is not tested on the target container.
- Do not ship instrumentation that is only for debugging in any build that can reach real users, real auth or real PII: debug bridges, state or inspection servers in the app, dev overlays and menus, network inspectors, hooks for verbose tokens or remote debugging, or surfaces with mock auth or an auth bypass. This covers App Store/Play production AND TestFlight, enterprise, dogfood, internal and closed testing, and staged rollout; decide by channel and by how sensitive the data is, not by an `isProduction` enum. Exclude the instrumentation from the dependencies or the target of the release build, not with a runtime flag. Verify this on the exact signed artifact for each channel and variant, with a release-blocking row of evidence (digest + variant matrix + check output). Searching for a symbol, or removing the code by hand before a release, is not enough. See `references/mobile-quality-release.md` Release Readiness.
- Do not ship a high-risk action in an app with only optimistic UI, or only generic toasts and error messages. After a weak network, an app restart or a return to the foreground, users must be able to tell whether the operation is pending, succeeded, failed, can be retried, is blocked, or needs support.
- Do not treat a mobile API client as done until these are covered at the client or screen boundary, where they are relevant: an empty response, invalid JSON, an error envelope with a non-2xx status, expired auth, a network failure, cancellation, and extracting the backend's error message.
- Handle finite values in one place, as `references/mobile-platform-boundaries.md` describes: parsing, display labels, defaults and unknown values. Also replace the raw values in tests that do not test this boundary.
- Do not debug an app failure only by reading code if you can collect a runnable reproduction, a trace, a screenshot or a device log.
- Do not claim that a mobile client fix is complete without naming the platform targets that you verified. If required device/emulator/simulator smoke is unavailable after remediation, the status is `pre-runtime-test-ready` or `blocked`, not complete.

## Reference Loading

- When you audit this skill or derive it again from its sources, read `references/source-evidence-map.md` for its sources, the limits of the current extraction, and what was kept, merged or discarded.
- To extract rules from a Figma design AND the workspace of the mobile app together (mapping package classes, checking design tokens against each other, finding deprecation markers), read `../skill-extraction-workflow/references/two-source-extraction-pattern.md`. Use it if both sources are available. It gives design rules and implementation rules that agree, with tokens checked across both sources.
- To choose a platform, weigh shared against native code, or set the boundaries of the client, read `references/mobile-platform-boundaries.md`.
- For Flutter architecture, state, navigation, platform channels, testing, performance, and release checks, read `references/flutter-dev.md`.
- For native Android architecture, Compose, lifecycle, testing, quality, and release checks, read `references/android-dev.md`.
- For native iOS architecture, SwiftUI/UIKit boundaries, state, accessibility, testing, performance, and release checks, read `references/ios-dev.md`.
- For Kotlin Multiplatform (KMP) and Compose Multiplatform, read `references/kotlin-multiplatform.md`. It has the decision matrix for adopting them, the source-set hierarchy with expect/actual, the integration of the iOS framework (direct / CocoaPods / SPM), the Kotlin/Native runtime, what is Stable in Compose MP for iOS, the tiers of code reuse, the matrix of builds and tests, and a table of platform stability. It is required when you evaluate shared logic across Android and iOS, or consider adopting Compose Multiplatform for iOS.
- For mobile testing, accessibility, performance, observability, and release readiness across platforms, read `references/mobile-quality-release.md`.
