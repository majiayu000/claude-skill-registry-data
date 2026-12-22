---
name: piral-architecture
description: "Use when deciding whether to adopt Piral or designing the app-shell, shared-dependency, and cross-pilet contracts of a Piral microfrontend, covering runtime architecture, route ownership, extension points, plugins, feeds, and trust boundaries."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Piral Architecture

Piral is a microfrontend framework with three parts: a stable React **app shell**, independently deployed **pilets** that call `setup(api)` to contribute pages and UI, and a **feed service** that tells the shell which pilets to load. It fits a product with several independently released UI areas or teams; it is unnecessary for a single small app that one team releases together. This skill owns the architecture and ownership decisions. Implementation details, commands, and production operations live in the related Piral skills.

The guidance targets Piral 1.13.0, published on 2026-12-03, and the official documentation snapshot from the same date. The published 1.13.0 packages and generated scaffolds were checked on 2026-12-18/19. Several documentation examples are older or disagree with the published types and CLI; where they differ, follow the installed package's TypeScript declarations, generated files, and CLI help.

## Parts, owners, and boundaries

| Part | Owns | Must not own |
| --- | --- | --- |
| App shell | The stable React frame, layout, the single router, session bootstrap, shared libraries, shell plugins, extension-slot registry, and the request for pilets. | Feature screens, a hard-coded list of pilets, or business routes that belong to one feature team. |
| Pilet | Feature pages and components, feature state, and contributions registered through `api` in `setup(api)`. | Another pilet's internals, a second application router, globals on `window`, or the promise that its route guard provides security. |
| Feed service | The pilet metadata and bundle locations returned for the current user and request. | Authorization of business APIs, or the claim that hiding a bundle makes its public URL secret. |

The shell and pilets are separate deployment units, not separate security domains. The server must authorize data APIs and serve a per-user feed. Session, cookie, CSRF, and delivery controls are owned by `piral-operations`; a route guard only hides UI and improves navigation, so it is not access control.

## Runtime flow

1. The browser loads the shell and requests pilets through `requestPilets()`.
2. The shell fetches the returned bundles and calls each pilet's `setup(api)`.
3. Registered pages serve the active route; extensions render where the shell or another pilet provides an `ExtensionSlot`.
4. A pilet may register a `teardown(api)` for resources the shell cannot track, such as sockets, timers, or its own listeners.

Non-lazy pilets are fetched and set up before their content renders, so the number and size of startup pilets directly affect startup. Use feed filtering, lazy loading, or deferred pilets for work that is not needed for the first screen.

The packages are layered:

| Package | Contains | Use when |
| --- | --- | --- |
| `piral-base` | Framework-agnostic loader, feed handling, and runtime primitives, with no React. | Building a non-React runtime; normal React products do not import it directly. |
| `piral-core` | The React shell, routing adapters, core components, hooks, extension mechanism, and core pilet API. | A tailored product shell that chooses its own plugins. |
| `piral` | Re-exports `piral-base` and `piral-core`, plus `piral-ext`, which provides six standard plugins: dashboard, feeds, menu, modals, notifications, and translation. | The batteries-included shell that most products start with. |

Forms, search, authentication/OIDC, Redux, and tracking are separate plugins, not part of those six. Install only the plugins whose pilet APIs the product needs.

## Shell setup

The current `piral` scaffold renders an instance like this:

```tsx
import { createInstance, createStandardApi, Piral } from 'piral';
import type { PiralPlugin } from 'piral';
import { createRoot } from 'react-dom/client';
import { layout, errors } from './layout';

const instance = createInstance({
  state: {
    components: layout,
    errorComponents: errors,
  },
  plugins: [...createStandardApi()],
  requestPilets: () =>
    fetch('/api/v1/pilets', { credentials: 'include' })
      .then((response) => {
        if (!response.ok) throw new Error(`Pilet feed returned ${response.status}`);
        return response.json();
      })
      .then((body) => body.items),
});

createRoot(document.querySelector('#app')).render(<Piral instance={instance} />);
```

