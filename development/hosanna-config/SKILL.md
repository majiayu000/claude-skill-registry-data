---
name: hosanna-config
description: Work with Hosanna app config, build info, build config, secrets, profiles, debug/developer config migration, and CI setup. Use when editing build-config files, resolving assets/meta/build-config.json, configuring hst build-config commands, handling BUILD_CONFIG_* env vars, migrating from debug-flags, or wiring native Roku and browser-emulator CI builds.
---

# Hosanna Configuration

Use this skill when working on Hosanna configuration in app repos, `hosanna-ui`, or `hosanna-tools`.

## Configuration Model

Keep these concepts separate:

- **App config**: app/theming/layout/runtime app configuration, usually `app.config*.json`. It may use local/remote app config resolution and `$extendFile`. Do not mix build secrets or developer machine settings into app config.
- **Build info**: generated build metadata. It stays generated.
- **Build config**: replacement for the old `debug-flags` concept. Source overlays live under `build-config/`; the runtime app reads the generated canonical file `assets/meta/build-config.json`.
- **Secrets**: source overlays under `secrets/`. They are local/CI-provided inputs merged into the generated build config. Never load, bundle, or commit `secrets/*.json` directly as runtime assets.

Do not revive the legacy `debug-flags*.json` file model or base64 hydration commands.

## Expected Files

Source overlays:

```text
build-config/
  base.json
  dev.json
  qa.json
  prod.json
  dev.web.json
  dev.roku.json
  profiles/
    local-debug.json      # ignored

secrets/
  dev.json                # ignored or CI-provided
  prod.json               # ignored or CI-provided
  profiles/
    studio.json           # ignored
```

Generated files:

```text
assets/meta/build-config.json        # ignored runtime copy
.build-config/resolved/*.json        # ignored internal output/manifests
```

Rules:

- `build-config/*.json` is source config and may be committed if it contains no secrets.
- `build-config/profiles/*.json` is local developer profile config and should normally be ignored.
- `secrets/**/*.json` is secret input and must be ignored or injected by CI.
- `assets/meta/build-config.json` is generated and should be ignored.
- Do not put source overlays in `.build-config/`; that directory is generated/internal.

## Merge Order

`hst build-config resolve` merges later files over earlier files:

```text
build-config/base.json
build-config/<env>.json
build-config/<env>.<platform>.json
secrets/<env>.json
build-config/profiles/<profile>.json
secrets/profiles/<profile>.json
```

Profiles are never automatic. Apply them only through `--profile <name>` or the app's explicit profile env/query setting. Reject profiles in prod unless the tool has an explicit danger flag such as `--allow-profile-in-prod`.

## Core Commands

Resolve to stdout for dynamic dev middleware:

```sh
npx hst build-config resolve --env dev --platform web --format json
```

Resolve to the canonical runtime file for packaged builds:

```sh
npx hst build-config resolve --env prod --platform roku --out assets/meta/build-config.json
```

Resolve with a local profile:

```sh
npx hst build-config resolve --env dev --platform roku --profile local-debug --out assets/meta/build-config.json
```

Explain source application:

```sh
npx hst build-config resolve --env dev --platform web --profile local-debug --explain
```

Restore ignored secret overlays from CI/local env vars:

```sh
npx hst build-config:restore-secrets
```

Do not use removed legacy commands such as `ci:restore-flags`, `ci:prepare-debug-flags`, or `ci:extract-config`.

## Secret Environment Variables

`hst build-config:restore-secrets` reads base64-encoded JSON object env vars and writes ignored secret overlay files:

```text
BUILD_CONFIG_SECRETS_<ENV>_BASE64
  -> secrets/<env>.json

BUILD_CONFIG_PROFILE_SECRETS_<PROFILE>_BASE64
  -> secrets/profiles/<profile>.json
```

Examples:

```text
BUILD_CONFIG_SECRETS_DEV_BASE64
BUILD_CONFIG_SECRETS_PROD_BASE64
BUILD_CONFIG_PROFILE_SECRETS_STUDIO_BASE64
```

Guidelines:

- The decoded payload must be a JSON object.
- Env/profile names should be safe file-name segments.
- Never print decoded secret values in logs, summaries, manifests, or PR comments.
- Source file names are okay to log; secret contents are not.
- CI should provide these env vars as masked secrets.

