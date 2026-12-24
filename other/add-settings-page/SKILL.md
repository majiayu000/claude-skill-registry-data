---
description: Add UDeveloperSettings for an Unreal plugin in Editor Preferences or Project Settings. Choose per-user or shared storage and verify persistence.
argument-hint: "<what the settings control>"
---

# Add a settings page

Request: `$ARGUMENTS`

1. Find the plugin's Editor module, or its Runtime module if the game reads the settings (run `node "${ECU_ROOT}/scripts/ue-env.mjs"` and look under `Plugins/`). Read the "Settings page" section of `${ECU_ROOT}/skills/unreal-standards/references/editor-extensions.md`.
2. **Identify ownership.** Ask if unclear. Use separate classes for different config layers. With the default container selection and a `Plugins` category in UE 5.9, use these destinations.
   - **Editor Preferences > Plugins** for personal project preferences. Use `config = EditorPerProjectUserSettings` and keep generated user overrides out of source control.
   - **Project Settings > Plugins** for shared editor policy. Use `config = Editor, defaultconfig` and review changes to `Config/DefaultEditor.ini`.
   - For values the game needs, use an appropriate runtime config such as `config = Game, defaultconfig` in a Runtime module. Verify the intended game target separately.

   Never put secrets in settings. Check existing container overrides before predicting page placement.
3. **Tests first** (`ecu:ue-test-writer`): the code that reads each setting behaves correctly with its default and with a changed value. Change values on a test copy, never on the real defaults.
4. Write the code:
   - `U<Plugin>Settings final : public UDeveloperSettings`, in the feature's folder, with `GetCategoryName()` returning `"Plugins"` and a `DisplayName` in `meta`.
   - Each setting is a `UPROPERTY(config, EditAnywhere, Category = "...")` with a default member initializer, a JavaDoc comment (it becomes the tooltip), and `ClampMin`/`ClampMax` meta for numbers.
   - Read settings with `GetDefault<U<Plugin>Settings>()`, in the logic class that uses them, not in widgets.
5. Dependency: `DeveloperSettings` in `Build.cs`.
6. Build (`${ECU_ROOT}/skills/build/SKILL.md`). A new class needs a full build: from a terminal or, inside the editor, as a handoff.
7. Verify the owning container, category, section and settings object. When checking the rendered page, scope the field lookup to the intended settings tab and section. A matching label in another window cannot prove the field is visible here. Report headless registration separately. See `${ECU_ROOT}/skills/unreal-mcp/SKILL.md`.
8. Test persistence in a disposable copy with two isolated profiles. Compare the intended INI and unchanged neighbors. Reopen after each save or reset and check both profiles. Report save failures and untested targets.
