---
description: Create an Unreal project plugin with Editor, Runtime or mixed modules. Use for new plugins, editor tools and extending a native plugin starter.
argument-hint: "<PluginName> [what the tool should do]"
---

# New editor plugin

Request: `$ARGUMENTS`

For Game Features or Modular Gameplay, read `${ECU_ROOT}/skills/unreal-standards/references/game-features.md`. Skip the generic plugin scaffold. For diagnosis or a supplied-record review, use supplied evidence only and stop before project scans or editor discovery. For creation, plan the optional runtime boundary with `/ecu:plan` and wait for approval. If the guide is missing, flag the gap and stop.

Make a task list of these steps, and tick them off as you go.

## 1. Look before building

- Reuse current project details or run `node "${ECU_ROOT}/scripts/ue-env.mjs"`. Stop and explain if there is no `.uproject`. Note `problem` if the engine wasn't found, because you can still write code but can't build yet.
- **Core reading** — `${ECU_ROOT}/skills/unreal-standards/SKILL.md` and `${ECU_ROOT}/skills/unreal-standards/references/plugin-structure.md`. Use only the matching sections of `modularity.md` and `editor-extensions.md` when designing the layout and building the feature.
- Check what already exists:
  - the project's `Plugins/`;
  - the engine's `Engine/Plugins/` (for example, an engine plugin may already do this);
  - whether a few Unreal MCP calls would meet a one-off need without a plugin.

  If they would, say so and ask before building a plugin.
- If no name was given, propose one (PascalCase, letters and digits, for example `AssetAuditor`) and ask. Ask also what the tool should do, if that's missing.

## 2. Plan

Use only the planning steps of the plan skill (`${ECU_ROOT}/skills/plan/SKILL.md`), which uses the `ecu:ue-planner` agent. Give it the request, the `ue-env` output and anything found in step 1. Show the user the plan:

- modules, their types and what each depends on;
- feature folders and classes, each with one job;
- entry points (a menu, toolbar button, tab or details panel);
- the tests;
- how it will be checked in the editor.

For anything more than a single menu action, wait for approval before scaffolding. Do not ask again for an unchanged, approved plan.

## 3. Choose one creator

Resolve the exact project, project-owned destination, existing plugins and names first. Preview descriptor fields, content, modules, loading phases, dependency direction, files and tests. Respect creation and modification restrictions on every path. For an existing folder inspect its identity and contents. Extend a confirmed starter through `add-module` only. Never run a second creator over it.

### Connected editor

Follow `${ECU_ROOT}/skills/unreal-mcp/SKILL.md` for live schemas. For a trusted UE 5.9 project requesting content, prefer a supported `PluginToolset` project starter such as `ContentOnly`. Check `IsPluginCreationAllowed`, existing plugin names, `GetPluginTemplateDescriptions` and `ValidateNewPluginNameAndLocation` as needed. Inspect the template and avoid arbitrary post-create commands.

Preview possible enablement, search path and `.uproject` changes separately. A code template can run UBT, regenerate project files and load the plugin. Hand off conflicting builds. Only for approved effects, call `CreatePlugin` once with project placement (`bPlaceInEngine=false`). Never call it to preview.

On timeout, partial failure or template error, even with a returned path, inspect the destination and project once and stop. Do not retry or switch creators. Require clean tool and template results, the expected on-disk descriptor, project diff and verified enablement. Before adding code check `IsPluginModificationAllowed`. If denied, stop. A starter alone does not verify any feature.

### Local files

For authorized offline, file-only or custom work, preview the exact command below. Use the supplied author or local Git identity if known. Omit optional fields when unknown.

```sh
node "${ECU_ROOT}/scripts/scaffold-plugin.mjs" --project "<file.uproject>" --name "<PluginName>" --type Editor --dry-run
```

Use `--type Runtime` for game logic. Use `--type Mixed` for an Editor module consuming a private Runtime dependency. Override the primary name and phase with `--module` and `--phase`, and the mixed Runtime side with `--runtime-module` and `--runtime-phase`. Request `--content` only for plugin assets. Use early startup only for a demonstrated need such as shader mapping.

Check for duplicate module names across the project and engine. Run the reviewed command without `--dry-run` once. Inspect the actual diff and verify project enablement separately. The script creates files under the project’s `Plugins/` and leaves the host descriptor alone.

## 4. Tests first

Use the `ecu:ue-test-writer` agent to write automation tests for the planned behavior (named `<PluginName>.<Module>.<Feature>.<Behavior>`). Each test must fail or not compile yet, which is expected.

## 5. Build the feature

- Follow the matching pattern in `editor-extensions.md`. For menu buttons, tabs and details panels, use only design and implementation steps from the `add-menu-button`, `add-editor-tab` and `add-details-customization` skills. This workflow owns planning, tests, build, verification and review. Pass the target module and completed steps along.
- Add every module you use to `Build.cs`, and any plugin you depend on to the `.uplugin` `Plugins` list.
- Keep logic in plain classes or a subsystem that the tests can call. Keep widgets thin.
- Put files in feature folders (`Private/<Feature>/`), one main type per file. No `Utils` or `Helpers` grab-bags.
- Run `node "${ECU_ROOT}/scripts/module-graph.mjs" --path "<pluginDir>"` once after the last `Build.cs` or `.uplugin` change.

## 6. Build

For a requested release, confirm the active plugin path and preview both version fields before freezing build inputs. In stock UE 5.9 the Plugins panel edits the displayed `VersionName` and shows a read-only integer `Version`. Increase that integer once per intended release. Leave versions alone during routine builds and retries. For fields unavailable in the panel, edit the authorized descriptor while closed or round-trip all editable fields through approved `GetPluginDescriptor` and `UpdatePluginDescriptor` operations. Sending only version keys can reset other fields. Check checkout, concurrent changes, saved values, the in-memory descriptor and the diff.

Run `node "${ECU_ROOT}/scripts/check-version.mjs" --plugin "<file.uplugin>" --version "<integer>" --version-name "<label>"`. When observed, pass `--active-plugin "<loaded path>"` and `--panel-version-name "<displayed label>"`. This read-only check compares supplied observations. Verify the package separately and refresh the panel after reopening. Report unavailable display checks as pending. For stale labels inspect duplicate installations and active paths first. Metadata alone needs no clean.

Follow `${ECU_ROOT}/skills/build/SKILL.md`. A new plugin always needs a full build, which can't run while the editor has it open:

- **From a terminal:** ask the user before closing the editor, then build.
- **Inside the editor** (`inEditor: true`): finish writing tests and code, then perform step 8 as a pre-build review. Include its pending verification in a single build handoff. The in-editor checks (step 7) run in the next session, after the user rebuilds and reopens the editor.

## 7. Check it in the editor

Follow the "Standard checks after a change" in `${ECU_ROOT}/skills/unreal-mcp/SKILL.md`: the plugin loaded, the UI exists, the tests pass, and the log is clean. If MCP is unavailable, mark the UI checks unverified. Run the test skill headless only when the editor is closed.

## 8. Review

Follow `${ECU_ROOT}/skills/review/SKILL.md`. Supply verification results from steps 6–7. Let review handle fixes and affected rechecks. If review ran before handoff, repeat it only for subsequent changes.

## 9. Report

Report briefly:

- what was created (folders, modules, classes);
- how the user opens the tool;
- test results;
- what was checked in the editor and what wasn't;
- anything left to decide.

Don't commit unless asked. If asked, follow `${ECU_ROOT}/skills/unreal-standards/references/git-workflow.md`, with a message such as `feat: add AssetAuditor editor plugin`.