- `createInstance(config?)` returns a `PiralInstance` event emitter, not a React component. Render it with the exported `<Piral instance={instance} />`.
- `state.components` supplies the shell's slots, normally `Layout`, `Router`, `RouteSwitch`, and `LoadingIndicator`. `errorComponents` handles `not_found`, `unknown`, `loading`, and `page`. This `state` is configuration, not a runtime store.
- `requestPilets()` resolves to the pilet metadata array. It is the place to handle session, feed errors, and optional feed-based selection; do not silently render an empty product when the feed fails.
- Core shell hooks include `useGlobalState`, `useAction`/`useActions`, `usePiletApi`, `useSharedData`, `useMedia`, `useSetter`, and `useGlobalStateContext`. They are shell-only. In 1.13.0 there is no `createPiralPlugin`, `useExtensions`, or `usePilet` export, even though some documentation pages show them.

## Plugins and extension points

A plugin is installed in the **shell configuration**, not inside a pilet. It extends the API that every pilet receives. A plain typed factory is enough:

```tsx
const analyticsPlugin: PiralPlugin = (context) => (_api) => ({
  track(event: string, data?: Record<string, unknown>) {
    // send with the shell's authenticated client
  },
});

const instance = createInstance({
  plugins: [...createStandardApi(), analyticsPlugin],
});
```

- A plugin receives the shell context and returns either API methods or a per-pilet factory. Use `context.readState(selector)` and `context.dispatch(update)` for shell state. Do not call the removed `createPiralPlugin` helper.
- Extend pilet-facing types by augmenting `PiletCustomApi` in the `piral-core/lib/types/custom` module, and extend event or slot names through the corresponding `PiralCustom*` interfaces. The product's generated `PiletApi` declaration is the contract every pilet compiles against.
- Method names added by a plugin exist only when that shell installs the plugin. For example, `registerMenu` comes from the menu plugin and `showNotification` from the notifications plugin; they are not core API.

Extension slots are the UI composition contract. The slot owner writes:

```tsx
<ExtensionSlot name="order-summary-footer" params={{ orderId }} />
```

and a pilet writes `api.registerExtension('order-summary-footer', OrderActions)`. Contributions render in the order their `api.registerExtension` calls run. Pilet `setup` calls start in feed/load order, but setup work can be asynchronous and finish out of order, so registration order is not guaranteed feed order; the slot's `order` callback controls final display order. A slot's `name` and `params` shape are public API; changing them breaks contributors. `render` wraps the rendered nodes, `empty` supplies a fallback. The undocumented-looking `limit` prop shown in the docs is not implemented in 1.13.0 and must not be relied on.

## Routing

The shell owns exactly one router. Pilets register routes such as `/orders/:id` with `api.registerPage`, then use the router package version supplied by the shell. They must not mount another `BrowserRouter` or import features from a sibling pilet.

The routing guide currently describes React Router v6, but the actual `piral@1.13.0` manifest and the generated 1.13.0 scaffold use `react-router-dom` 5. Check the installed pilet/shell `package.json` before choosing hooks: v5 code uses `Link`, `useParams`, and `useHistory`; v6+ code uses `useNavigate` and the v6 route model. Do not mix examples from the two versions. Conditional redirects are navigation UX; server authorization and feed selection enforce access.

## Sharing data and code

| Need | Use | Key limit |
| --- | --- | --- |
| A signal or analytics event | `api.emit(type, payload)` and `api.on(type, handler)` | Fire-and-forget and not replayed to pilets loaded later. |
| A small value many pilets read | `api.setData(key, value)` / `api.getData(key)` | First writer owns the key. Later writers get `false`; writing `null` releases it. |
| A shared service or library instance | The shell's import map and pilet `importmap.inherit` | Shared modules have one runtime instance; there are no cross-pilet source imports. |
| UI from several independently deployed pilets | An extension slot | Slot names and parameter shapes are contracts. |
| Complex reactive cross-pilet state | A shell plugin | Events and shared data are not a general state store. |
| State that must survive reload | URL parameters or browser storage | Piral shared data and events are in memory only. |

