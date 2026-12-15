---
name: run-ios-e2e
description: >-
  Use when running the iPhone and iPad end to end suites locally on a Mac, Raven's and Wren's: the `🎬 Build Raven iPhone`, `🎬 E2E Raven iPhone`, `🎬 E2E Raven iPad`, `🎵 Build Wren iPhone`, `🎵 E2E Wren iPhone` and `🎵 E2E Wren iPad` CI jobs, or `app:e2e`: "run the iOS e2e", "run the iPhone and iPad e2e", "run the Wren iPhone e2e", "run the app e2e on the simulator", "reproduce the iPhone build and E2E jobs", "the iPad check failed, run it here", "run ci:raven:ios", "run ci:wren:ios". Covers the one command that runs all four suites, each suite's own command, what they install, their Nx caching, and what appears on screen. Not the Apple TV suites (`run-tvos-e2e`).
---

# Run the iPhone and iPad end to end suites locally

Four suites, on macOS with Apple silicon, each the local twin of a job in `.github/workflows/e2e-tests.yml`:

| #   | Suite           | Root script     | CI job                | Simulator     | Flows                                     |
| --- | --------------- | --------------- | --------------------- | ------------- | ----------------------------------------- |
| 6   | Raven on iPhone | `ci:raven:ios`  | `🎬 E2E Raven iPhone` | `raven-phone` | `apps/raven/app/e2e`, but the `dpad` ones |
| 7   | Raven on iPad   | `ci:raven:ipad` | `🎬 E2E Raven iPad`   | `raven-pad`   | the same flows, through the side menu     |
| 8   | Wren on iPhone  | `ci:wren:ios`   | `🎵 E2E Wren iPhone`  | `wren-phone`  | `apps/wren/wren-app/e2e`                  |
| 9   | Wren on iPad    | `ci:wren:ipad`  | `🎵 E2E Wren iPad`    | `wren-pad`    | the same flows                            |

The numbers are the suites' in `bun run e2e` (`run-all-e2e`). One command runs all four, in that order, from the repo root:

```bash
bun run e2e --only 6,7,8,9
```

It is `scripts/run_all_e2e.sh`. Run it yourself in the background (up to an hour cold, since Raven and Wren each have a Release build) and report each suite as it finishes. It runs past Nx's cache, so every flow really runs; keeps going after a failure; tries a failed suite once more and calls a pass then **flaky**; writes each suite's output to a log of its own; and ends with a table of results, minutes and log paths. `--cached` lets Nx restore a suite that already passed with the same inputs, and `--no-retry` makes a failure final. Before starting, tell the user what will appear on screen (below).

Each iPad suite reuses its iPhone suite's build (one build runs on both), so run the iPhone one first, or alone, when a build is cold.

## One suite alone

Each root script runs its whole job, and takes Nx's arguments for the flows:

```bash
bun run ci:raven:ios                       # Raven on iPhone
bun run ci:raven:ipad                      # Raven on iPad
bun run ci:wren:ios                          # Wren on iPhone
bun run ci:wren:ipad                     # Wren on iPad
bun run ci:wren:ios -- --skip-nx-cache       # the flows for real, even on a cached pass
```

## What Raven's suites do

`scripts/ci_raven_ios.sh` and `scripts/ci_raven_ipad.sh`, over `scripts/local_ci_ios.sh`. Each step is a root script of its own, so one can run alone, with the job's environment:

| Step                     | Command                                                     | What runs                                                                                                                                                                                                  | Nx cached    |
| ------------------------ | ----------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| Tools                    | `bun run ci:raven:ios:tools`                                | Installs what is missing with Homebrew: `ffmpeg`, `jq`, `cocoapods`, `ccache`, Maestro; checks for Node 22.18 or newer. Downloads the iOS simulator runtime matching Xcode's SDK when there is none (8 GB) | no           |
| Install                  | `bun run ci:app:install`                                    | `bun install --frozen-lockfile`                                                                                                                                                                            | no           |
| Build the libraries      | `bun run ci:app:libraries`                                  | `nx run-many -t build -p @raven/core @raven/ui @raven/audio @raven/keys @raven/native @raven/wren @raven/wren-native @shared/server`, once, so the server and the build do not both rebuild them           | yes          |
| Start the fixture server | `bun run ci:app:fixture`                                    | `@raven/server:serve:fixture` on `:8490` (the whole job runs it in the background), unless something already listens there                                                                                 | no, a server |
| Boot the simulator       | `bun run ci:raven:ios:simulator`, `ci:raven:ipad:simulator` | Reuses `raven-phone` or `raven-pad` on the SDK's runtime, or makes it (CI's iPhone 16 or iPad A16, else the runtime's newest)                                                                              | no           |
| Build                    | `bun run ci:raven:ios:build`                                | `@raven/app:build:ios`, which runs `prebuild:ios` (`expo prebuild`, `pod install`) and then `xcodebuild`'s Release build; the iPad job uses this one too                                                   | yes          |
| Check the pods           | `bun run ci:raven:ios:pods`                                 | `cmp Podfile.lock Pods/Manifest.lock`, since `expo prebuild` exits 0 when `pod install` fails                                                                                                              | no, instant  |
| Install the build        | `bun run ci:raven:ios:install`, `ci:raven:ipad:install`     | `xcrun simctl install` of `Raven.app`                                                                                                                                                                      | no, instant  |
| Wait for the fixture     | `bun run ci:app:fixture:wait`                               | Waits up to three minutes for the server to listen, which it does only once it is ready                                                                                                                    | no           |
| App end to end           | `bun run ci:raven:ios:e2e`, `ci:raven:ipad:e2e`             | `@raven/app:e2e` or `@raven/app:e2e:ipad`, on that simulator by its id                                                                                                                                     | yes          |

