---
name: workbox-tests
description: "Use when a project uses or is adopting a Workbox service worker and its caching must stay stable across refactors or upgrades: recipe behavior, precache manifest injection, routes, expiration and cacheable-response plugins, workbox-window events, and choosing a cache strategy per route."
metadata:
  keywords: "workbox, workbox-recipes, workbox-window, precaching, service-worker"
  version: "1.2.9"
---

# workbox-tests

## Overview

This skill tests Workbox-built service workers: assert that an
already-shipped Workbox SW behaves the way its recipes claim, using the
`workbox-precaching` / `workbox-routing` / `workbox-strategies` /
`workbox-recipes` / `workbox-window` packages per
[developer.chrome.com/docs/workbox/modules][wb-modules]. The
design-side counterpart - choosing a strategy per route type and
authoring the Workbox strategy code before pinning it - is in
[references/cache-strategy-design.md](references/cache-strategy-design.md).

[wb-overview]: https://developer.chrome.com/docs/workbox
[wb-modules]: https://developer.chrome.com/docs/workbox/modules
[wb-recipes]: https://developer.chrome.com/docs/workbox/modules/workbox-recipes
[wb-gh]: https://github.com/GoogleChrome/workbox
[wb-inject]: https://github.com/GoogleChrome/workbox/blob/v7.4.1/packages/workbox-build/src/inject-manifest.ts
[wb-image-src]: https://github.com/GoogleChrome/workbox/blob/v7.4.1/packages/workbox-recipes/src/imageCache.ts
[wb-cachenames]: https://github.com/GoogleChrome/workbox/blob/v7.4.1/packages/workbox-core/src/_private/cacheNames.ts
[wb-window-events]: https://github.com/GoogleChrome/workbox/blob/v7.4.1/packages/workbox-window/src/utils/WorkboxEvent.ts
[mdn-destination]: https://developer.mozilla.org/en-US/docs/Web/API/Request/destination
[mdn-claim]: https://developer.mozilla.org/en-US/docs/Web/API/Clients/claim

### Pinned version

Time-sensitive pin - re-check at [wb-gh] on upgrade: Workbox **v7.4.1**
(released May 2026).

## When to use

- A PWA already uses Workbox and tests need to lock its behavior
  against future refactors.
- Migrating from Workbox v6 → v7 - assert each recipe behaves the
  same on the new release.
- A "stale forever" bug report - pin the `workbox-expiration`
  plugin's TTL with a test before patching.
- A `workbox-precaching` injection drifted (build emits wrong
  `__WB_MANIFEST`) - assert the precache manifest shape in CI.

## Choosing a cache strategy

When the SW under test doesn't exist yet, or a hand-rolled `sw.js` is
being migrated to Workbox, start with
[references/cache-strategy-design.md](references/cache-strategy-design.md):
the strategy-per-route-type table (CacheFirst / NetworkFirst /
StaleWhileRevalidate / NetworkOnly), worked Workbox strategy code with
`ExpirationPlugin` + `CacheableResponsePlugin`, the matching Playwright
assertions, an audit table classifying existing hand-rolled fetch
handlers, and invalidation locking (`SW_VERSION` bump + user-opt-in
`skipWaiting`).

## Authoring

### Step 1 - Install test dependencies

Workbox ships no first-party test runner; the canonical pairing is
Playwright (for runtime SW assertions) plus a unit-test runner
(Vitest or Jest) for the `workbox-window` page-side helper:

```bash
npm install --save-dev @playwright/test vitest
# Workbox itself is already a runtime dep at this point
```

### Step 2 - Decide where each assertion lives

| Subject | Runner | Why |
|---|---|---|
| Precache manifest shape (`__WB_MANIFEST`) | Vitest reading the built `sw.js` artifact | Static; no browser needed |
| Recipe behavior at runtime (`pageCache`, `imageCache`) | Playwright | Needs a real `caches` API + fetch interception |
| `workbox-window` events on the page | Playwright (page side) | Listens on `wb.addEventListener(...)` from page code |
| Plugin TTL / quota (`workbox-expiration`) | Playwright with clock manipulation | Needs the SW to actually call the plugin's pruning logic |

### Step 3 - Author the precache-manifest static assertion

