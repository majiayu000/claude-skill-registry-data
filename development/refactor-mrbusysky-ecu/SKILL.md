---
description: Restructure Unreal C++ without changing what it does - tests green first, small steps with a build and test after each, CoreRedirects for renamed reflected code, then review. Use for moving logic out of Actors or widgets, splitting files or functions, or renaming.
argument-hint: "<what to restructure, and why>"
---

# Refactor (behavior stays the same)

Goal: `$ARGUMENTS`

1. **Plan it first.** Follow `${ECU_ROOT}/skills/plan/SKILL.md`, and wait for the user's OK. The plan lists every rename and move.
2. **Get a safety net.**
   - Build, and run all of the plugin's tests. **They must pass before you start.** If some fail already, stop and report them, because a refactor can't be judged against a broken base.
   - If the code you will touch has no tests, add characterization tests that pin what it does today (`ecu:ue-test-writer`). See them pass.
3. **Check what depends on it.** Run `node "${ECU_ROOT}/scripts/reflected-symbols.mjs" --path <module folder>`. For every reflected symbol you will rename, move or remove, note its "used outside C++" reasons:
   - **Saved in assets**, or **Blueprint**: renaming needs a CoreRedirect. Removing it needs proof that no asset uses it (see the `refactor-clean` skill).
   - **Config**: also update the matching `.ini` keys.
   - Preserve the planned consumer list across moves. Compare both graphs after dependency changes. Cover affected consumers alongside the original suite.
   - **Console command**: tell the user the command name changes.
   - **Delegate binding by name**: search the code for the old name in `AddDynamic`, `BindUFunction` and `FName` strings.
   **Inside the editor** (`inEditor: true` from `ue-env`): renames and moves of reflected code need full builds, and each full build is a handoff that ends the session. Suggest running the refactor from a terminal session. If the user stays in the panel, group the steps so one handoff covers them, and use Live Coding for steps that only change function bodies.
4. **Change in small steps.** One move or rename per step. After each step, build and run the tests. If a test fails, undo or fix that step before going on. Never change behavior and structure in the same step.
5. **Rename reflected code with its redirect, in the same step.** Assets loaded without the redirect lose their class or property values, and if they are then saved, that data is gone for good. So for each reflected rename or move:
   1. Get the redirect line, **before** any build, test run or editor launch:

      ```text
      node "${ECU_ROOT}/scripts/core-redirect.mjs" --kind <kind> --module <Module> --old <Old> --new <New> [--owner <Class|Struct|Enum>] [--new-module <Module>] [--plugin <PluginName>]
      ```

   2. Ask the user where it goes:
      - the plugin's own `Config/Default<Plugin>.ini`, for code the plugin owns and shares with other projects; or
      - the project's `Config/DefaultEngine.ini`.

      Add it under `[CoreRedirects]`.
   3. Make the rename in code. Then build and run the tests.
   4. In a fresh process load a preserved consumer saved before the rename. Use available Unreal MCP tools or an existing read-only test. Compare its resolved type, references and non-default values with the baseline. Check for redirect warnings and verify original package hashes. A loaded object with reset values fails the check.
   5. **Don't save any assets until that check passes.** Tell the user the same.

   The kinds are `class`, `interface`, `struct`, `enum`, `enum-value`, `property` and `function`. Use `--new-module` for type moves only. Member and enum value redirects require the declaring `--owner`. Plan an owner move separately and verify its destination before combining changes. For a dynamic delegate (kind `delegate` in the symbol list), there is no ready-made redirect. Ask the user before renaming it.
6. **Typical moves toward UE6-friendly code** (`${ECU_ROOT}/skills/unreal-standards/references/ue6-readiness.md`):
   - Move computation out of Actors, Components and widgets into a namespace, an `F` class or a subsystem.
   - Leave the adapter calling the new code.
   - Point the tests at the new code.

   **Typical moves toward modular code** (`${ECU_ROOT}/skills/unreal-standards/references/modularity.md`):
   - split a class that does several jobs;
   - break up `Utils`/`Helpers` files by what each piece does;
   - regroup files into feature folders;
   - break a module cycle by moving shared code down a layer, or by replacing one direction with a delegate or interface. Run `module-graph.mjs` before and after.
7. **Review** (`${ECU_ROOT}/skills/review/SKILL.md`), and tell the reviewer that behavior must not change.
8. **Report:**
   - what moved where;
   - the redirects added;
   - the test results before and after (the same tests, all passing);
   - anything left for later.

   If asked to commit, use `refactor: <what changed>`.
