---
name: piral-development
description: "Use when creating, running, building, or validating a Piral app shell or pilet with the project-local piral-cli via npx, covering prerequisites, scaffold commands, direct CLI invocation, debug servers, emulator artifacts, build targets, and version-specific command differences."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Piral Development

This skill owns the local Piral workflow. `piral-cli@1.13.0` exposes the `piral` and `pilet` commands and requires Node.js 22 or newer. The commands here were checked against the published 1.13.0 CLI help/source and real generated projects on 2026-12-18/19. Piral's CLI documentation lags the implementation in several places, so always let the installed version's help, exit code, and output settle command details.

## Running the local CLI

Run these from the root of the current Piral app shell or pilet project after `npm install`. Generated projects list `piral-cli@1.13.0` as a local devDependency, so `npx --no-install piral ...` and `npx --no-install pilet ...` find the project's own executables without a global install. `--no-install` makes a missing local CLI fail immediately instead of downloading another package.

```text
npx --no-install piral --version
npx --no-install pilet --version
npx --no-install piral debug
npx --no-install piral build --type emulator
npx --no-install pilet debug
npx --no-install pilet build
npx --no-install pilet validate
```

Run `npm ls piral-cli --depth=0` if a command is missing or the version is unexpected. Fix that in the current project's dependencies and run `npm install`; in a monorepo, check where `piral-cli` is actually installed. For Yarn Plug'n'Play without `node_modules`, use the project's package-manager runner instead of `npx`.

## Requirements and scaffolding

Prerequisites: Node.js 22+ and npm 10+ as documented, with `piral-cli@1.13.0` installed locally in the project. Pinning the CLI and Piral packages to the same version makes docs, generated declarations, and runtime agree. Do not use Node 20 with 1.13.0 just because one deployment page shows it.

Create an app shell from the directory that should contain it:

```text
npm init piral-instance@1.13.0 -- --target my-app-shell --bundler vite --defaults
cd my-app-shell
npm install
```

`vite` is verified here with the current default React 18 template. The docs' `--bundler webpack5` example is another option when that bundler plugin is available. Pass a bundler explicitly: the initializer's actual default is no bundler even though older docs say webpack5. Running scaffolding without one creates a project that needs a bundler plugin before it can build. With `--defaults` and no bundler, fix the choice before blaming the build.

The generated shell has `piral.json`, `src/index.tsx`, local scripts (`npm start` runs `piral debug`, `npm run build` runs `piral build`), and `importmap.inherit` for the Piral packages. The current scaffold uses React 18 and React Router 5. Read the generated files before changing router examples or installing a second router.

Build the emulator package that a pilet needs:

```text
npx --no-install piral build --type emulator
```

This writes the emulator package `dist/emulator/<shell-name>-<version>.tgz` and the generated declaration `dist/index.d.ts`. The static emulator debug site is a separate target, `--type emulator-website`; do not expect an unpacked site after `--type emulator`. From the directory that contains the shell project (for the commands above, return with `cd ..`), create a pilet from that tarball or a published shell:

```text
npm init pilet@1.13.0 -- --source ./my-app-shell/dist/emulator/my-app-shell-1.0.0.tgz --target my-pilet --bundler vite --defaults
cd my-pilet
npm install
npx --no-install pilet debug
```

For a published shell, pass its package name to `--source`. In a generated 1.13.0 pilet, `pilet.json` selects the shell instance; `package.json` lists the emulator under `devDependencies`, and `importmap.inherit` names the shell so React and the router come from the shell. Keep those generated relationships intact.

## Local development loop

1. Confirm the local CLI with `npx --no-install piral --version` (or `pilet --version` in a pilet) and `npm ls piral-cli --depth=0` before a build claim, then start the debug server. `piral debug` and `pilet debug` are long-running; open the URL printed in the terminal. The CLI defaults to port `1234` in 1.13.0; use `--port` and `--strict-port` when the port matters.
2. `pilet debug` uses the installed shell emulator plus local pilet injection and API/type generation. Treat the emulator as a development convenience, not production evidence: production runs the built shell and feed-selected bundles.
3. By default the Piral CLI enables a local beacon (default port `65230`) so debug servers can coordinate. `--no-beacon` disables it. The docs disagree about `.piralrc` as JSON versus INI; verify against `--help` and the generated project before configuring it by hand.
4. After a shell API change or emulator rebuild, refresh the pilet's emulator dependency and regenerate declarations. `pilet upgrade` targets an instance published as a package (no version argument means latest, so pin explicitly for reproducibility); for a local emulator tarball, update the tarball dependency and reinstall, or rerun the scaffolder after checking its overwrite options. Without that, the pilet's generated `PiletApi` types are stale.
5. Before handoff, run `pilet build` then `pilet validate` in each affected pilet, and `piral build` in the shell. For a dev/build command failure, read the first real error rather than the final npm stack trace.

