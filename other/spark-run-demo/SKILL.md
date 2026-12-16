---
name: spark-run-demo
description: Generate the Xcode project with xcodegen, open it in Xcode and launch the SparkDemoApp on macOS (default) or on the iOS Simulator.
---

# Run Demo Skill

## Overview

Launch the Spark demo app (`SparkDemoApp` scheme of `Spark.xcodeproj`, generated from `project.yml`).

## Platform

- If the user specifies **iOS** (iPhone, iPad, simulator), run on the **iOS Simulator**.
- Otherwise (nothing specified, or **macOS**), run on **macOS**.

## Steps

All commands are run from the repository root (the current worktree).

- [ ] **Generate the project**: `xcodegen`
- [ ] **Open the project in Xcode**: `open Spark.xcodeproj`
- [ ] **Build and launch** for the chosen platform:

### macOS (default)

```bash
xcodebuild -scheme SparkDemoApp -derivedDataPath .derivedData/ -destination "platform=macOS" build \
  && open .derivedData/Build/Products/Debug/SparkDemoApp.app
```

### iOS Simulator

1. Pick a simulator: use the one named by the user, else the `DESTINATION` of the `Makefile` (`iPhone 17 Pro`), else the first available iPhone (`xcrun simctl list devices available`).
2. Build, boot, install and launch:

```bash
SIMULATOR="iPhone 17 Pro"
xcodebuild -scheme SparkDemoApp -derivedDataPath .derivedData/ -sdk iphonesimulator \
  -destination "platform=iOS Simulator,name=$SIMULATOR" build
xcrun simctl boot "$SIMULATOR" 2>/dev/null || true
open -a Simulator
APP=$(find .derivedData/Build/Products/Debug-iphonesimulator -maxdepth 1 -name "*.app" | head -1)
xcrun simctl install "$SIMULATOR" "$APP"
xcrun simctl launch "$SIMULATOR" "$(/usr/libexec/PlistBuddy -c 'Print :CFBundleIdentifier' "$APP/Info.plist")"
```

## Output

- On build failure, show the relevant errors (`error:` lines) and stop.
- On success, confirm the platform (and simulator) the demo was launched on.
