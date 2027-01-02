---
description: Customize how a class or struct appears in the Unreal Editor's Details panel (custom rows, buttons, grouped or hidden properties) from an editor plugin.
argument-hint: "<ClassOrStruct> [what should change in the Details panel]"
---

# Add a Details panel customization

Request: `$ARGUMENTS`

1. Find the type and the plugin's Editor module. A customization always lives in an **Editor** module, even when the type is in a Runtime module.
2. Read the "Details panel customization" section of `${ECU_ROOT}/skills/unreal-standards/references/editor-extensions.md`.
3. Choose the kind:
   - A `UCLASS` (an asset, actor or settings object): `IDetailCustomization`, registered with `RegisterCustomClassLayout`.
   - A `USTRUCT` used as a property: `IPropertyTypeCustomization`, registered with `RegisterCustomPropertyTypeLayout`.
4. Check whether plain `UPROPERTY` metadata does the job first: `meta = (EditCondition = "bUseX", ClampMin = "0", DisplayName = "...")`, `Category`, `AdvancedDisplay`. If it does, use metadata instead. It's simpler and needs no editor code.
5. **Tests first.** Give `ecu:ue-test-writer` the exact test file paths it alone may edit. Test any logic behind buttons or computed values directly. The layout itself is checked in the editor in step 8.
6. Write the code:
   - `F<Type>Details` with a static `MakeInstance()`.
   - Hide or reorder properties with `DetailBuilder.HideProperty`, `EditCategory`, and `AddCustomRow` + `WholeRowContent()` / `NameContent()` + `ValueContent()`.
   - Capture weak object pointers. For direct object changes use `FScopedTransaction` + `Modify()`. For a property row, prefer a single accepted write through its property handle.
   - For a global layout, register in `StartupModule`, store the type's `FName` and call `NotifyCustomizationModuleChanged()`. Unregister in `ShutdownModule`, guarded by `IsModuleLoaded("PropertyEditor")`. For one inspector, scope the layout and callbacks to that view.
7. Dependencies: `PropertyEditor`, `Slate` and `SlateCore`, plus the module that defines the type.
8. Build (`${ECU_ROOT}/skills/build/SKILL.md`); it picks Live Coding, a full build or, inside the editor, a handoff. Then, through the Unreal MCP:
   - select or open an object of that type (ask before creating anything in the user's content; prefer a temporary asset or test map);
   - use Slate inspection to confirm the custom rows appear;
   - run the tests;
   - scan the log.
9. Run only the checks below that exercise changed behavior. For **Multiple Values**, test Enter and Escape separately on disposable objects. Read each object after the edit, undo and redo. Use the guide's **Mixed numeric values** checks for display mismatches.

## Custom input

- Stage text until acceptance. For explicit acceptance, Enter applies once, Escape and ordinary focus loss discard. If Tab or Shift+Tab accepts, track direction through the focus transfer. `OnUserMovedFocus` can also mean a mouse transfer. Ignore a follow-up `OnCleared` to prevent a second write.
- Keep invalid text focused with an inline explanation. Reject malformed and out-of-range input before conversion. Clear the error on correction or cancellation. Unchanged values and cancelled edits add no undo step.
- If dragging is supported, check one undo step for the whole drag. Cancelling a preview restores the original values and releases capture.

## Inspector targets

- Check the live view, row instance and weak targets again at commit. A locked actor inspector edits its pinned objects. An unlocked inspector must also match the editor selection. Compare identities, including overlapping sets of equal size.
- If the lock changes during an edit, discard the draft and its error. Check at input and commit as well as during the edit. A lock change and Enter can arrive in one frame. On close, invalidate the row and detach its delegates. A final text callback must not write. Reopening the same tab ID starts a fresh row.
- After unlock, a row refresh can leave old targets attached. Reject edits while they differ. In a UE 5.9 actor view, after input finishes, request `FLevelEditorModule::BroadcastElementSelectionChanged(CurrentSelectionSet, false)` with the editor's current element selection set only if still stale. This notifies other listeners. Skip pinned or current views and avoid reentry. Preserve the other inspector's focus and draft. Check an empty selection too.
- Before accepting a fresh edit, recheck target identities and compare transaction history before unlock with the history after synchronization. Verify that no transaction was added and no property value changed. If either history record is missing, keep edits blocked and report recovery as unverified.
- Report the stale and synchronized targets by name or ID. For the snapshots before unlock and after synchronization, show the transaction queue length, undo count and property values side by side. Mark missing fields as unknown.