Run on its own, a step finds what it needs (the runtime, the simulator) rather than reading an earlier step's variables; the fixture server then runs in the foreground, so start it in a terminal of its own. `bun run app:build:ios` and `bun run app:e2e` run the same targets without the job's environment, so they build and test the production variant.

The build stays at `apps/raven/app/build/ios/Build/Products/Release-iphonesimulator/Raven.app`; CI's zip and upload steps are left out.

## What Wren's suites do

`scripts/ci_wren_ios.sh` and `scripts/ci_wren_ipad.sh`, over `scripts/local_ci_wren.sh`, run top to bottom with no step scripts of their own: the same tools, install, libraries and fixture server as Raven's, then boot `wren-phone` or `wren-pad`, `@wren/app:build:ios` (Release, through ccache), the pods check (`apps/wren/wren-app/ios`), the install of `apps/wren/wren-app/build/ios/Build/Products/Release-iphonesimulator/Wren.app`, the wait for the fixture, and `@wren/app:e2e` or `@wren/app:e2e:ipad` on that simulator by its id.

## Environment and caching

Every suite sets `APP_VARIANT=development`, `EXPO_PUBLIC_RAVEN_BYPASS_ORIGIN=http://127.0.0.1:8490` and `DEVELOPER_DIR` (`/Applications/Xcode.app/Contents/Developer` unless set). They are Nx inputs of the builds and the flows, so the cache keys stay the same run to run. Run again, a suite reuses its simulator and a fixture server already listening; the fixture server it started is stopped when it ends, pass or fail.

With the app, its dependencies, the server's `src/`, the variables and the Xcode version unchanged, the build is restored and a passing run of the flows replays in seconds through a root script. The tools, the simulator boot and the fixture server still run, since they are not tasks Nx can cache. A failure is never cached. `bun run e2e --only 6,7,8,9` skips the flows' cache by default; a root script needs `-- --skip-nx-cache` for that. Either way the builds stay cached.

## On screen

- **Simulator** (on Xcode 27, **DeviceHub**, which replaced it) opens each suite's simulator in turn (`raven-phone`, `raven-pad`, `wren-phone`, `wren-pad`) and boots it to the home screen. They stay open afterwards.
- During the builds, nothing new: Expo, CocoaPods and `xcodebuild` print to the terminal.
- Maestro opens nothing of its own; it drives the simulator. Each flow relaunches the app with its state cleared.
- Raven opens straight on Home with **Kestrel Point** and **Lantern Bay**. Then, flow by flow: a library opened from See all and sorted, the film's page marked watched and back, a show's season and episode, the film playing under Raven's controls and paused, a search from Home's header, and the music menus. The iPad moves by the side menu where the iPhone has a tab bar.
- Wren signs in to the fixture server and lands on Home, then plays an album and follows Next to its second track, downloads an album and finds it under Library's Downloads, and holds a cover for its menu.
- Ask the user not to click in Simulator while it runs; a tap can fail a flow.
- The terminal prints each flow with a pass or fail mark.

## Afterwards

On a failure, report the failing suite, flow and step, and point at `~/.maestro/tests/<latest>/` (screenshots and Maestro's log), the suite's log from the results table and the fixture log the script names, what CI uploads as "End to end logs".

## Common mistakes

- Running an iPad suite first on a cold checkout: it builds anyway, but the iPhone suite is the one CI builds on, so its log is the one to read for a build failure.
- Another agent or a dev server building in this checkout meanwhile: a library build deletes its `dist` first, which fails whatever reads it with `Cannot find module`.
- A missing Xcode: the script stops; Xcode comes from the App Store and must be opened once to accept its license.
- Running the steps by hand with `bun run` inside `apps/raven/app` or `apps/wren/wren-app`: that skips the Nx cache and the job's environment. Go through the root scripts, or `bunx nx run` for one target.