For dependency sharing, put React, ReactDOM, the router, the design system, and other singletons in the shell's `importmap.imports`. A pilet declares `importmap.inherit: ["<shell-package>"]` and lists only its own side-bundled libraries under `importmap.imports`. Shell entries are pure externals; pilet entries can register a side-bundle. Resolution prefers shell externals and then the first registered shared instance, so do not assume two versions of a singleton can coexist safely. A missing `inherit` risks a second React and broken hooks.

For session and authorization, the recommended default is a same-origin backend-for-frontend session as detailed in `piral-operations`. Architecturally, keep credentials in the shell-owned trusted layer and expose only narrow authenticated fetch or operation methods through a shell plugin; never give pilets a raw token getter. Feed selection and API authorization are server responsibilities; the specific controls for cookie auth, CSRF, and publish credentials belong to `piral-operations`.

## Fit, migration, and limits

- Start with a thin shell: frame, router, session, shared dependencies, and only genuinely universal plugins. Keep feature navigation, business state, and feature UI in pilets.
- A strangler migration can wrap an existing React area as one pilet with `registerPage`, remove its outer router, and extract features incrementally. The migration guide's timeframe table is planning advice, not a measured promise.
- Server-side rendering is not first-class in Piral 1.13. The documented approach pre-renders only a static shell skeleton and loads pilet content on the client; do not promise SEO-complete SSR or island rendering.
- Module Federation is a complementary transport, not a replacement for the feed and pilet contracts. Keep the shell's typed API and feed responsibilities even when a remote is loaded through `mf`.
- Feed filtering reduces which bundles a user is offered, but a URL on a public CDN is not an access control. Protect data APIs on the server; the delivery options for confidential code are in `piral-operations`.

## Sources

- Official documentation: [architecture](https://docs.piral.io/concepts/architecture), [app shell](https://docs.piral.io/concepts/app-shell), [project structure](https://docs.piral.io/getting-started/project-structure), [piral packages](https://docs.piral.io/reference/piral-packages), [plugins](https://docs.piral.io/reference/plugins), [pilet API](https://docs.piral.io/api/standard-pilet-api), [create instance](https://docs.piral.io/api/create-instance), [hooks](https://docs.piral.io/api/hooks), [extension slots](https://docs.piral.io/concepts/extension-slots), [routing](https://docs.piral.io/guides/routing), [shared state](https://docs.piral.io/guides/shared-state), [dependency sharing](https://docs.piral.io/concepts/dependency-sharing), [authentication](https://docs.piral.io/guides/authentication), [migration](https://docs.piral.io/advanced/migration), [SSR](https://docs.piral.io/advanced/ssr), and [Module Federation](https://docs.piral.io/advanced/module-federation).
- Published packages: [piral@1.13.0](https://www.npmjs.com/package/piral/v/1.13.0), [piral-core@1.13.0](https://www.npmjs.com/package/piral-core/v/1.13.0), [piral-base@1.13.0](https://www.npmjs.com/package/piral-base/v/1.13.0).
- The 1.13.0 scaffold and package declarations were checked directly on 2026-12-18/19; documented stale symbols and the React Router version mismatch are recorded in the sources above rather than repeated as rules.

## Related skills

- `piral-pilets` for implementing the pilet side of these contracts.
- `piral-development` for project-local CLI commands, scaffolding, building, validation, and local debugging.
- `piral-operations` for feeds, deployment, caching, authentication operations, rollback, performance, and SSR limits.
- `code-clarity-and-types` for TypeScript design; `testing-strategy` for verification choices; `delivery-and-review-workflow` for a repository change.
