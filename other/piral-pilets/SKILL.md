---
name: piral-pilets
description: "Use when implementing or reviewing a Piral pilet, covering setup and teardown, page and extension registration, shared events and data, import maps, typed APIs, routing, emulators, framework converters, and pilet tests."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Piral Pilets

A pilet is an independently built and deployed frontend module for a Piral app shell. It exports `setup(api)` and contributes pages, UI extensions, and feature behavior through the shell's generated `PiletApi`. This skill owns the pilet-side contract. The overall boundary and package choice are in `piral-architecture`; creating a shell belongs to `piral-development`.

The API details here were checked against Piral 1.13.0 (published 2026-12-03), its published TypeScript declarations, and a generated 1.13.0 pilet/scaffold on 2026-12-18/19. The official docs snapshot from 2026-12-03 contains older examples, so the installed `PiletApi` declaration and CLI help outrank a copied snippet.

## Lifecycle and entry point

```tsx
import type { PiletApi } from '<shell-package>';

export function setup(api: PiletApi) {
  api.registerPage('/orders/:id', OrderPage);
  api.registerExtension('order-detail-footer', OrderActions);
}

export function teardown(api: PiletApi) {
  // Release only resources the shell cannot track, such as sockets, timers, or listeners you added yourself.
}
```

- `setup(api)` runs once when the pilet loads; registrations become live after it returns. It may return a promise, but the docs promise that the shell waits while the pilet specification says waiting may depend on loading strategy. Register essential pages early and do not rely on arbitrarily slow async setup for first paint.
- Keep startup deterministic: validate required data, register the main page, then do optional work. A thrown error prevents that pilet from contributing and should be surfaced by the shell.
- The shell removes registrations it tracks (pages, extensions, and standard-plugin contributions) when a pilet unloads. `teardown(api)` is for your own sockets, timers, subscriptions, and non-Piral DOM listeners. Its documented contract is synchronous; there is no async teardown guarantee.
- Hot reload calls setup again; make setup safe to repeat and do not assume module state survives a full reload. Piral shared data and events are in-memory, not persistence.

## Scaffold and everyday commands

Inside a pilet project, after `npm install`, run the project-local CLI with `npx --no-install`:

```text
npx --no-install pilet --version
npx --no-install pilet debug
npx --no-install pilet build
npx --no-install pilet validate
```

To create a pilet, start from a published shell package or the shell's built emulator tarball. A generated 1.13.0 app shell places that file at `dist/emulator/<shell-name>-<version>.tgz`:

```text
npm init pilet@1.13.0 -- --source <shell-package-or-tgz> --target my-pilet --bundler vite --defaults
cd my-pilet
npm install
```

The current scaffold creates `pilet.json` with the `piralInstances` selection and TypeScript target metadata, and a `package.json` whose `importmap.inherit` names the shell. Older docs show a package-level `piral.name`; do not rewrite a working scaffold to match an old snippet. If editing the manifest, verify the installed CLI's resulting config with `pilet --help` or a dry build.

`piral debug` and `pilet debug` are long-running development servers. When shell APIs, the emulator, or shared types change, rebuild the shell emulator (`piral build --type emulator`) and refresh the pilet's emulator dependency: for a published shell package, use `pilet upgrade`; for a local tarball, update and reinstall that dependency. Regenerate declarations before trusting new types or reproduced behavior.

## Registration API

Core pilet API verified in 1.13.0:

| Call | Purpose and contract |
| --- | --- |
| `api.registerPage(route, Component, meta?)` | Registers a routed page. Returns a disposer; automatic cleanup also runs on unload. |
| `api.unregisterPage(route)` | Removes the registration for that route. |
| `api.registerExtension(name, Component, defaults?)` | Contributes a component to a named `ExtensionSlot`. Returns a disposer. Multiple pilets may contribute to one slot. |
| `api.unregisterExtension(name, Component)` | Removes that component from the slot; pass the same component reference. |
| `api.Extension(props)` / `api.renderHtmlExtension(element, props)` | Renders an extension slot in a manually managed React tree or DOM element. Prefer `<ExtensionSlot>` in normal JSX. |
| `api.emit(type, payload)`, `api.on(type, handler)`, `api.once(...)`, `api.off(...)` | Pilet event emitter. Events reach current listeners and are not replayed to later pilets. |
| `api.getData(key)`, `api.setData(key, value, options?)` | Shared data store. The first writer owns a key; a later writer receives `false` and does not overwrite it. Write `null` to release a key. |
| `api.meta` | The current pilet's metadata: name, version, spec, link, configuration, custom fields, and base path. |

