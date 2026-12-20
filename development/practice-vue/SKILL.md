---
name: practice-vue
description: 'Use when writing, reviewing, or refactoring Vue 3 single-file components, composables, and Nuxt applications built with TypeScript, Vue Router, and Pinia. Not for React or Svelte components, or for server-only Node services.'
---

# Vue practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Applies Vue `3.5` Composition API forms, Nuxt `4` conventions, and `.vue` toolchain overrides on top of the project's TypeScript setup.

## Before you write

Language tooling (package manager, test runner, validation, and non-`.vue` rules) follows the project's TypeScript setup. Read `package.json`, the lockfile, `nuxt.config.ts`, `vite.config.ts`, `tsconfig.json`, `eslint.config.js` or `eslint.config.mjs`, and `.prettierrc` first. The project's pinned version and existing tools win over every row here; never raise a pin or migrate unless asked. Do not pin a Vue `3.6` pre-release (`3.6.0-rc.19` and earlier). `vue-tsc` `3.4` requires TypeScript `5` or `6` (or `typescript@npm:@typescript/typescript6`) because TypeScript `7.0` ships no JS compiler API (`typescript/lib/tsc`); keep the project's `typescript` pin.

Grounded on 2026-12-12 against `vue` `3.5.47` and `nuxt` `4.7.1`.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Type checker | `vue-tsc` `3.4` | `tsc --noEmit` | Overrides TypeScript practice: `Vite` transpiles without checking, and only `vue-tsc` checks `.vue` templates (requires TypeScript `5` or `6`, not TypeScript `7.0`) |
| Linter (`.vue`) | ESLint `10` with `eslint-plugin-vue` `10` and `@vue/eslint-config-typescript` (`@nuxt/eslint` in Nuxt) | `oxlint` `vue` plugin and `biome` | Overrides TypeScript practice for `.vue` files: `oxlint` covers script tags only, and `biome` marks Vue support experimental and off by default |
| Formatter (`.vue`) | Prettier `3` | `biome` | Overrides TypeScript practice for `.vue` files: `biome` marks Vue support experimental and off by default |
| Component tests | `@vue/test-utils` `2.6` | `@testing-library/vue` | Vue docs warn about `Suspense` in `@testing-library/vue` (last released `2024-05-18`) |
| Nuxt runtime tests | `@nuxt/test-utils` `4.5` with `happy-dom` | Hand-built Nuxt mocks | Runs components inside a Nuxt runtime (`mountSuspended`, `mockNuxtImport`) |
| State | `Pinia` `4` setup stores | `Vuex` | `Vuex` is superseded and Vue `2` support was dropped in `2025` |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| Options API (`data`, `methods`, `this`) | `<script setup lang="ts">` | Vue `3.2` |
| `defineProps({ title: String })`, `defineEmits(['change'])` | `defineProps<{ title: string }>()`, `defineEmits<{ change: [id: number] }>()` | Vue `3.3` |
| `:value` plus `@update:modelValue` | `defineModel<string>({ required: true })` (prefer `required: true` over `default` so parent is not left `undefined`) | Vue `3.4` |
| Re-running a watcher for one shot | `{ once: true }` option on `watch` | Vue `3.4` |
| `withDefaults(defineProps<Props>(), { size: 'md' })` | `const { size = 'md' } = defineProps<Props>()`; pass a destructured prop to a composable as a getter `() => size` and read with `toValue()` in `watchEffect` | Vue `3.5` |
| `const input = ref(null)` matching `ref="input"`, or `$refs.input` | `useTemplateRef('input')` | Vue `3.5` |
| Hand-rolled watcher cancellation flags | `onWatcherCleanup(() => controller.abort())` inside the watcher | Vue `3.5` |
| `{ deep: true }` on a large tree | `deep: <number>` depth limit, or `watchEffect` | Vue `3.5` |
| Counter for DOM ids | `useId()` for SSR-safe DOM ids | Vue `3.5` |
| `defineModel` options referencing a destructured prop | Do not reference a destructured prop in `defineModel` options (compile error) | Vue `3.5.44` |
| `this.$refs` on a `<script setup>` child; untyped `useSlots()` | `defineExpose({ focus })` before any `await`; `defineSlots<{ default(props: { item: T }): any }>()` | Vue `3.2` (`defineExpose`), `3.3` (`defineSlots`) |
| `pages/`, `components/`, `composables/` at project root | `app/pages/`, `app/components/`, `app/composables/`, `app/app.vue`, `app/error.vue`, and `server/` | Nuxt `4.0` |
| `future.compatibilityVersion: 5` | Leave unset until Nuxt `5` ships | Nuxt `4.2` |
| `$fetch('/api/x')` in setup, or `useAsyncData(fn)` with a generated key | `await useFetch('/api/x')` or `useAsyncData('user:' + id, fn)` in setup (use `$fetch` only in event handlers); use `callOnce()` for Pinia actions instead of `useAsyncData`; drop `lazy` when `await` must block navigation | Nuxt `3.0+` (`callOnce` since `3.9`) |
| `h3` `defineEventHandler` and auto-imported helpers | Import `defineHandler` and helpers explicitly from `nuxt/server` (not auto-imported on Nuxt `4`; `nuxt/server` validators take a Standard Schema or a function) | Nuxt `4.6` (`defineHandler` in `4.7`) |
| `createError({ statusCode, statusMessage })` | `createError({ status, statusText })` from `nuxt/server` | Nuxt `4.6` |
| `isError(e)` | `isNuxtError(e)` from `nuxt/server` | Nuxt `4.6` |
| `event.node`, `event.path` | `event.req`, `event.res`, `getRequestURL(event).pathname` | Nuxt `4.6` |
| `getRouterParam` assumed decoded | Pass `{ decode: true }` | Nuxt `4.6` |
| `sendRedirect(event, path)` without `return` | `return sendRedirect(event, path)` | Nuxt `4.6` |
| Adding `nitro` dependency by habit | Keep default `nitropack` `v2` unless the task asks for Nitro `v3` (listing `nitro` selects Nitro `v3` RC, changing route rule patterns and error formats) | Nuxt `4.7` |

