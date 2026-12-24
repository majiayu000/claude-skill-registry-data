---
description: UE 5.9 rules for writing or reviewing Unreal C++, Slate, Build.cs and plugin descriptors. Covers module boundaries, lifecycle, testing and task-specific references.
---

# Unreal standards

Apply Epic’s C++20 conventions and the ECU rules below. For an explanation, answer from available context. Use project tools only when the answer depends on local state.

## The rules that matter most

1. **Editor code stays out of runtime code.** A `Runtime` module never depends on an `Editor` module, and editor-only code in a runtime module sits inside `#if WITH_EDITOR` (`WITH_EDITORONLY_DATA` for data). Breaking this makes the game fail to package.
2. **UObjects are owned by the garbage collector.** Every `UObject*` member is a `UPROPERTY()` `TObjectPtr<>`, or a `TWeakObjectPtr<>` when it doesn't own the object. Create them with `NewObject<>`, never `new`. Plain C++ objects use `TUniquePtr`/`TSharedPtr`/`MakeShared`.
3. **What `StartupModule` registers, `ShutdownModule` unregisters**: menus, tabs, details customizations, delegates, console commands. Guard each one with `FModuleManager::Get().IsModuleLoaded(...)` where the other module may already be gone.
4. **Editor changes are undoable.** Wrap user-visible changes in `FScopedTransaction` and call `Modify()` on each object before changing it.
5. **Never block the editor.** Show progress for long work (`FScopedSlowTask`). Never wait on the game thread for a network or file call that might hang.
6. **No crashes for recoverable problems.** In editor tools, use `ensure()` plus a graceful return, not `check()`. Never put side effects inside `check()`, because it is compiled out of shipping builds.
7. **Text the user sees is `FText`** with `LOCTEXT`, and `#define LOCTEXT_NAMESPACE` / `#undef` around it. `FName` is for identifiers, `FString` for everything else, and `TEXT("")` for literals.
8. **Every module dependency is declared** in its own `Build.cs`. Never rely on another module pulling it in.
9. **Naming**: `U` for UObjects, `A` for Actors, `S` for Slate widgets, `F` for structs and plain classes, `E` for enums, `I` for interfaces, `T` for templates, `b` for bools. PascalCase everywhere.
10. **Small and focused**: functions of 50 code lines or fewer, files under 800 (aim for 200–400), nesting of 4 or fewer, about 4–5 parameters at most, one main type per header. Blank and comment-only lines don't count. A hook warns when Claude goes over.
11. **Tests first**: write an automation test for each new behavior before the code, under `Private/Tests/`, inside `#if WITH_DEV_AUTOMATION_TESTS`.
12. **C++ gameplay and shipped modules.** No new Blueprint exposure. Keep logic in plain C++ with thin adapters. Creating one Actor Blueprint or making a single-scope edit requires an explicit request, preview and approval. Use Python only for editor automation. See `ue6-readiness.md`.
13. **Use current APIs**: `FAppStyle` (not the deprecated `FEditorStyle`) and `UAssetDefinitionDefault` (not the deprecated `FAssetTypeActions_Base`). Prefer `UToolMenus` over `FExtender`, `TObjectPtr` over raw pointer members, and `std::atomic` over `TAtomic`.
14. **Epic's style details**:
    - public section first;
    - JavaDoc comments at public declarations;
    - `const` everywhere it fits, but never on a return by value;
    - explicit lambda captures, with no raw `this` or `UObject*` in deferred lambdas;
    - `enum class`, with `None = 0` and `ENUM_CLASS_FLAGS` for flags;
    - always-braced blocks, and every `switch` has a `default`;
    - no global `using`;
    - your own namespace, not `UE::`;
    - enums instead of bool parameters, and parameter structs for long lists.
15. **Threads and assets**: UObjects and Slate only on the game thread; background work on plain data with `UE::Tasks`; soft references and async loading for assets that aren't always needed; no `FindObject`/`LoadObject` in loops.
16. **Modular**:
    - one job per class, and one main type per file;
    - folders by feature, not by kind of file, and no `Utils`/`Helpers` grab-bags;
    - dependencies point one way: adapters → logic → core types;
    - no cycles between modules or plugins;
    - a new module or plugin only for a real reason (load rules, reuse, heavy dependencies, build time).

    See `modularity.md`. Reuse the same path’s graph until descriptors, build rules or module layout change. Otherwise run `node "${ECU_ROOT}/scripts/module-graph.mjs"`.
17. **Inside the editor, never close it.** When the session runs in the Unreal Assistant panel (`inEditor: true` from `ue-env`, or the session-start message says so), closing or restarting the editor ends the session. Compile body changes with Live Coding through the MCP, and hand full builds to the user, as the build skill says.
18. **Windows, macOS and Linux**:
    - check `platform` from `ue-env` before giving commands, and say which shell a command is for (PowerShell, Command Prompt, or bash/zsh);
    - match letter case exactly in includes and file names (Linux is case-sensitive);
    - Linux has no Live Coding, and macOS may not have it, so use full builds there;
    - keep platform code in platform folders. See `platforms.md`.
19. **Assets and git**:
    - tools that create assets follow Epic's naming pattern and prefixes (`asset-naming.md`);
    - commit only when the user asks, with conventional messages, and never commit generated folders or secrets (`git-workflow.md`).
