---
name: run-ci-builds
description: >-
  Use when every Raven and Wren app should be built on this Mac without being installed or deployed, or to find which app no longer builds: "run all the ci builds", "run every bun ci command", "build everything but don't deploy", "check every app still builds", "how long does each build take", or before pushing a change to a shared library. Covers iPhone, iPad, Apple TV, Android TV, Android phones, Fire TV, both Mac apps and the web apps. To put the apps on real devices, use `build-all-apps`; for the end to end suites, `run-all-e2e`.
---

# Run every CI build

One command builds every app, one after another, every Raven app and then every Wren app, and reports on each. From the repo root:

```bash
bash .claude/skills/run-ci-builds/run.sh
```

Run it yourself in the background: a cold run takes a long time. Every build goes through Nx's cache, so a second run with nothing changed restores them all and takes a few minutes at most. It builds and nothing more: no simulator, no install, no end to end run, no deploy. A failure does not stop the rest, and it exits 1 when any build failed.

Name builds to run only those: `bash .claude/skills/run-ci-builds/run.sh raven:web ci:raven:tvos`. They still run in the order below, however they are named.

Run it with Bun 1.5.0, the version `package.json` pins: check `bun --version` first, and put no other Bun ahead of it on `PATH`.

## The builds, in order

| App                    | Name                    | Needs                                                           |
| ---------------------- | ----------------------- | --------------------------------------------------------------- |
| Raven web, maester.tv  | `raven:web`             |                                                                 |
| Raven for Mac          | `ci:raven:mac`          | Xcode with its Metal Toolchain, cmake, ninja, meson and pkgconf |
| Raven for Fire TV      | `ci:raven:fire-tv`      | Amazon's Vega SDK in `~/vega`                                   |
| Raven, iPhone and iPad | `ci:raven:ios`          | Xcode, CocoaPods                                                |
| Raven, Apple TV        | `ci:raven:tvos`         | Xcode, CocoaPods                                                |
| Raven, Android TV      | `ci:raven:android-tv`   | Android Studio and its SDK                                      |
| Raven, Android phone   | `ci:raven:android`      | Android Studio and its SDK                                      |
| Wren web, Sparrow web  | `wren:web`              |                                                                 |
| Wren for Mac           | `ci:wren:mac`           | Xcode                                                           |
| Wren, iPhone and iPad  | `ci:wren:ios`           | Xcode, CocoaPods                                                |
| Wren, Android phone    | `ci:wren:android`       | Android Studio and its SDK                                      |
| Wren, Apple TV         | `ci:wren:tv:tvos`       | Xcode, CocoaPods                                                |
| Wren, Android TV       | `ci:wren:tv:android-tv` | Android Studio and its SDK                                      |

The `ci:*` names are root scripts, and the script adds the word `build` to a device's. `raven:web` and `wren:web` are the script's own names: `bun ci:web` builds every site at once, so it cannot be split between Raven and Wren.

An iPad runs the iPhone's build, so it has none of its own. Raven for Windows builds only on Windows.

## Report

When it finishes, give the user one row for every build that ran, in this shape, from the table the script prints:

| App               | Built                                 | Time    | Nx cache |
| ----------------- | ------------------------------------- | ------- | -------- |
| Raven, Apple TV   | Yes                                   | 12m 40s | Miss     |
| Raven for Fire TV | **No**: the Vega SDK is not installed | 1m 05s  | Miss     |

- **Built** is Yes only for a row the script marks `built`. For `FAILED`, read that build's log and give the cause in a few words.
- **Nx cache** is the script's `Cache` column: Hit when Nx restored the build, Miss when it built it. A Hit's time is how long the restore took, not the build, so say so when any row is a Hit.
- Under the table: how many built, how many were hits, the total time, and the log path of each failure.

## Rules the script keeps

- **The word `build` stays on a device's command.** `bun ci:raven:ios` alone goes on to boot a simulator, install the app and run its end to end suite.
- **Raven first, then Wren.** No Wren app builds until every Raven app has been tried, even when one fails.
- **One build at a time.** Raven's phone and TV builds write the same `ios/` and `android/` folders. Start no other app build in this checkout meanwhile.
- **The libraries are built first.** A device's `build` step does not build them, so on a fresh checkout it fails without `bun ci:app install` and `bun ci:app libraries`, which the script runs.
- **Android is built for CI's emulator.** The script sets `ORG_GRADLE_PROJECT_reactNativeArchitectures=x86_64`, so CI restores these APKs. This Mac's emulator needs `arm64-v8a`, which `bun ci:raven:android` and the rest build when run on their own.
- **The video engine is built first.** Raven for Mac's key holds the engine's files, so the script builds or restores `@raven/mpv:build:native` before it (about 7 minutes cold). An engine copied from elsewhere packs, but CI then makes the app again.
- **Never pass `--skip-nx-cache`.** A miss after no change means an input moved: an environment variable such as `APP_VARIANT`, an Xcode update, or a changed source.

## When one fails for want of a tool

| Message                                                  | Fix                                                                                                                       |
| -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| `Raven packages the video engine, and these are missing` | Read `engine.log`. Without the build tools, take `libs/raven/mpv/resources/darwin-arm64` from CI as `build-all-apps` does |
| `Vega CLI was not found`                                 | Install the SDK version in `apps/raven/vega/device/vega-sdk-requirements.json`, as `.github/actions/raven-vega-app` does  |