## Vite Dev Behavior

Vite should not require a restart after every build-config edit.

For requests to `/assets/meta/build-config.json`, Vite middleware should call:

```sh
npx hst build-config resolve --env dev --platform web --format json
```

If a profile is explicitly requested:

```sh
npx hst build-config resolve --env dev --platform web --profile local-debug --format json
```

Common env/query conventions:

- `HS_BUILD_ENV=dev`
- `HS_BUILD_PROFILE=local-debug`
- `/assets/meta/build-config.json?env=dev&profile=local-debug`

Developers should be able to edit `build-config/`, `secrets/`, or profile files, refresh the browser, and get a newly merged config without restarting Vite.

## Packaged Builds

For native Roku packages and browser-emulator bundles, resolve once before
compile/package and bundle only:

```text
assets/meta/build-config.json
```

Examples:

```sh
npx hst build-config resolve --env prod --platform web --out assets/meta/build-config.json
npx hst build-config resolve --env dev --platform roku --out assets/meta/build-config.json
```

Roku build scripts should resolve config before `hsc`, then let static asset copying include `assets/meta/build-config.json`.


## CI Pattern

Use this sequence in app CI:

```sh
npm ci
npx hst build-config:restore-secrets
npx hst build-config resolve --env "$HS_BUILD_ENV" --platform "$HS_BUILD_PLATFORM" --out assets/meta/build-config.json
npm run build-or-package-command
```

For Roku:

```sh
npx hst build-config:restore-secrets
npx hst build-config resolve --env prod --platform roku --out assets/meta/build-config.json
npx hst doctor --fix
npx hsc --project platforms/hsconfig-roku.prod.json
```

CI safety checks:

- Ensure `secrets/**/*.json` is ignored and not copied directly into packaged assets.
- Ensure `assets/meta/build-config.json` is generated during the job, not committed.
- Do not pass profiles for prod unless explicitly approved with a danger flag.
- Clean stale legacy runtime files such as `assets/meta/*debug-flags*.json` or `assets/meta/*flags*.json` during migrations.
- Prefer one `hst build-config resolve` path for native Roku builds and browser-emulator bundles. Do not duplicate merge logic in app scripts.

## Runtime APIs

New code should use build-config names:

```ts
@injectBuildConfig('remoteDebug.isEnabled')
private remoteDebugEnabled?: boolean;

const host = AppUtils.getBuildConfig<string>('remoteDebug.host');

configurationLoader.loadBuildConfig();
configurationValidator.validateBuildConfig();
```

Deprecated compatibility aliases may exist temporarily:

```ts
@injectFlag('remoteDebug.isEnabled')
AppUtils.getDebugFlag('remoteDebug.host')
configurationLoader.loadDebugFlags()
configurationValidator.validateDebugFlags()
```

When editing compiler/transpiler support, keep `@injectFlag` as a deprecated alias and add deprecation diagnostics/warnings there. Do not remove compatibility wrappers unless the user explicitly asks for a breaking cleanup.

## Remote App Config

Build config may specify remote app config location:

```json
{
  "config": {
    "baseUrl": "https://cdn.example.com/hosanna/config",
    "defaultAppConfig": "app.config.json"
  }
}
```

Code should use the build-config resolver API for remote app config targets rather than hand-building URLs:

```ts
const target = buildConfig.resolveRemoteAppConfigTarget({
  expression: launchArgs.expression,
  platform: device.platform,
  appConfig: launchArgs.appConfig
});
```

Resolution order should match local app config:

```text
1. explicit appConfig override
2. app.config.<expression>.json
3. app.config.<platform>.json
4. app.config.json
```

Remote loaders should try candidates in order until one loads.

## Review Checklist

Before saying config work is complete:

- `npx hst build-config resolve --env dev --platform web --format json` succeeds.
- A packaged target writes `assets/meta/build-config.json`.
- Native packaged targets still launch through their existing Hosanna native bootstrap and show the expected springboard or requested rig.
- The generated `$buildConfig.sources` list is expected and does not expose secret values.
- CI restores secret overlays with `hst build-config:restore-secrets`, not old debug flag hydration.
- No `secrets/**/*.json` or generated `assets/meta/build-config.json` files are staged.
- No app code still relies on env-specific runtime debug flag filenames.
- Vite dev refresh picks up config edits without restarting.
