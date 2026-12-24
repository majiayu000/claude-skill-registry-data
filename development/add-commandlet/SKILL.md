---
description: Add a commandlet to an Unreal editor plugin - a headless batch job run with UnrealEditor-Cmd -run=<Name>, for CI or large asset jobs, with logic in a testable class.
argument-hint: "<Name> [what the batch job does]"
---

# Add a commandlet

Request: `$ARGUMENTS`

1. Find the plugin's Editor module (run `node "${ECU_ROOT}/scripts/ue-env.mjs"`). Read the "Commandlet" section of `${ECU_ROOT}/skills/unreal-standards/references/editor-extensions.md`.
2. **Agree the interface** with the user, in a few lines:
   - its parameters (`-Folder=/Game/Props -DryRun`);
   - what it changes;
   - what it prints;
   - its exit codes (`0` success, non-zero failure).

   A commandlet that changes assets defaults to a dry run, and only saves with an explicit flag such as `-Save`.
3. **Tests first** (`ecu:ue-test-writer`). Test the job's logic class directly, with parameters parsed into a struct. The commandlet itself only parses parameters, calls the logic and turns the result into an exit code.
4. Write the code:
   - `U<Name>Commandlet final : public UCommandlet`, with `int32 Main(const FString& Params) override`. Keep `Main` under 50 lines.
   - Parse parameters with `FParse::Value` and `FParse::Param`. Reject unknown or missing ones with a clear message and a non-zero exit code.
   - Log with the plugin's log category. Print a summary at the end, such as "12 assets checked, 2 changed".
   - Load only the assets the job needs, through the Asset Registry, and garbage-collect between large batches.
   - Never prompt, never open UI. Commandlets run unattended.
5. Build (`${ECU_ROOT}/skills/build/SKILL.md`). A new class needs a full build: from a terminal or, inside the editor, as a handoff.
6. **Run it** from a terminal: `"<tools.editorCmd>" "<uproject>" -run=<Name> <params> -unattended -nopause -nullrhi`. Try a dry run first, on a test folder. It runs a second editor process, so it isn't run from inside the editor's own session; give the user the command there.
7. Report: the command line, the exit code, the summary line, and the plugin's warnings.