Standard-plugin methods exist only when the shell installs the matching plugin. `registerMenu`, `registerModal`/`showModal`, `registerTile`, `showNotification`, `setTranslations`/`translate`, and connector methods are not core. For example, `registerMenu` comes from the menu plugin and its settings accept a `type` such as `general`, `admin`, `user`, `header`, or `footer`. Read the generated `PiletApi` type before calling any standard method. Do not call `window` globals or import another pilet's source.

Pages can be lazily loaded with `React.lazy` and `Suspense`, as the official scaffold's page does. Keep the page module default-exported, and let the shell's loading boundary handle the suspense fallback.

## Routing and navigation guards

The shell owns one router; a pilet uses that installed router version and never mounts another top-level router. React Router matching supports dynamic segments (for example `/orders/:id`) and wildcard routes (for example `/admin/*`).

The actual 1.13.0 generated scaffold uses `react-router-dom` 5.x, while the routing guide describes v6. Check the pilet's `package.json`:

- React Router v5: use `Link`, `useParams`, `useRouteMatch`, and `useHistory`; do not call `useNavigate`.
- React Router v6+: use `Link`, `useParams`, and `useNavigate`; do not paste v5 `Switch` or `useHistory` examples.

A pilet can render a redirect or a login prompt when its own state says the user is signed out. That is navigation UX, not a security boundary; the server authorizes data and operations. See `piral-operations` for the authentication and feed controls.

## Sharing between pilets

| Need | Use | Do not assume |
| --- | --- | --- |
| Notify or trigger an action | `api.emit` / `api.on` | That a pilet loaded later receives earlier events, or that events persist. |
| Share a small snapshot or flag | `api.setData` / `api.getData`, optionally `api.on('store-data', handler)` | That another pilet may overwrite the key; only the first owner can write it. |
| Share a library instance | The shell import map; see the next section | That a free global, `window` property, or cross-pilet import is supported. |
| Contribute UI to a named place | Extension slot and `registerExtension` | That slot names or parameter shapes are private implementation details. |
| Reactive cross-pilet application state | A shell plugin with its own API | That Piral events or data are a general reactive store. |
| Keep a value across reloads | URL parameters or browser storage | That in-memory shared data survives. |

An extension slot owner renders `<ExtensionSlot name="order-detail-footer" params={{ orderId }} />`; a contributor calls `api.registerExtension('order-detail-footer', OrderActions)`. The contributor receives `params` from the slot. Slots render contributions in the order their `api.registerExtension` calls run. Pilet `setup` calls start in feed/load order, but setup work can be asynchronous and finish out of order, so registration order is not guaranteed feed order; use the slot's `order` callback for final display order. `empty` supplies fallback content, and `render` wraps the result, including that fallback unless `emptySkipsRender` is set. The docs' `limit={1}` example is not implemented in 1.13.0: it does not cap contributions, so never rely on it for access control or exclusivity.

## Dependencies and import maps

React, ReactDOM, the router, the design system, and i18n are normally shared by the shell. In the pilet, inherit the shell's map and list only libraries the pilet itself contributes:

```json
{
  "importmap": {
    "inherit": ["my-shell"],
    "imports": {
      "my-feature-chart": ""
    }
  }
}
```

