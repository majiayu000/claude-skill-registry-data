---
description: Clean up Unreal C++ safely - find dead code, unused includes and Build.cs dependencies, duplicates and leftover debug output, and remove them one at a time with a build and test after each. Knows that reflected code can be used by assets, Blueprints and config even when no C++ calls it.
argument-hint: "[plugin or module folder]"
---

# Clean up

Scope: `$ARGUMENTS`. If it's empty, use the plugin you're working on. Ask if there are several.

The rule: **remove nothing that might be used.** In Unreal, "no C++ calls it" does not mean "unused".

For a question about Blueprint use of a reflected symbol, start with a read-only assessment using `${ECU_ROOT}/skills/unreal-standards/references/blueprints.md`. If the guide is unavailable, use supplied evidence only. If coverage is incomplete, keep the symbol. Stop before the build for an inquiry or unresolved use. Never bypass a filter or start indexing to settle it.

## 1. Safety net

Build, and run the scope's tests. They must pass before you start. If they don't, stop and report.

## 2. Find candidates (read-only)

1. Run `node "${ECU_ROOT}/scripts/reflected-symbols.mjs" --path <scope>`. Every symbol it lists can be used outside C++.
2. Collect candidates. Each one gets an evidence line:
   - **Dead plain C++.** Functions, classes and files with no references. Search the whole project, including other plugins, for the name.
   - **Dead reflected code.** Only when **every** "used outside C++" reason has been checked. A symbol the script didn't list counts as *unknown*, not unused: the parser is heuristic.
     - *Classes and subclasses*: inspect the relevant assets and referencers, including unloaded packages and derived classes. Record the limits of the inventory.
     - *Structs and enums*: inspect embedded uses such as DataTable row structures, nested properties, serialized enum values and config. Class filtering alone misses these consumers. Keep the symbol when coverage is incomplete.
     - *Functions and properties*: asset references don't show Blueprint calls or saved property values. Both of these must hold:
       1. "Find in Blueprints" (with all Blueprints indexed) finds no use of the name;
       2. no asset of the owning class or any subclass exists.

       If the MCP can't run these checks, ask the user to. Until then, the item is **keep (unverified)**.
     - *Blueprint* exposure can be inherited: a class whose parent is Blueprintable (for example any `AActor`) can have Blueprint subclasses even without its own specifier.
     - *Enum values*: assets save them by name, so they need the same checks as properties.
     - *config*: search `Config/*.ini` and the plugin's `Config/` for the class and property names.
     - *console command*: ask the user whether anyone uses the command.
     - *delegate binding by name*: search for the name in `AddDynamic`, `BindUFunction` and `FName` strings.
     - *network RPC*: never remove it without the user's OK.
     - *Details panel button* (`CallInEditor`): ask the user whether anyone uses the button.
   - **Unused includes.** An `#include` whose types and macros the file doesn't use. Prefer forward declarations in headers.
   - **Unused Build.cs dependencies.** A module none of whose headers are included. Grep the engine module's `Public/` folder under `engineDir` if needed. Remove one at a time, because some only show up at link time.
   - **Duplicates.** Two or more blocks of near-identical logic. Extract one plain C++ function (see `ue6-readiness.md`).
   - **Debug leftovers.** `LogTemp`, `AddOnScreenDebugMessage`, `DrawDebug*`, `printf` and commented-out code.
   - **Deprecated APIs** (see coding-standard.md).

## 3. Show the list and wait

Show a table:

| Candidate | Kind | Evidence it's unused | Risk |
| --- | --- | --- | --- |

Mark anything that couldn't be fully checked as **keep (unverified)**. **Ask the user which rows to remove** before changing anything.

## 4. Remove in small steps

One candidate, or one small group of the same kind, per step. After each step, build and run the tests. If anything fails, put that item back and mark it "in use".

**Never delete** a reflected symbol that an asset may use without the user's explicit OK. If they want a *rename* instead, follow the `refactor` skill (CoreRedirects).

## 5. Finish

1. Run the packaging check (`build` with `--package`), because removed includes and dependencies can hide behind unity builds. Add `-DisableUnity` once.
2. Review (`${ECU_ROOT}/skills/review/SKILL.md`).
3. Report:
   - what was removed;
   - what was kept and why;
   - lines removed;
   - test results.

   If asked to commit, use `refactor: remove dead code in <scope>`.
