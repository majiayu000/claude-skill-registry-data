---
name: next-to-start
description: "Check or migrate a Next.js 16 App Router app to TanStack Start with Codemod and verify the same user flows."
disable-model-invocation: true
license: MIT
metadata:
  reviewed: "2026-12-25"
  sources: "Dev Agrawal, https://codemod.com/blog/next-to-tanstack-start (2026-12-22), Codemod registry next-to-tanstack-start@0.1.1 README.md (Apache-2.0, modified guidance), Codemod CLI 2.2.1, TanStack Start React migration guide https://tanstack.com/start/latest/docs/framework/react/migrate-from-next-js"
---

# next-to-start

Use the [Next.js to TanStack Start codemod](https://codemod.com/blog/next-to-tanstack-start) for React apps. For a compatibility question, preview or `preflight only`, stop after step 1.

## 1. Check the target without writing

Work from the lockfile root with Node 22+ and Codemod CLI 2.2.0+. Check the resolved Next.js version and look for `app/` or `src/app/`. Inventory `pages/` and `src/pages/` separately. Compatible API handlers can move, but Pages Router screens can be left behind silently. Flag those URLs as manual work. If the target isn't a Next.js 16 App Router app, explain the mismatch and stop.

For a monorepo, append `--param app=apps/web` to **both** codemod runs, replacing the example with the selected relative directory. Resolve ambiguity before running. Unattended selection can silently take the first app.

Search the original app and its shared packages before the rewrite. Record each cached function or file, its key, lifetime and invalidating writes. Follow aliases and re-exports. The report can omit these functions even when the generated cache helpers do nothing. If `git grep` exits 1 (no matches), continue to the report.

```sh
git status --short
git grep -nE 'use cache|cacheLife|cacheTag|revalidate(Tag|Path)|updateTag|unstable_cache' -- .
npx codemod@latest next-to-tanstack-start --param reportOnly=true
```

Read the full result if the CLI truncates it. Substitute the printed run ID below and inspect `output.report.issues` for locations, options and verification steps.

```sh
npx codemod@latest workflow status --id "RUN_ID" --format json
```

Stop on a refusal. Name the blocker and the smallest change that would preserve behavior. Keep protections such as BotID in place until an equivalent is verified. Skipping installation and formatting alone still permits writes.

Done when the target, blockers, uncovered routes, cache inventory and skipped checks are known and the working tree matches its initial state.

## 2. Migrate one app

Match the repo's pinned package manager and version. Record the starting commit, run the existing build and tests, and capture a few real outcomes to replay, such as a dynamic URL, a protected redirect and a persisted form submission. Use test accounts and isolated data. Run the migration only from a clean Git tree. If a check or earlier edit left changes, identify them and preserve them.

```sh
npx codemod@latest next-to-tanstack-start
```

Review shell steps for package installation and formatting. For an authorized unattended run, append `--approve=shell --no-interactive`. Keep install lifecycle scripts off by default and review any skipped scripts.

On failure, inspect the run output and `git status --short`. Exit 2 can also mean that installation failed **after** writes. If the app's `src/start/migration.json` exists, compare it with the diff and follow the failed step's recovery instructions. Resume only after fixing the cause. Avoid applying a second transformation over partial changes.

Done when the run has finalized, the lockfile passes a frozen install and the migration record matches the intended app and shared workspace changes.

## 3. Verify behavior

Read `src/start/REPORT.md` and `src/start/report.json` under the app. Reconcile flagged, dropped and unverified behavior with the original routes. Review generated compatibility modules in `src/start/next/`, image optimization, metadata, rewrites and any deployment scripts still using `.next`.

Map every cache occurrence to its replacement or document why it can be retired. Verify reuse on repeated reads, expiry and fresh data after a write at the layer that owns the cache. Router invalidation alone leaves server and CDN caches untouched. Treat any unexplained loss of caching or invalidation as an incomplete migration.

Check the lockfile diff and install warnings even when the migration reports zero flags. Use the project's dependency audit to identify newly introduced advisories and report the affected dependency paths.

Run the app's typecheck (generate the route tree first), lint, tests and production build. With no scripts, use `npx tsr generate`, `npx tsc --noEmit` and `npx vite build` as applicable. Replay the baseline in dev and against the built server (`node .output/server/index.mjs` for Nitro). Check response codes, sessions, writes and denied requests. Wait for interactive controls before acting. Verify server functions still enforce authorization and keep sensitive errors out of browser responses.

Done when each baseline outcome is accounted for. Report the route count, checks run, remaining flags with file locations and any untested flows. Mark unresolved regressions or missing routes as incomplete.
