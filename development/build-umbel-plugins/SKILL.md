---
name: build-umbel-plugins
description: >
  Builds Umbel plugins (component, compiled, mounted, pack). Use when writing Umbel plugins.
metadata:
  source: umbel
  version: 1.0.0
  portable: true
---

<!-- Generated from skills/exports.json; edit the canonical build-umbel-plugins skill. -->

# Build an Umbel plugin

Follow this sequence to create, test, validate, and enable a plugin. Do not copy manifest keys, grant lists, or error tables from memory; read the linked guide and generated reference pages.

## 1. Choose the plugin kind

Pick the smallest kind that fits ([guide overview](https://github.com/lushly-dev/afd/blob/main/endpoints/umbel/docs/guides/README.md)):

- **`component`** (default): Rust compiled to `wasm32-wasip2`, sandboxed inside the released `umbel-first-party` binary. Use unless you need store grants or network access ([component guide](https://github.com/lushly-dev/afd/blob/main/endpoints/umbel/docs/guides/component-plugins.md)).
- **`compiled`**: Trusted Rust linked into your own `umbel-<id>` host binary. Required for store grants (`content`, `documents`, `records`, `index`, `graph`, `memory`) and compiled connectors ([compiled guide](https://github.com/lushly-dev/afd/blob/main/endpoints/umbel/docs/guides/compiled-plugins.md), [connectors](https://github.com/lushly-dev/afd/blob/main/endpoints/umbel/docs/guides/connectors.md)).
- **`mounted`**: Wraps an existing stdio or HTTP MCP server ([mounted guide](https://github.com/lushly-dev/afd/blob/main/endpoints/umbel/docs/guides/mounted-servers.md)).
- **`pack`**: Ships packs and skills with no executable code ([packs and skills](https://github.com/lushly-dev/afd/blob/main/endpoints/umbel/docs/guides/packs-and-skills.md)).

## 2. Scaffold

`plugin new` runs outside any workspace and pins dependencies to the binary's release tag (pass `umbel_path=<checkout>` only inside the AFD repository):

```sh
umbel-first-party plugin new kind=component id=<id>
```

Commit the generated `Cargo.lock` so tag-pinned builds stay reproducible.

## 3. Implement, build, and unit test

- **Component**: edit `umbel-plugin.toml` (the single on-disk manifest; `build.rs` derives the native test manifest), `src/lib.rs`, and `schemas/`. Run `cargo test` (in-memory via `umbel_sdk::testing::TestCx`), then build the component:

```sh
cargo build --release --target wasm32-wasip2 --features component
cp target/wasm32-wasip2/release/umbel_plugin_<id>.wasm <id>.wasm
```

- **Compiled**: implement `Plugin` in the root crate and link it in `host/src/main.rs`. Run `cargo test -p umbel-plugin-<id>` (`TestHost::compiled`) and `cargo build -p umbel-<id>`.
- **Mounted**: build the starter server and place it where `umbel-plugin.toml` (`command = ["bin/<id>-mcp"]`) expects it, or point `umbel-plugin.toml` at an existing MCP server:

```sh
cargo build --release
mkdir -p bin && cp target/release/<id>-mcp bin/<id>-mcp
```

- **Pack**: edit `umbel-plugin.toml`, `packs/`, and `skills/` (no build step).

## 4. Validate with `plugin check`

`plugin check` also runs outside a workspace:

- **Component / Pack**: `umbel-first-party plugin check path=<dir>`
- **Compiled**: `./target/debug/umbel-<id> plugin check path=.`
- **Mounted**: `umbel-first-party plugin check path=<dir> spawn=true`

Fix every `fail` (and `missing-output-schema` warnings) before enabling.

## 5. Enable and call

Place a component, mounted, or pack plugin at `<ws>/plugins/<id>` (or set `source = "<relative-path>"` under `[plugins.<id>]`), add `<id>` to `[plugins] enabled` in `umbel.toml`, and verify through the host binary that loads it ([quickstart](https://github.com/lushly-dev/afd/blob/main/endpoints/umbel/docs/guides/quickstart.md)):

- **Component / Mounted**: use `umbel-first-party`:

```sh
umbel-first-party --workspace <ws> workspace doctor
umbel-first-party --workspace <ws> plugin list
umbel-first-party --workspace <ws> call <id>-hello '{}'
umbel-first-party --workspace <ws> skill list
```

- **Compiled**: run the same commands with `./target/debug/umbel-<id>` (the host binary that links your plugin).
- **Pack**: packs ship no commands; verify with `workspace doctor`, `plugin list`, and `skill list` on `umbel-first-party`.

## Gotchas

- **Reserved names**: `umbel` is a reserved host domain (`plugin.id` and command domains cannot be `umbel`). The host reserves skill names `setup-umbel` and `build-umbel-plugins` (`SKILL_NAME_RESERVED`).
- **Component limits**: protocol 1 components have no store grants (`plugin check` fails them in `grants` before `boot`), no network grants, and cannot declare per-command `journal`.
- **Hosted stdio mounts**: stdio mounts are refused in `auth.mode = "oauth"` and `"gateway"` with `PLUGIN_MOUNT_UNSANDBOXED`; use HTTP mounts in hosted deployments.

## References

- [Manifest reference](https://github.com/lushly-dev/afd/blob/main/endpoints/umbel/docs/guides/reference/manifest.md)
- [Grants reference](https://github.com/lushly-dev/afd/blob/main/endpoints/umbel/docs/guides/reference/grants.md)
- [Error codes reference](https://github.com/lushly-dev/afd/blob/main/endpoints/umbel/docs/guides/reference/errors.md)
