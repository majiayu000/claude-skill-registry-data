---
name: react-native-expo-expert
description: Use when building, reviewing, upgrading, debugging, or shipping React Native/Expo apps — Expo SDK upgrades, expo-router, native UI, Reanimated/gestures, data fetching, offline caching, MMKV/secure storage, EAS Build/Submit/Update, OTA compatibility, project structure, and mobile-native UX. Do not use for cross-platform design-system audits — use `mobile-design-systems`; do not use for platform-neutral offline protocol design — use `mobile-data-offline`; do not use for production release governance — use `mobile-release-security`.
personas:
  - MOBILE
  - DEV
  - UX
triggers:
  - react native
  - expo
  - expo router
  - expo-router
  - reanimated
  - gesture handler
  - eas build
  - eas update
  - ota update
  - nativewind
  - unistyles
  - mmkv
  - hermes
tech_stack:
  - react-native
  - expo
  - typescript
  - reanimated
  - eas
---

# React Native / Expo Expert

## Objective

Build Expo and React Native apps that use the platform rather than imitate the web. Optimize for correct SDK-specific behavior, native navigation/UI, UI-runtime motion, disciplined server state, secure persistence, and release/OTA compatibility.

## Required workflow

1. **Detect the exact project before acting.** Read `package.json`, lockfile, `app.json`/`app.config.*`, `eas.json`, Metro config, Babel config, Expo SDK, React Native/React versions, New Architecture status, whether native `ios/`/`android/` are tracked, and package manager.
2. **Do not memorize upgrade answers.** For upgrades or installs use the official SDK-aware upgrade tooling/commands for the exact installed SDK plus current Expo docs; if using `@expo/agent-cli`, verify the current package/version rather than blindly executing a floating `@latest` command. Read `references/upgrade-traps.md` before changing SDK or replacing deprecated packages.
3. **Keep routes thin.** The `app/` directory is routes/layouts only. Screen bodies, feature components, utilities, types, and business logic live outside it. Never restructure an existing project merely to satisfy a template.
4. **Use native primitives first.** In SDKs that provide `@expo/ui`, prefer native controls for sheets, switches, sliders, pickers, menus, and grouped form rows instead of counterfeit cross-platform replacements. See `references/native-ui-animation.md`.
5. **Keep motion on the UI runtime.** Use Reanimated worklets for gesture-coupled/high-frequency motion. Do not use the legacy core `Animated` runtime as the default for new interactive motion.
6. **Model data screens honestly.** Loading, error, empty, content, offline/paused, hydration, and refresh failure are distinct states. Never collapse them into a spinner-and-list.
7. **Treat OTA as a compatibility system.** Build/update/branch/channel/runtime version are separate concepts. Never publish production updates without explicit target confirmation. See `references/eas-release-update.md`.

## Non-negotiable rules

- Never put components, types, hooks, or utilities inside `app/`; routes import implementations from feature/screen modules.
- Always provide a route matching `/` (it may live inside a group).
- Use `_layout.tsx` for stacks/tabs and `Link` from `expo-router` for navigation. In SDK 56+, import React Navigation compatibility APIs from `expo-router/react-navigation`, not directly from `@react-navigation/*` when Expo provides the re-export.
- Use kebab-case route/component filenames and remove old route files after restructuring.
- Wrap the root layout in `GestureHandlerRootView` before gesture-dependent UI.
- Use `expo-secure-store` for tokens. Never store auth tokens in AsyncStorage.
- Use MMKV for fast non-sensitive key-value data only; it is synchronous and memory-mapped, not a secret store or an unbounded blob/database replacement.
- Server state belongs in TanStack Query or an equivalent cache. Do not duplicate server state into Zustand/Redux.
- Persisted auth/onboarding state must hydrate before redirecting or rendering protected shells.
- Mutations disable repeat submission while pending, preserve drafts on failure, and roll back or mark unsynced when optimistic updates fail.
- Never place secrets in `EXPO_PUBLIC_*`; those values are bundled into the client.
- `.easignore` takes precedence in build archives where applicable; audit it so secrets, local credentials, and unnecessary files do not enter EAS build contexts.

## Reference router

| Need | Read |
|---|---|
| Expo project structure and expo-router conventions | `references/project-structure-router.md` |
| Native UI, animation, gestures, keyboard, reduced motion | `references/native-ui-animation.md` |
| Fetch/TanStack Query/offline/cancellation/auth hydration | `references/data-offline.md` |
| EAS Build/Submit/Update, channels, runtime versions, secrets, store release | `references/eas-release-update.md` |
| SDK upgrade flow, deprecated package replacements, Hermes/platform traps | `references/upgrade-traps.md` |

## Completion checklist

- [ ] Exact Expo SDK/RN/React versions and New Architecture status are known.
- [ ] Routes are thin; navigation structure has `/`, auth gating, deep-link behavior, and typed route usage where enabled.
- [ ] Native controls/platform conventions are preferred over hand-rolled web-like replacements.
- [ ] Motion runs on the correct runtime, has reduced-motion variants, and was tested on a release build.
- [ ] Data screens handle first load, refresh, error, empty, offline/paused, and hydration correctly.
- [ ] Tokens/secrets use secure storage/EAS secrets; no public env secret or leaked build-context file exists.
- [ ] OTA/native compatibility was classified before promising an update.
- [ ] Typecheck, lint, unit tests, and release-build/device verification appropriate to the change were run.

## Cross-references

- Design rules and native-slop audit: `mobile-design-systems`
- Data/sync/database depth: `mobile-data-offline`
- Store/security release gate: `mobile-release-security`