```ts
// tests/precache-manifest.spec.ts
import { describe, it, expect } from 'vitest';
import { readFileSync } from 'node:fs';

describe('workbox-precaching manifest', () => {
  it('emits the __WB_MANIFEST entries with revision strings', () => {
    const sw = readFileSync('./dist/sw.js', 'utf8');
    // workbox-precaching tokens; per wb-modules
    expect(sw).toMatch(/precacheAndRoute\s*\(/);
    // injectManifest replaces the self.__WB_MANIFEST placeholder with a JSON array of
    // { revision, url } records, so the placeholder must be gone after the build
    expect(sw).not.toContain('self.__WB_MANIFEST');
    const manifest = sw.match(/(\[\{"revision":[\s\S]*?\}\])/)?.[1];
    expect(manifest).toBeDefined();
    const entries = JSON.parse(manifest!);
    expect(Array.isArray(entries)).toBe(true);
    for (const entry of entries) {
      expect(typeof entry.url).toBe('string');
      // Hashed filenames carry revision: null; non-hashed must have a revision string
      const isHashed = /\.[a-f0-9]{8,}\./.test(entry.url);
      if (!isHashed) expect(typeof entry.revision).toBe('string');
    }
  });
});
```

`precacheAndRoute()` is the entry point exported from `workbox-precaching` per
[wb-modules] - it precaches a file set and manages updates to those files. The
build's `injectManifest` swaps the `injectionPoint` (default
`self.__WB_MANIFEST`) for the stringified manifest, keys sorted, so `revision`
comes before `url` ([wb-inject], v7.4.1, accessed 2026-12-19). A regex for
`self.__WB_MANIFEST = [...]` never matches a real build.

### Step 4 - Author per-recipe runtime tests

Each named recipe has a documented default per [wb-recipes]; pin those defaults
with tests. `imageCache()` is a cache-first strategy with defaults of 60 images
cached for 30 days - pin the 60-entry cap. Two traps make a naive test pass on an
empty cache:

- `imageCache()` matches `request.destination === 'image'` ([wb-image-src]),
  and a `fetch()` call has the empty destination ([mdn-destination]), so
  images requested with `fetch()` are never cached. Load them through `<img>`.
- The first load is not controlled unless the worker claims clients: "pages
  won't use it until they next load" ([mdn-claim]). Wait for the worker, then
  reload (sources accessed 2026-12-19).

```ts
import { test, expect } from '@playwright/test';

test('imageCache() applies the 60-entry default cap', async ({ context, page }) => {
  await page.goto('https://localhost:3000/gallery');
  await page.evaluate(() => navigator.serviceWorker.ready);
  await page.reload();
  expect(await page.evaluate(() => navigator.serviceWorker.controller !== null)).toBe(true);

  // 61 distinct images through <img> (destination 'image'); each URL must answer 200
  await page.evaluate(() => Promise.all(Array.from({ length: 61 }, (_, n) =>
    new Promise((resolve) => {
      const img = new Image();
      img.onload = img.onerror = resolve;
      img.src = `/img/test-${n}.png`;
      document.body.append(img);
    }))));

  let [sw] = context.serviceWorkers();
  if (!sw) sw = await context.waitForEvent('serviceworker');

  // ExpirationPlugin prunes asynchronously: poll until the cache settles at the cap
  await expect.poll(() => sw.evaluate(async () => {
    const cacheName = (await caches.keys()).find(k => k.includes('image'));
    if (!cacheName) return 0;
    return (await (await caches.open(cacheName)).keys()).length;
  })).toBe(60);
});
```

The other five recipe tests - `pageCache()` (network-first, 3s
network-timeout default), `offlineFallback()` (`offline.html` default),
`googleFontsCache()` (30 fonts / 1 year), `staticResourceCache()`
(stale-while-revalidate), and `warmStrategyCache()` (warms declared URLs on
install) - are in [references/recipe-tests.md](references/recipe-tests.md),
each retaining its test-invariant default.

### Step 5 - Author `workbox-window` event tests

`workbox-window` is the page-side companion for registering the SW, managing
updates, and responding to lifecycle events per [wb-modules]. Its lifecycle
events are `installing`, `installed`, `waiting`, `activating`, `activated`,
`controlling` and `redundant`, plus `message` ([wb-window-events], v7.4.1,
accessed 2026-12-19). Listen on the ones the page uses from the page context:

