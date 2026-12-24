---
description: Copy ECU's Unreal standards into this project's .claude/rules/ecu/ as path-scoped rules, so Claude follows them whenever it works on Unreal C++.
disable-model-invocation: true
---

# Install the Unreal rules into this project

Common guidance and the reference index load for Unreal C++, C# and descriptor files. Specialty rules match module, test, editor, platform and service paths. Python and security rules also cover `Content/Python/`. For other layouts, use the index to read applicable guides on demand. Existing installations change only when you rerun the installer.

1. Dry run: `node "${ECU_ROOT}/scripts/install-rules.mjs" --dry-run`. Show the user the target folder and files.
2. Run it without `--dry-run`.
   - If it says rules differ, the user has edited them. Show which files, and **ask before** re-running with `--force`.
   - If it says `upToDate`, there is nothing to do.
3. Ask whether to commit the rules for the team, or keep them personal. If personal, add `.claude/rules/ecu/` to `.git/info/exclude`.
4. Report the files written, and that they apply from the next session. Run this again after updating ECU.