Useful high-level commands verified for 1.13.0:

| Command | What to know |
| --- | --- |
| `piral build [--type ...]` | Output target defaults to `./dist`. `--type` accepts `all`, `release`, `emulator`, `emulator-package`, `emulator-sources`, or `emulator-website`; default is `all`. `--target` is a directory. |
| `piral debug [--port N] [--feed URL]` | Starts the shell debug server. `--feed` points at a live feed; `--open` opens a browser; `--hmr` controls hot reload. |
| `pilet build [--schema ...]` | Output target defaults to the file `./dist/index.js` (not a directory). `--schema` includes `v0`, `v1`, `v2`, `v3`, `mf`, and `none`. `--target` is a file path. |
| `pilet validate` | Validates the current pilet after it is built; exit 0 means no errors, but warnings can still be printed without changing the exit code. Read the output as well as the status, then inspect the app in the emulator for behavior. |
| `pilet upgrade [version]` | Upgrades a pilet to another version of its used Piral instance package; with no version it takes latest, so pin explicitly for reproducible projects. It is not the refresh step for a local file tarball. |
| `pilet publish --help` | Use the installed help for feed upload flags. In 1.13.0 the CLI has `--url`, `--api-key`, `--from local|remote|npm`, `--mode none|basic|bearer|digest`, and `--schema`, but **not** the `--registry` flag shown in older docs. `piral publish` has no `--registry` flag either. |

Typical shell release build:

```text
npx --no-install piral build --type release
```

The release output is static files under the build target. You can also build `--type emulator` artifacts from the same shell; do not ship the emulator folder or its local dev feed as the production shell. Production hosting, feed behavior, cache policy, and rollback belong to `piral-operations`.

## Version-specific cautions

- Do not copy old CLI flags from the documentation without checking: `piral publish --registry` and `pilet publish --registry` are not accepted in 1.13.0; publish registry support is different from having that flag. Use `npx --no-install piral --help` or `npx --no-install pilet --help` from the installed version.
- The scaffolders' real default bundler is none, not webpack5. Use `--bundler vite` (verified) or another installed bundler plugin.
- App shell and pilet build targets differ: shell target is a directory; pilet target is a file. Do not pass the same `--target` shape blindly to both.
- Package scripts may use `npm start` / `npm run build`; these call the same local CLI. Use `npx --no-install piral ...` or `npx --no-install pilet ...` when you want an explicit command with no global lookup and no download fallback.
- `npx --no-install` resolves the executables from the project's local `piral-cli` install. If a command is missing after upgrading, run `npm install`; do not reach for a global CLI to hide a broken local install.

## Verification

- Before any build claim, `npm ls piral-cli --depth=0` and `npx --no-install piral --version` (for a shell) or `npx --no-install pilet --version` (for a pilet) must succeed.
- A fresh shell is proven by a passing `piral build --type emulator`; a fresh pilet by `pilet build` and `pilet validate` in that order.
- For a changed pilet, run registration/component tests and at least one real emulator path through the changed page. A build or validate pass proves bundling/metadata, not visual correctness or authorization.
- `pilet build` and `pilet validate` must be run after package or schema changes; never rely on an old `dist/index.js`.

## Sources and provenance

Piral is an MIT-licensed open-source project by smapiot: [github.com/smapiot/piral](https://github.com/smapiot/piral), [docs.piral.io](https://docs.piral.io/getting-started/introduction). This skill is original guidance; it does not copy or redistribute Piral source. Its commands invoke the locally installed `piral-cli` through `npx`. Checked references: [quick start](https://docs.piral.io/getting-started/quick-start), [creating a pilet](https://docs.piral.io/guides/creating-pilet), [emulator](https://docs.piral.io/concepts/emulator), [debug pilet](https://docs.piral.io/commands/debug-pilet), [build pilet](https://docs.piral.io/commands/build-pilet), [validate pilet](https://docs.piral.io/commands/validate-pilet), [CLI reference](https://docs.piral.io/reference/cli), and the published [piral-cli@1.13.0](https://www.npmjs.com/package/piral-cli/v/1.13.0) help/source.

## Related skills

- `piral-architecture` for fitting Piral to the product and designing the shell contract.
- `piral-pilets` for pilet source code, API usage, types, and tests.
- `piral-operations` for deployment, feed integration, authentication, caching, and rollback.
- `testing-strategy` and `delivery-and-review-workflow` when a change needs verification or a reviewable delivery.
