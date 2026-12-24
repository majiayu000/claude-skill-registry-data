---
description: Add a C++ module (Editor or Runtime) to an existing Unreal plugin, with the right type, loading phase and Build.cs dependencies.
argument-hint: "<PluginFolder or .uplugin> <ModuleName> [Type] [LoadingPhase]"
---

# Add a module

Request: `$ARGUMENTS`

1. Read `${ECU_ROOT}/skills/unreal-standards/references/plugin-structure.md` (module types, loading phases, dependency rules) and `modularity.md` in the same folder (when a new module is worth it).
   - Check there's a real reason for a new module: different load rules, reuse, heavy dependencies or build time. If there isn't, say so, and suggest a feature folder in an existing module instead.
2. Pick the type from what the module is for, and explain the choice in one line:
   - Editor tooling: `Editor`.
   - Types or logic the packaged game needs: `Runtime`.

   If the user's choice would put editor code in a `Runtime` module, or make a Runtime module depend on an Editor one, say so and propose a split.
3. Resolve one authorized plugin descriptor, check source control and confirm no concurrent editor edits. For native starters verify successful creation and permission to modify the plugin. Stop on template errors, denied changes or `NoCode`. Preserve existing modules and metadata.
   - Preview `node "${ECU_ROOT}/scripts/add-module.mjs" --plugin "<file.uplugin>" --name "<ModuleName>" --type "<Type>" --phase "<Phase>" --author "<Author>" --dry-run`. Inspect the full descriptor, source paths, build rules and test. Check engine and project module names for collisions.
   - Replace `--dry-run` with `--if-hash "<originalHash>"` from that preview. Check the resulting diff. On a changed descriptor or interrupted write inspect retained paths and re-plan. Never replace the starter or clear the folder. Preview each additional module against the updated descriptor.
4. Wire it up:
   - Add the new module to the `Build.cs` dependencies of any module that uses it.
   - Put types other modules use in `Public/`, with the `<MODULENAME>_API` export macro.
5. Check dependencies with `node "${ECU_ROOT}/scripts/module-graph.mjs" --path "<plugin>"`. For a shared API, scan each host project directory with `--affected <Provider> --require-direct <ConsumerA,ConsumerB>` as described in the modularity guide. Check the actual target before changing a conditional dependency.
6. Build (`${ECU_ROOT}/skills/build/SKILL.md`). A new module always needs a full build and never loads through Live Coding, so inside the editor the build skill hands it off.
7. Check that the starter test `<Plugin>.<Module>.Module.IsLoaded` passes (`${ECU_ROOT}/skills/test/SKILL.md`).
