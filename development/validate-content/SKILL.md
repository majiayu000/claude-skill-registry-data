---
description: Check existing Unreal project data with C++ validators. Report exact asset coverage, errors, warnings and missing evidence without editing content.
argument-hint: "<asset, folder or class>"
---

# Validate existing content

Scope — `$ARGUMENTS`

For a missing asset, failed load or incorrectly loaded asset, follow **Trace a missing asset** in `${ECU_ROOT}/skills/unreal-standards/references/engine-practices.md`. Keep diagnosis read-only and stop before validation. If unavailable, use supplied evidence only. Continue below only for a separately requested validator check.

For a generated layout question, use **Graphs and layouts** in `${ECU_ROOT}/skills/unreal-standards/references/build-and-test.md` with supplied evidence only. Stop before project scans, editor discovery, replay or validation. If the guide is unavailable, report the gap and stop. Continue below only for an explicitly requested validator check.

For dialogue, quests or generated levels, use **Graphs and layouts** in the build and test guide below. Identify which properties the existing rules actually check. Report gaps without generating content or adding a validator.

1. Reuse the current engine, project, editor host and target or run `node "${ECU_ROOT}/scripts/ue-env.mjs"`. Read **Content validation** in `${ECU_ROOT}/skills/unreal-standards/references/build-and-test.md`. Identify the applicable C++ rules and the intended object paths independently of the results. Separate unsaved editor state from disk.
2. Check existing evidence first. With an open editor, follow `${ECU_ROOT}/skills/unreal-mcp/SKILL.md` only when fresh editor data is needed. Use an available read-only validator that can honor the selection. Never save, repair, create validators, bulk compile Blueprints or close the editor.
   - For Content Browser selection use `GetSelectedAssets` when available. Stop on empty or ambiguous selection. For explicit assets reuse their paths. Check the live `ValidateAssets` schema and pass only the agreed list in `assetPaths`. Avoid ambiguous packages containing multiple assets.
   - Check `bAssetLimitReached`, checked and skipped counts, errors and warnings. Limits, missing identities or missing rule evidence leave coverage incomplete. Aggregate counts cannot identify individual successes. Reuse scoped log evidence when available.
3. With the editor closed, use the Data Validation commandlet only for a supported, authorized scope. A class filter includes subclasses and cannot isolate a folder. If selection cannot be honored, report the gap and preview the broader scope. Wait for authorization before broadening it.
4. For a small known set, check the fresh full log with `node "${ECU_ROOT}/scripts/check-evidence.mjs" --log "<log>" --started <epoch-ms> --exit <code> --assets "<object-paths>"`. Use the actual process exit. For larger selections compare the full results against the requested set directly. Never sample and declare full coverage.
5. Report requested and actual scope, rules observed, checked, passed, invalid, skipped, unable, warnings, first error and evidence path. Preserve unknown counts and missing assets. Fail on invalid data or process failure. Missing rule evidence, stale results or incomplete coverage cannot pass. A clean run does not establish that a reflected symbol is unused.
