---
name: android-kotlin-checks
description: Runs the checks of an Android / Kotlin Gradle project (settings.gradle, gradlew). Use before committing Kotlin, XML resource or Gradle changes.
---

# Android / Kotlin checks

1. Read AGENTS.md, README, `.github/workflows/` and `scripts/` first: the repository's own scripts and CI tasks win over this list.
2. Use the Gradle wrapper (`.\gradlew.bat` on Windows) with the JDK version the CI uses. Never upgrade Gradle, AGP, Kotlin or dependencies unless asked.
3. Find the real task names before running them: modules in `settings.gradle(.kts)`, variants with `gradlew tasks`. With product flavors the task is `testFullDebugUnitTest`, not `testDebugUnitTest`; plain JVM modules use `test`.
4. Run, as far as the project configures them: `spotlessCheck`, `lint<Variant>`, the unit tests of every touched module, then `assemble<Variant>`. Build every flavor your change affects. Run tasks one after another to avoid file locks on Windows.
5. Apply formatting (`spotlessApply`) only when asked or when the repository's rules require it, and review the resulting diff.
6. Instrumented tests (`connected...AndroidTest`) need a device or emulator: run them when one is available, otherwise say they were skipped.
7. Release signing, installing on a device and publishing need the owner's authorization. Never print or commit keystores, passwords or `local.properties`.
8. If AGP fails on conflicting `ANDROID_PREFS_ROOT` and `ANDROID_USER_HOME`, unset `ANDROID_PREFS_ROOT` for the current shell only.
9. Report what ran and what failed or was skipped.
