---
description: Add an Unreal MCP toolset to a plugin so agents (in the Unreal Assistant panel or a terminal) can call its features as tools - use a C++ Toolset Registry class by default or a verified Python toolset for editor-only automation.
argument-hint: "<what agents should be able to do with the plugin>"
---

# Add an MCP toolset

Request: `$ARGUMENTS`

For a plugin that needs instructions, read **Plugin agent skills** in `${ECU_ROOT}/skills/unreal-standards/references/editor-extensions.md`. For offline diagnosis, use supplied records only and stop before project searches or editor discovery. If the guide is missing, stop and report the gap. Continue below only for a separate callable operation.

1. Read the "MCP toolset" section of `${ECU_ROOT}/skills/unreal-standards/references/editor-extensions.md`, and `security.md` in the same folder. If the engine source is available (`engineDir` from `node "${ECU_ROOT}/scripts/ue-env.mjs"`), grep `Engine/Plugins/Experimental/ToolsetRegistry` for `UToolsetDefinition` and `RegisterToolsetClass`, and follow what your engine version has.
2. **Check it's needed.** Reuse current discovery per `${ECU_ROOT}/skills/unreal-mcp/SKILL.md`. Check shipped tools and existing plugin helpers against the requested inputs, outputs and side effects. If one already covers the task, use it within scope and stop. A tool unavailable in this session alone cannot establish a capability gap. Add a toolset only for a specific reusable plugin operation that remains uncovered.
3. **Design the tools with the user**, in a short list. For each tool:
   - its name (a verb, such as `FindOversizedTextures`);
   - its parameters;
   - what it returns;
   - its access mode: `Read`, `Write` or `Execute`.

   Prefer a few small, focused tools to one tool with many modes. Tools that delete, overwrite or save are `Write`, and say so in their description.
   For a one-off batch use `/ecu:editor-script`. For a reusable editor-only Python toolset, follow the registration, testing and cleanup steps in `${ECU_ROOT}/skills/unreal-standards/references/python.md` and finish with step 10. Use steps 4–9 for the default C++ implementation.
4. **Where it goes:** a separate Editor module, such as `<Plugin>Toolsets`, that depends on the plugin's logic module, added with `${ECU_ROOT}/skills/add-module/SKILL.md`. The tools call the plugin's existing logic classes. They don't duplicate logic.
5. **Tests first** (`ecu:ue-test-writer`): call each static tool function directly, with good and bad inputs. Check that errors are clear.
6. Write the code:
   - `U<Name>Toolset final : public UToolsetDefinition`, marked `UCLASS(BlueprintType, Hidden)`.
   - Each tool is a `static` `UFUNCTION(meta = (AICallable, AIAccessMode = "..."), Category = "...")`, with a JavaDoc comment for the tool and each parameter: this is what the agent reads.
   - Inputs are validated: paths must be inside `/Game` or the plugin's content, sizes and counts within limits. Write tools use `FScopedTransaction` and `Modify()`. No shell commands built from parameters.
   - Failures call `UE::ToolsetRegistry::RaiseScriptError(...)` with a message that says what to do next.
   - Register in `StartupModule` with `UToolsetRegistry::RegisterToolsetClass(...)`, and unregister in `ShutdownModule` with `UToolsetRegistry::UnregisterToolsetClass(...)`, both only when `UToolsetRegistry::IsAvailable()`. Use the `PostEngineInit` loading phase, or `FCoreDelegates::OnPostEngineInit`, if the registry isn't ready yet.
7. Dependencies: `ToolsetRegistry` in `Build.cs`, and `ToolsetRegistry` in the `.uplugin` `Plugins` list. Run `node "${ECU_ROOT}/scripts/module-graph.mjs" --path "<pluginDir>"`.
8. Build (`${ECU_ROOT}/skills/build/SKILL.md`). New `UFUNCTION`s always need a full build and an editor restart, so inside the editor this is a handoff.
9. After the editor restarts:
   - run `ModelContextProtocol.RefreshTools` in the editor console if the tools don't show;
   - discard pre-restart descriptions and discover the registered tools and their schemas through the current connection;
   - call one `Read` tool on a test folder;
   - check `LogToolsetRegistry` for warnings.
10. Report: the toolset name, each tool with its access mode, and how an agent finds it.