- `importmap.inherit` avoids bundling a second React/router. The generated 1.13.0 pilet uses this mechanism.
- A pilet `imports` entry becomes a side-bundle that the pilet loads and registers. Shell central entries are pure externals. Resolution prefers the central entry, then an already-registered shared instance, then the pilet's own side-bundle.
- Do not depend on two versions of React or another singleton coexisting. Shared data, events, and shared module instances still do not provide application-level state management.
- If a new pilet-side library is declared, make sure it is listed in the pilet's import map; a normal `import` from a package that exists only in `devDependencies` can be bundled privately instead of shared, which may create a second instance.

## TypeScript contract

Import the type from the generated shell declaration:

```ts
import type { PiletApi } from 'my-shell';
```

The emulator package installed in `devDependencies` supplies `PiletApi`; `pilet declaration` bundles declarations into the pilet's `dist`. Do not hand-edit generated declaration files. For product-specific API, events, or extension slots, augment the `piral-core/lib/types/custom` module in a shell-owned declaration so every pilet sees the same contract. Avoid `any` around `api`: if a plugin method is missing from the type, first confirm the shell actually installs that plugin.

## Non-React pilets

The shell stays React, but a pilet can wrap another framework through a converter. The default docs approach is a pilet-local converter installed as a dev dependency, imported from `<converter>/convert`, and registered as a page or extension; the official list includes `piral-ng`, `piral-vue-3`, `piral-svelte`, `piral-solid`, `piral-preact`, and `piral-blazor`. Framework file types may need a matching bundler extension. The alternative shell-plugin converter ties every pilet to the shell's framework version and is the exception. Decide who owns the foreign framework version explicitly; the docs simultaneously recommend sharing it and say each pilet owns it.

## Verification and review

- Registration tests: pass a mock `PiletApi` into `setup`, assert `registerPage`/`registerExtension` and conditional paths, and await an async setup. Teardown tests should confirm your own listeners and timers are released.
- Component tests: render with a test DOM under Vitest with `jsdom` or `happy-dom`, assert by role and visible text rather than class names, and clean up between tests. Piral 1.13.0 exports no `createTestApi` test helper; supply a local mock or test helper for `PiletApi` instead of importing one from the docs.
- Integration: run the real emulator and pilet debug server, then exercise navigation, loading, failure, and extension composition in the shell. `pilet validate` checks the built pilet; `pilet build` checks the bundle.
- Review checklist: no cross-pilet source imports; no second router; no `window` globals; pages and extensions released on unload; no `limit` dependency; no guard treated as security; no plugin method used without checking the shell's generated types; imports inherited correctly so React is not duplicated.

## Sources

- [Pilets](https://docs.piral.io/concepts/pilets), [pilet API](https://docs.piral.io/api/standard-pilet-api), [hooks](https://docs.piral.io/api/hooks), [shared state](https://docs.piral.io/guides/shared-state), [extension slots](https://docs.piral.io/concepts/extension-slots), [routing](https://docs.piral.io/guides/routing), [dependency sharing](https://docs.piral.io/concepts/dependency-sharing), [project structure](https://docs.piral.io/getting-started/project-structure), [TypeScript](https://docs.piral.io/guides/typescript), [multi-framework](https://docs.piral.io/guides/multi-framework), [testing pilets](https://docs.piral.io/guides/testing), [creating a pilet](https://docs.piral.io/guides/creating-pilet), [pilet specification](https://docs.piral.io/specs/pilet-specification), and [configuration reference](https://docs.piral.io/reference/configuration).
- Checked artifacts: `piral-core@1.13.0` declarations and a generated `piral@1.13.0` app-shell/pilet pair on 2026-12-18/19. The scaffold uses React Router 5, `pilet.json` with `piralInstances`, and omits `limit` from extension-slot props; these observed facts supersede conflicting examples in the docs.

## Related skills

- `piral-architecture` for shell ownership, plugin boundaries, feed trust, and package selection.
- `piral-development` for scaffolding, direct project-local CLI commands, emulator build, debugging, and local validation.
- `piral-operations` for publishing, deployment, caching, rollback, performance, and security operations.
- `testing-strategy` for choosing test layers, `error-handling-and-diagnostics` for setup failures, and `code-clarity-and-types` for TypeScript quality.
