---
description: Assess an Unreal Engine version upgrade, inventory compatibility risks and prepare a staged migration and rollback plan. Read-only by default.
argument-hint: "<current version> to <target version> [platforms]"
---

# Assess an engine upgrade

Requested migration — `$ARGUMENTS`

Read `${ECU_ROOT}/skills/unreal-standards/references/ue6-readiness.md`, `${ECU_ROOT}/skills/unreal-standards/references/platforms.md` and [Epic's upgrade guide](https://dev.epicgames.com/documentation/unreal-engine/updating-projects-to-newer-versions-of-unreal-engine).

1. **Start read-only.** Run `node "${ECU_ROOT}/scripts/ue-env.mjs" --project "<projectDir>"` and `node "${ECU_ROOT}/scripts/module-graph.mjs" --path "<projectDir>"`. Check each engine's `Engine/Build/Build.version`, editor executable and required build tools. A directory, registry key or `EngineAssociation` alone cannot establish a working installation. Record versions, installed or source build, platforms, toolchains, target files, descriptors, plugins, third-party binaries, generated bindings and test coverage.
2. **Verify each dependency.** Compare the exact target release notes, installed headers, deprecations and vendor compatibility statements. Separate existing build failures from target-only failures. Treat unconfirmed future engine changes as unknown. Never infer support from a matching major version.
3. **Return a matrix.** For each dependency list current version, target evidence, status (verified, blocked or unknown), proposed file changes, test and fallback. Identify the first blocking dependency. A missing vendor binary means compatibility is unknown until verified. End an assessment here with the original project unchanged.
4. **Only for an explicitly authorized migration**, preserve the working tree and baseline results. Check space for the copy and build products. Confirm recovery of code, binary assets and saved data first. In the target editor's Project Browser choose **Open a Copy**. Verify the new path, descriptor, modules and plugins before making further changes. Avoid in-place conversion and preserve the original engine and project. In a panel session hand off any restart or full rebuild.
5. **Stage the work.** Resolve toolchain and plugin prerequisites, compile one target at a time, address API changes in small groups and preserve reflected references. On the copy, run `/ecu:validate-content` and editor automation. Use `/ecu:package-game` with the expected map for requested game targets. Compare warnings and performance against baseline.
6. **Report** the versions actually tested, changes, failures and open items. For rollback return to the untouched original project and engine. Do not load newly converted assets in the earlier editor.

## Single-engine rehearsal

When the source engine is unavailable, respect storage limits and avoid downloads. With permission to test, use a small disposable fixture. For automation, check the target editor's `GameProjectUtils::DuplicateProjectForUpgrade` and `UpdateGameProject` APIs. Use the returned copy path. A simulated older association tests descriptor handling only.

For genuine older packages, record `FPackageFileSummary::SavedByEngineVersion`, load the asset and check known values. If authorized, resave one copied asset, reopen in a fresh target process and verify its version and values. Compare source and untouched neighbor hashes. Report copy, build and package results separately. Keep source-engine execution, full migration and rollback unverified until tested.