- Reactivity and SSR: `watchEffect` tracks dependencies only before its first `await`; refs inside `v-for` fill an array in no guaranteed order; under SSR, touch the DOM only in `onMounted()` and remove listeners in `onUnmounted()`.
- Config files: ESLint `10` uses flat config (`eslint.config.js` or `eslint.config.mjs`), and `@nuxt/eslint` does not support legacy `.eslintrc`. Vite apps pair `eslint-plugin-vue` `flat/recommended` with `@vue/eslint-config-typescript` via `withVueTs`; Nuxt uses `@nuxt/eslint` with `withNuxt` (installed via `npx nuxt add eslint`). `vue/no-mutating-props` is in `flat/essential` (and `flat/recommended`); `vue/html-self-closing` and `vue/require-default-prop` are in `flat/strongly-recommended` (and `flat/recommended`). Nuxt `4.7.1` requires Node `^22.22.3 || ^24.15.0 || >=26.0.0`.
- Testing setup: Vite DOM tests run Vitest with `environment: 'happy-dom'` and `@vue/test-utils`. A Nuxt test file runs in one environment only (`@nuxt/test-utils/runtime` or `@nuxt/test-utils/e2e`); split them into separate Vitest projects with `await defineVitestProject({ test: { name: 'nuxt', environment: 'nuxt' } })` from `@nuxt/test-utils/config`.
- Build and declarations: `Vite` never type-checks; a passing build proves nothing about types. Emit `.vue` declarations with `pnpm exec vue-tsc --declaration --emitDeclarationOnly`. Upgrade Nuxt only when asked with `pnpm nuxt upgrade`.

## Check the work

On an untrusted checkout, such as a contributor pull request, read the `package.json` scripts first. Run them only with the user's consent or in a credential-free sandbox: a script runs with your process access, and `timeout` bounds only duration.

Run the project's own scripts first (and its language test command), each under a timeout. Without project scripts, run the `.vue` checks directly:

```sh
timeout 120 pnpm exec prettier --check .
timeout 300 pnpm exec eslint .
timeout 300 pnpm exec vue-tsc --noEmit
```

In Nuxt projects, also run:

```sh
timeout 600 pnpm exec nuxt build
```

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | refreshing this skill or checking where a fact came from |
