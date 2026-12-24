---
description: Add a custom asset type to an Unreal plugin - the asset class, its asset definition (UAssetDefinitionDefault), a factory for the Content Browser's Add menu, and a naming prefix.
argument-hint: "<AssetName> [what the asset stores]"
---

# Add an asset type

Request: `$ARGUMENTS`

1. Read the "Custom asset type" section of `${ECU_ROOT}/skills/unreal-standards/references/editor-extensions.md`, and `asset-naming.md` in the same folder.
2. **Decide where each piece goes**, and say why in one line:
   - The asset class goes in a **Runtime** module if the game loads it, otherwise in the Editor module. If the plugin has no Runtime module and the game needs the asset, add one with `${ECU_ROOT}/skills/add-module/SKILL.md`.
   - The asset definition and factory always go in the **Editor** module.
   - Pick the asset's naming prefix (for example `MTP_`), and check the project doesn't already use it.
3. **Tests first** (`ecu:ue-test-writer`):
   - the factory creates the asset with the expected defaults;
   - the asset definition returns the right class;
   - any logic on the asset works on a transient instance.
4. Write the code:
   - **The asset:** `U<Name> : public UObject` (or `UPrimaryDataAsset` if it should be found by the Asset Manager). Data as `UPROPERTY(EditAnywhere)` with JavaDoc comments, and logic in plain functions or a separate class, not in editor UI. Don't add Blueprint exposure.
   - **The asset definition:** `UAssetDefinition_<Name> final : public UAssetDefinitionDefault`. It returns the display name (`LOCTEXT`), color, class and category. It's found automatically, with no registration call. Never use the deprecated `FAssetTypeActions_Base`.
   - **The factory:** `U<Name>Factory : public UFactory`, with `SupportedClass`, `bCreateNew = true`, `bEditAfterNew = true`, and `FactoryCreateNew` calling `NewObject`. Set the default new-asset name to use the prefix.
   - Write the prefix in the asset class's comment.
5. Dependencies: `AssetDefinition` and `UnrealEd` in the Editor module, and the Runtime module if the asset lives there. Run `node "${ECU_ROOT}/scripts/module-graph.mjs" --path "<pluginDir>"`; the Runtime module must not depend on the Editor module.
6. **Saved data:** once assets of this type exist, renaming or deleting a `UPROPERTY` loses data. Mention that the type is now part of saved content.
7. Build (`${ECU_ROOT}/skills/build/SKILL.md`). New classes need a full build: from a terminal or, inside the editor, as a handoff.
8. Check through the Unreal MCP (`${ECU_ROOT}/skills/unreal-mcp/SKILL.md`):
   - the type appears in the Content Browser's Add menu under its category;
   - creating one in a test folder works, then delete it, with the user's OK;
   - the tests pass, and the log is clean.