```ts
test('wb.addEventListener installed fires after register()', async ({ page }) => {
  await page.goto('https://localhost:3000/');

  const events = await page.evaluate(() => new Promise<string[]>((resolve) => {
    // @ts-expect-error workbox-window global from the page bundle
    const wb = new window.Workbox('/sw.js');
    const fired: string[] = [];
    wb.addEventListener('installed',   () => fired.push('installed'));
    wb.addEventListener('waiting',     () => fired.push('waiting'));
    wb.addEventListener('controlling', () => fired.push('controlling'));
    wb.addEventListener('activated',   () => fired.push('activated'));
    wb.register();
    setTimeout(() => resolve(fired), 3000);
  }));

  // First install fires installed + activated; waiting only fires on update with a controller already present
  expect(events).toContain('installed');
  expect(events).toContain('activated');
});
```

The full event map is `WorkboxEventMap` in the `workbox-window` source
([wb-window-events]).

### Step 6 - Test the cacheable-response plugin gate

Per [wb-modules], `workbox-cacheable-response` restricts which requests are
cached by response status code or headers. A common config is `statuses: [200]`.
Assert that a 404 is not cached:

```ts
test('CacheableResponsePlugin excludes non-200 from cache', async ({ context, page }) => {
  await page.goto('https://localhost:3000/');
  await page.evaluate(() => fetch('/api/known-404').catch(() => {}));
  await page.waitForTimeout(300);

  let [sw] = context.serviceWorkers();
  if (!sw) sw = await context.waitForEvent('serviceworker');

  const cachedKnown404 = await sw.evaluate(async () => {
    for (const name of await caches.keys()) {
      const c = await caches.open(name);
      for (const req of await c.keys()) {
        if (req.url.endsWith('/api/known-404')) return true;
      }
    }
    return false;
  });
  expect(cachedKnown404).toBe(false);
});
```

## Running

### Locally

```bash
npm run build           # produces dist/sw.js with __WB_MANIFEST injected
npx vitest run tests/precache-manifest.spec.ts
npx playwright test tests/workbox-recipes.spec.ts
```

The build step is non-optional - `workbox-precaching` only emits
the precache manifest at build time per [wb-modules]
(`workbox-build` / `workbox-webpack-plugin` / `workbox-cli`).

### In CI

```yaml
jobs:
  workbox-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - uses: actions/setup-node@v4
        with:
          node-version: 20
      - run: npm ci
      - run: npm run build
      - run: npx playwright install --with-deps chromium
      - run: npx vitest run tests/precache-manifest.spec.ts
      - run: npx playwright test tests/workbox-recipes.spec.ts
```

The unit (Vitest) step gates fast; the Playwright recipe step
catches the runtime-only regressions.

## Parsing results

Workbox runtime caches are observable via three surfaces:

| Surface | What it shows | How to read |
|---|---|---|
| `caches.keys()` | All cache namespaces (e.g. `workbox-precache-v2-https://localhost:3000/`, `pages`, `images`) | `sw.evaluate(() => caches.keys())` |
| `caches.open(name).keys()` | URLs cached in a namespace | Filter by URL pattern to assert what the recipe captured |
| Playwright `page.on('request')` | Network egress per request | Empty for cache-hit served paths = recipe working |

When an assertion fails on the cache-content surface, also check
the namespace name: Workbox v7 names the precache
`<prefix>-precache-v2-<registration scope>` (prefix `workbox` by default,
[wb-cachenames], accessed 2026-12-19) and uses recipe-default names (`pages`, `images`, `static-resources`,
`google-fonts-stylesheets`, `google-fonts-webfonts`) for recipes
unless overridden via `cacheName` option per [wb-recipes].

## CI integration

For projects that ship Workbox: lock both the precache manifest
*and* one runtime recipe behavior per PR.

```yaml
- name: Workbox unit + e2e
  run: |
    npm run build
    npx vitest run tests/precache-manifest.spec.ts
    npx playwright test tests/workbox-recipes.spec.ts
```

For projects that publish a service worker as part of a release
artifact (separate from app deploy), gate the release on the same
two steps - a Workbox regression that escapes to prod usually
manifests as stale-forever or never-installed, both invisible
without test coverage.

