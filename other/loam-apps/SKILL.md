---
name: loam-apps
description: >
  Repo Loam apps and plugins: native, frame view, mounted, document types,
  surfaces, compositions, test kit and .loam-plugin bundles. Use when authoring
  a Loam app or plugin in code; for builder worker apps, use loam-sdk.
---

# Loam apps and plugins

Authoring repository-based Loam apps, document types, and desktop `.loam-plugin` bundles. For in-shell builder drafts and v5 worker views, use `loam-sdk` (and `loam-builder` for the builder loop); for Violet tokens and components, use `loam-design`.

## Start with the CLI and the console

Start every app on the shell's console as its first UI (omit custom views until one earns its place), then check, pack, and deploy:

```sh
loam app new <id> --kind native|view|mounted [--runtime frame|worker] [--document-type none|native|kit-text|kit-table] [--dir <dir>] [--dep-spec <spec>]
loam app check [<dir>]
loam app pack [<dir>] --out dist/package
loam deployment check <loam.deployment.toml> [--discover]
loam deployment write --config <file> --dist <dir> --out <dir> [--host static|hosted|desktop]
```

- All scaffolds emit `manifest_version = 5`, `protocol = 1`, `afd_contract = "1.0"`.
- Flag guards (`CLI_USAGE` before writing any file): `--runtime` requires `--kind view`; `--document-type native` requires `--kind native`; `kit-text` and `kit-table` are refused for `--kind mounted`.
- While `@lushly-dev/loam-*` packages remain `private: true` (quarantined), `--dep-spec` defaults to `workspace:*` inside the monorepo and accepts `link:<abs-path-to-loam-packages>/{unit}` outside it.

## App kinds

- **Native (`kind = "native"`):** ES module exporting `defineApp({ sdk: 1, handlers, activate?, deactivate? })` from `@lushly-dev/loam-sdk`. Never touch the DOM or define custom elements in the global registry at module top level (`APP_GLOBAL_ELEMENT`); register elements inside `activate(context)` via `context.registry` (scoped custom element registries floor: Chromium 146, Firefox 159, Safari 26). Style surfaces with Violet tokens only (`loam-design`, `lint:tokens`).
- **Frame view (`kind = "view"`, default `runtime = "frame"`):** `@lushly-dev/loam-sdk/view` single-file HTML entries (`dist/handlers.html`, `dist/main.html`) built with `vite build --mode main && vite build --mode handlers`, isolated on `sandbox_origin`. Use `runtime = "worker"` (`loam-sdk`) whenever the app author is not the deployer.
- **Mounted server (`kind = "mounted"`):** `[mount]` with `prefix` and `transport = "http"`, explicit `exposure`, untrusted content labels (`per-part` or `whole`), held confirmations with read-only previews (`preview.optional` for omitted keys), MCP Tasks, and optional mounted `ui://` views.

## Document types, surfaces, grants and compositions

Do not copy manifest tables into code or docs; read the live sources and validate with `loam app check`:

- **Catalogs:** [catalogs.ts](../../../endpoints/loam/packages/manifest/src/catalogs.ts) defines `SURFACE_CATALOG_V1`, `GRANT_CATALOG_V1`, and `COMPOSITIONS_V1` (`console` and `list-detail` are served).
- **Schema:** [app-manifest.v5.json](../../../endpoints/loam/packages/manifest/schemas/app-manifest.v5.json) defines every admitted manifest key.
- **Kit document types (v5, any non-mounted kind):** declare `[[ui.documents]]` with `editor = { kit = "text" | "table" }` (plus flat `row_schema` for `table`) and the `documents` grant; the shell owns storage and `document-content-get` / `document-content-set`.
- **Custom document types (`native` or `view`):** declare `documents` and `store` grants, `content_version`, `binding` (`model = "command"`, `conflict = "last-writer-wins"`), `content_schema`, `templates`, and `instance_commands`.
- **Automations and events:** declare triggers under `[[ui.automations.triggers]]` with the `events` grant, emit with `ctx.events.publish` inside mutations only, and track cursors with `event-ack` / `event-list`.

## Testing with `@lushly-dev/loam-testing`

- Import `@lushly-dev/loam-testing` **before** importing the app module so its global registry watch fails closed on top-level custom element definitions (`APP_GLOBAL_ELEMENT`).
- Boot a headless kernel with `createAppTestKernel`:
  - Pass `{ manifest, definition }` for `native` and `view/frame`, or `{ manifest, workerHandlers }` for `view/worker` (runs handlers in process).
  - Pass `grants` (subset check), `config`, `scope: { project }`, or `agents: 'ask'` (default `'act'`) to test narrowed permissions and confirmation flows.
  - Call `await replay()` after running commands to prove determinism: use `ctx.now()` and `ctx.random()`, never `Date.now()` or `Math.random()`.
  - Mounted manifests are refused with `MOUNT_TRANSPORT_UNAVAILABLE`; verify them with `loam app check` and `loam app pack`.
- Grade command discoverability against `tests/affordance.json` with `gradeAffordance`.

## Desktop plugins and agent packs

- Plugins live in `endpoints/loam/plugins/<name>/` and obey the one-way boundary (`pnpm check:boundaries`): plugins may import Loam's SDK and test kit, while Loam core never imports any plugin.
- Wrap one or more packed apps (and an optional `[engine]` HTTP service with `/health?nonce=` `X-Loam-Proof` and non-interactive `pair` / `unpair`) in `loam-plugin.toml`, then verify and bundle:

```sh
loam plugin check [<dir|name.loam-plugin>]
loam plugin pack [<dir>] --out <name>.loam-plugin
loam pack check [<dir>]
loam copilot key set <provider> [--config <loam.deployment.toml>]
```

- Install `.loam-plugin` bundles into managed desktop profiles via `loam-desktop plugin install` (not hand-edited deployment files).

## Guides and further reading

- [Loam guides index](../../../endpoints/loam/docs/guides/README.md) (`endpoints/loam/docs/guides/README.md`)
- [Repository app quickstart](../../../endpoints/loam/docs/guides/quickstart-app.md) and [App kinds](../../../endpoints/loam/docs/guides/app-kinds.md)
- [Surfaces and compositions](../../../endpoints/loam/docs/guides/surfaces-and-compositions.md), [Documents and automations](../../../endpoints/loam/docs/guides/documents-and-automations.md), [Testing and affordance](../../../endpoints/loam/docs/guides/testing-and-affordance.md), and [Plugins and desktop](../../../endpoints/loam/docs/guides/plugins-and-desktop.md)
- [Deployment guide](../../../endpoints/loam/docs/guides/deploy.md) and [Desktop store guide](../../../endpoints/loam/docs/guides/desktop-store.md)
- [Generated references](../../../endpoints/loam/docs/guides/reference/manifest.md) (`surfaces.md`, `grants.md`, `manifest.md`, `kit.md`)
- [Loam README](../../../endpoints/loam/README.md) (`endpoints/loam/README.md`)
