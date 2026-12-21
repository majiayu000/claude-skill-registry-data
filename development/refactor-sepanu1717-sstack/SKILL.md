---
name: refactor
description: Improve the structure of code without changing its behavior, with tests that pin the behavior first and small steps that each stay green. Use for "clean this up", "split this file", "simplify", "rename", "extract", or moving code between modules.
metadata:
  stage: build
---

# Refactor

The structure changes. The behavior does not. If the cleanup reveals a missing
feature or a real bug, split it out.

1. **Pin the behavior first.** Write a characterization test, snapshot or comparison
   script that captures what the code does today, before any structure moves. A type
   check and lint are not a pin.
2. **Name the missing structure.** Boring code stays when the shape is already clear and
   local. The reshape must delete branches or invalid states, not add indirection.
3. **Name the target shape.** What would the modules, types and calls be if built today?
   If the target crosses a module boundary, open `architect` first.
4. **Subtract before you add.** Delete dead code, collapse one-caller wrappers, drop
   redundant checks and orphan references before introducing the new shape.
5. **Move in small steps,** each keeping the pin green. When an internal API changes,
   move every caller and delete the old one in the same piece of work. Check every
   rename against the actual files: renames miss usages in strings, docs and config.
6. **Prove behavior is unchanged** on the real artifact: compare old and new output,
   replay saved input, or run the app with `drive-app`.
7. **Confirm it was worth it.** If the diff does not lower the load on a reader
   somewhere, revert it.

Public APIs, stored data and wire formats have outside users. Changing them is not a
refactor. Take it to `sdd-specify`.

## Output

What changed in the structure, the pin you held it against, the proof of equal
behavior, what got simpler, and what you reverted.
