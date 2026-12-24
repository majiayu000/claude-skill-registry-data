---
description: Run a plugin's Unreal automation tests - in the open editor through the Unreal MCP, or headless with UnrealEditor-Cmd - and report each result.
argument-hint: "[test filter, e.g. MyTool or MyTool.Editor.Naming]"
---

# Run automation tests

For CQTest design or review alone, read **CQTest fixtures** in `${ECU_ROOT}/skills/unreal-standards/references/build-and-test.md` for the Editor build gate, per-method lifecycle and evidence report. Stop before discovery or execution. Even in an outline, report build, discovery, execution and packaged dependency exclusion separately. Mark each missing result unverified.

Filter: `$ARGUMENTS`. If it's empty, use the plugin's name, from the plugin you're working on or the only plugin under `Plugins/`.

Map affected consumers to known checks. Preserve the requested suite. Report gaps without guessing filters. Reuse matching evidence for unchanged inputs.

For multiplayer runs, use **Multiplayer evidence** in `${ECU_ROOT}/skills/unreal-standards/references/networking.md`. Check each requested role and distinguish editor runs from packaged builds.

For a requested playthrough, follow **Playable session** in `${ECU_ROOT}/skills/unreal-standards/references/build-and-test.md`. Use the agreed test target and disposable profile. Report the playthrough separately from automation coverage. Do not package a game implicitly.

1. Reuse current project, engine, configuration and host facts or run `node "${ECU_ROOT}/scripts/ue-env.mjs"`.
2. **Editor open:** use the automation toolset per `${ECU_ROOT}/skills/unreal-mcp/SKILL.md`. If disconnected, report the gap. Confirm the live schema and controller state.
   - Reuse completed discovery. UE 5.9 marks `DiscoverTests` as a write. A read-only request stops if the required discovery is missing. For an authorized run initialize once if needed. Avoid forced rediscovery without evidence of changed registrations.
   - `ListTests` uses a substring for `nameFilter`. Compare `returned` with `total`, resolve truncation and match exact paths or the requested suite boundary. Never run every substring match. Keep expected registrations separate from the requested run.
   - Before starting, check `GetTestStatus` when available. If `Running`, preserve the active run. UE 5.9 `RunTests` can stop it. Start only on an idle, ready controller with the authorized full paths in `testNames`. A listing request ends before execution.
   - Reuse the completed response. Use `GetTestResults` only for missing details and match it to this run. A previous result or an empty list before discovery proves no pass.
3. **Editor closed:** run `node "${ECU_ROOT}/scripts/run-tests.mjs" --filter <filter>` in the background. Add `--expected <file.json>` with an independently reviewed JSON array of full paths for the requested run, e.g. `["MyTool.Editor.Naming"]`. Keep MCP regex anchors out of CLI filters. Wait for its JSON. If missing, check this run in `Saved/Logs/<Project>.log`.
4. **Report** a table of test name, result and the first error line. Give counts for passed, failed and not run. Use a fresh folder for each `--report`. Check the process exit code and the requested tests. Empty, partial, stale or unreadable results and abnormal editor exits cannot establish a pass.
5. **For failures:** fix the code, not the test, unless the test is wrong, and say which. If a test passes but has never failed (it was written after the code), say so.

Verify each expected full path appears once. Report missing, duplicate or unexpected results as incomplete. Without an expected list, label coverage unknown. A focused run establishes only those cases. Verify interactive behavior separately.

Classify automation messages by event type and log lines by their severity field. A warning can contain the word `Error:` in its message. Preserve that warning separately. A real error event contradicts a reported success.