20. **Multiplayer and online services**:
    - the server has the final say: server RPCs are requests, and the server checks every value a client sends;
    - replicated properties change only through setters that check authority, and are push-based;
    - each piece of state has one owner: Unreal replication, an online service or a backend;
    - use the project's existing online framework behind the game's own subsystem. Default to Online Subsystem for a new project. Confirm new services with the user before adding them.
    - trusted-server credentials never go in the client, in config or in git. See `networking.md` and `online-services.md`.
21. **Backend services (ECU).** Define one writer per durable value. Keep provider dependencies in an adapter with an offline fake. Reconcile uncertain writes before retrying. See `backend-services.md`.
22. **Editor Python (ECU).** Prefer a focused existing tool. Preview changes, get approval for the exact scope and verify results. Keep Python out of packaged runtime dependencies. See `python.md`.

## Reference files

Read relevant sections together. Reuse loaded rules. Use this index outside standard folders and expand if scope is unclear.

- `${ECU_ROOT}/skills/unreal-standards/references/coding-standard.md` — C++ conventions and UObject rules.
- `${ECU_ROOT}/skills/unreal-standards/references/engine-practices.md` — threads, performance, loading, read-only diagnosis of missing assets, saved data.
- `${ECU_ROOT}/skills/unreal-standards/references/blueprints.md` — read-only diagnosis of existing gameplay Blueprints and calls into C++.
- `${ECU_ROOT}/skills/unreal-standards/references/blueprint-authoring.md` — create one Actor Blueprint or make a single-scope edit to an existing one after preview and approval.
- `${ECU_ROOT}/skills/unreal-standards/references/enhanced-input.md` — local bindings, respawn and menu focus.
- `${ECU_ROOT}/skills/unreal-standards/references/gameplay-ui.md` — read-only gameplay widget diagnosis, focus, input routing, duplicate callbacks and stale displays.
- `${ECU_ROOT}/skills/unreal-standards/references/gameplay-abilities.md` — read-only Gameplay Ability System diagnosis, grants, avatar changes, activation, costs and prediction.
- `${ECU_ROOT}/skills/unreal-standards/references/gameplay-animation.md` — diagnose skeletal poses, Animation Blueprints, transitions, montages, slots, layers and notifies from supplied evidence only. Skip editor discovery and live graph exports.
- `${ECU_ROOT}/skills/unreal-standards/references/materials.md` — trace visible material slots, effective parameters and graph connections. Separate shader statistics from GPU measurements. Use supplied evidence only, without editor calls or new captures.
- `${ECU_ROOT}/skills/unreal-standards/references/gameplay-tags.md` — only for Gameplay Tag comparisons, including exact and hierarchical matches outside GAS.
- `${ECU_ROOT}/skills/unreal-standards/references/save-games.md` — local checkpoints, migration and recovery.
- `${ECU_ROOT}/skills/unreal-standards/references/npc-ai.md` — NPC decisions, tasks and navigation.
- `${ECU_ROOT}/skills/unreal-standards/references/niagara.md` — effect visibility, lifetime and cost.
- `${ECU_ROOT}/skills/unreal-standards/references/rdg-shaders.md` — C++ render graph passes, compute shader bindings, buffer extraction and GPU readback.
- `${ECU_ROOT}/skills/unreal-standards/references/pcg.md` — only for PCG C++ elements or read-only PCG graph diagnosis from supplied evidence.
- `${ECU_ROOT}/skills/unreal-standards/references/mass-entity.md` — Mass Entity processors, Mass–Actor synchronization and Smart Object slots.
- `${ECU_ROOT}/skills/unreal-standards/references/game-features.md` — Game Features and Modular Gameplay.
- `${ECU_ROOT}/skills/unreal-standards/references/modularity.md` — layout, layers and cycles.
- `${ECU_ROOT}/skills/unreal-standards/references/plugin-structure.md` — descriptors, module types and dependencies.
- `${ECU_ROOT}/skills/unreal-standards/references/networking.md` — authority, replication and RPCs.
- `${ECU_ROOT}/skills/unreal-standards/references/online-services.md` — platform providers and login.
- `${ECU_ROOT}/skills/unreal-standards/references/backend-services.md` — persistent state, ownership and offline tests.
- `${ECU_ROOT}/skills/unreal-standards/references/python.md` — editor-only batches and recovery.
- `${ECU_ROOT}/skills/unreal-standards/references/platforms.md` — toolchains and shell commands.
- `${ECU_ROOT}/skills/unreal-standards/references/asset-naming.md` — asset prefixes and renames.
- `${ECU_ROOT}/skills/unreal-standards/references/git-workflow.md` — commits and exclusions.
- `${ECU_ROOT}/skills/unreal-standards/references/editor-extensions.md` — entry points, UI, undo, commandlets and toolsets.
- `${ECU_ROOT}/skills/unreal-standards/references/build-and-test.md` — compilation, packaging, automation and CQTest fixtures.
- `${ECU_ROOT}/skills/unreal-standards/references/plugin-packaging.md` — isolated BuildPlugin checks and consumer verification.
- `${ECU_ROOT}/skills/unreal-standards/references/security.md` — files, processes, network, secrets and MCP.
- `${ECU_ROOT}/skills/unreal-standards/references/ue6-readiness.md` — migration and API boundaries.

For in-editor checks through the Unreal MCP, follow `${ECU_ROOT}/skills/unreal-mcp/SKILL.md`.

Version note: these rules target UE 5.9 (in preview as of December 2026), and nearly all of them hold from UE 5.2 onwards. When an API looks different in the engine source you have, the source wins. Say so in your report.