## Anti-patterns

| Anti-pattern | Why it fails | Fix |
|---|---|---|
| Assert recipe behavior only on first page load | The first load is uncontrolled unless the SW claims clients ([mdn-claim]); `networkidle` does not change that | Wait for `navigator.serviceWorker.ready`, then reload (Step 4) |
| Assert `caches.keys()` includes a fixed namespace name | Per [wb-recipes], default names can be overridden via `cacheName`; the precache name ends with the registration scope ([wb-cachenames]) | Match by substring (`name.includes('-precache-v2')`) |
| Trigger image or static-resource recipes with `fetch()` | `fetch()` has the empty destination ([mdn-destination]); `imageCache()` and `staticResourceCache()` match by destination, so nothing is cached | Load through `<img>`, `<link>` or `<script>` (Step 4) |
| Use Vitest with a JSDOM-mocked `caches` for recipe behavior | JSDOM does not implement Cache Storage faithfully; ServiceWorkerRegistration is absent | Use Playwright for runtime recipe assertions (Step 4) |
| Assume `precacheAndRoute(self.__WB_MANIFEST)` works without a bundler | `__WB_MANIFEST` is injected at build time per [wb-modules]; CDN-served `workbox-sw` skips it | If using `workbox-sw` (CDN loader per [wb-modules]), drop the precache assertion |
| Test 60-entry cap by checking `caches.match` returns | `ExpirationPlugin` prunes async; tight `await` returns stale state | Poll the cache count with `expect.poll` (Step 4 `imageCache()` test) |
| Skip the `workbox-window` event tests entirely | The page-side "update available" UX is built on these events; breaks silently | Step 5 covers the lifecycle events |

## Limitations

- **Per-recipe defaults can drift across Workbox majors.** The
  60-image / 30-day / 1-year numbers cited above are the v7.x
  defaults per [wb-recipes]; consult the recipe page at the pinned
  Workbox version before treating the numbers as test invariants.
- **`__WB_MANIFEST` is build-tool-injected.** Tests against the
  static `dist/sw.js` only pass when the bundler ran - local
  `vitest run` against `src/sw.js` will fail to find the array.
- **Cache Storage quota is browser-internal.** Workbox's
  `ExpirationPlugin` `maxEntries` is asserted here; the browser's
  own quota (Step 4 of `offline-fallback-tests`)
  is a separate ceiling not testable from `workbox-*` alone.
- **`workbox-window`'s `waiting` event only fires on update.** A
  test that asserts `waiting` on first install will fail by design - see [wb-modules] for the per-event firing conditions.
- **CDN-served `workbox-sw`** sidesteps precaching entirely per
  [wb-modules]; this skill's Step 3 assertion does not apply to
  CDN-loader projects.

## References

- Workbox overview ("Production-ready service worker libraries and
  tooling") - [wb-overview].
- Workbox modules (per-package one-line descriptions; the
  `workbox-precaching` / `workbox-window` / `workbox-routing` /
  `workbox-strategies` / `workbox-recipes` family) - [wb-modules].
- Workbox recipes (`pageCache`, `staticResourceCache`, `imageCache`,
  `googleFontsCache`, `offlineFallback`, `warmStrategyCache` with
  defaults) - [wb-recipes].
- Workbox repo (v7.4.1 release, May 2026) - [wb-gh]. Source files at the
  v7.4.1 tag, accessed 2026-12-19: `injectManifest` replacement
  ([wb-inject]), `imageCache()` defaults and destination match
  ([wb-image-src]), cache names ([wb-cachenames]), `workbox-window` events
  ([wb-window-events]).
- MDN `Request.destination` (`fetch()` requests have the empty
  destination) - [mdn-destination], accessed 2026-12-19.
- MDN `Clients.claim()` (pages use a new worker only from their next load
  unless it claims them) - [mdn-claim], accessed 2026-12-19.
- Strategy design + authoring (per-route strategy table, audit of
  hand-rolled SWs, invalidation locking) -
  [references/cache-strategy-design.md](references/cache-strategy-design.md).
- Generic `context.serviceWorkers()` Playwright patterns - the
  `service-worker-lifecycle-tests` references.
- Sibling skills:
  `offline-fallback-tests`,
  `service-worker-lifecycle-tests`.
