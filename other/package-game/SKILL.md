---
description: Package a Win64 Development game with Unreal AutomationTool, check its archived executable and optionally verify the startup map. Run only for an explicit game packaging request.
argument-hint: "Win64 Development [--smoke <startup map>]"
disable-model-invocation: true
---

# Package a game

Request — `$ARGUMENTS`

For a missing or incorrect asset in an existing build, follow **Trace a missing asset** in `${ECU_ROOT}/skills/unreal-standards/references/engine-practices.md`. Keep diagnosis read-only and stop before packaging or launch. If unavailable, use supplied evidence only.

For diagnosis only, read **Game packaging** in `${ECU_ROOT}/skills/unreal-standards/references/build-and-test.md` and inspect the supplied evidence. Report the failing stage, first actionable error and any missing log. Stop before running UAT, launching the game or changing content.

1. Use `/ecu:build --package` for a plugin and `/ecu:add-dedicated-server` for a server. For a game, reuse current project and host facts or run `node "${ECU_ROOT}/scripts/ue-env.mjs"`. Follow **Game packaging** in `${ECU_ROOT}/skills/unreal-standards/references/build-and-test.md`.
2. Verify the Game target, toolchain, SDK, disk space, cook list and default map. Confirm a fresh output folder outside the project. Preview the stages, estimated space if known, and destination. Flag other targets as unverified. Inside Unreal Assistant or when the host is uncertain, use the build skill's handoff. Never close the editor from the panel.
3. Run BuildCookRun once for the authorized target. No signing, deployment, publication or edits to maps and settings. Reuse the existing run log. On failure preserve the first error and last completed stage. Do not retry or clear caches automatically.
4. Confirm the archived executable belongs to this run. For a standalone build verify local content matches the configured container format. Stop before launch if it depends on an unintended Zen file server. Check `node "${ECU_ROOT}/scripts/check-evidence.mjs" --log "<uat-log>" --started <epoch-ms> --exit <code> --artifact "<archived-exe>"`. A prebuilt target may lack a build marker. Report that stage separately. Do not launch a stale or unverified artifact.
5. Only for `--smoke`, launch the fresh archive with a timeout and no map override. Use its own start time, log and exit code with the same checker, replacing `--artifact` with `--map "<startup-map>"`. Require a completed load of that exact map. A wrong map fails and a missing marker leaves startup unverified.
6. Report build, cook, stage, package, archive, smoke result, platform, configuration, artifact and log locations, and any unverified step. Show large output locations once. Keep package success separate from launch success. Report game log errors even if the expected map loads and the process exits successfully.
