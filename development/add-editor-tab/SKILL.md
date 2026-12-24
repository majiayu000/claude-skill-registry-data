---
description: Add a dockable editor tab (nomad tab) with a Slate panel to an Unreal editor plugin, plus a menu entry that opens it.
argument-hint: "<TabName> [what the panel shows or does]"
---

# Add an editor tab

Request: `$ARGUMENTS`

1. Find the plugin's Editor module (run `node "${ECU_ROOT}/scripts/ue-env.mjs"` and look under `Plugins/`). Read the "Dockable tab with a Slate panel" section of `${ECU_ROOT}/skills/unreal-standards/references/editor-extensions.md`.
2. Plan the panel in a few lines, and show the user for anything more than a simple form:
   - what it shows;
   - what each control does;
   - which plain class or subsystem holds the logic.
3. **Tests first** (`ecu:ue-test-writer`): test the logic class directly, and add one test that the widget builds: `SNew(S<Name>Panel)` is valid.
4. Write the code:
   - `S<Name>Panel : public SCompoundWidget` in the feature's folder (`Private/<Feature>/`), with `Construct` under 50 lines (helper functions build each section).
   - Tab registration in `StartupModule`, using a `static const FName` tab ID, `RegisterNomadTabSpawner(...).SetDisplayName(LOCTEXT(...)).SetMenuType(ETabSpawnerMenuType::Hidden)`. Call `UnregisterNomadTabSpawner` in `ShutdownModule`.
   - An entry that opens it with `FGlobalTabmanager::Get()->TryInvokeTab(TabId)`, following `${ECU_ROOT}/skills/add-menu-button/SKILL.md`. Usually this goes in `LevelEditor.MainMenu.Window` or `LevelEditor.MainMenu.Tools`.
   - All visible text is `LOCTEXT`, and styling comes from `FAppStyle`.
5. Dependencies: `Slate`, `SlateCore` and `ToolMenus`, plus whatever the panel uses (for example `PropertyEditor` for an embedded details view).
6. Build (`${ECU_ROOT}/skills/build/SKILL.md`). New classes need a full build: from a terminal the editor closes first; inside the editor, the build skill hands it off.
7. Check through the Unreal MCP (`${ECU_ROOT}/skills/unreal-mcp/SKILL.md`): the menu entry exists, opening it shows the tab (find the tab by its title with Slate inspection), the tests pass, and the log is clean.
