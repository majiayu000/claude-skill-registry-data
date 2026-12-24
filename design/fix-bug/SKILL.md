---
description: Diagnose gameplay UI (UMG, Slate, CommonUI), focus, repeated callbacks and stale displays. Trace material appearance, skeletal animation, montages, Gameplay Ability System (GAS) activation, Gameplay Tags, missing or incorrectly loaded assets and gameplay Blueprints (Accessed None, failed casts, unexpected events). For C++ bugs, start with a failing automation test, make the smallest fix, verify and review.
argument-hint: "<what goes wrong, and how to make it happen>"
---

# Fix a bug

Bug: `$ARGUMENTS`

For gameplay UI symptoms in UMG, Slate or CommonUI, follow `${ECU_ROOT}/skills/unreal-standards/references/gameplay-ui.md` for read-only diagnosis. If unavailable, use supplied evidence only and stop. Trace the affected widget instance and stop before tests or fixes. Keep Widget Blueprint graph and designer questions limited to supplied evidence.

For an explicit GAS question or an unresolved ability step in a confirmed GAS call or record (spec, actor info or prediction), follow `${ECU_ROOT}/skills/unreal-standards/references/gameplay-abilities.md` for read-only diagnosis. Only for Gameplay Tag comparisons, including outside GAS, use `${ECU_ROOT}/skills/unreal-standards/references/gameplay-tags.md`. If a required guide is unavailable, use supplied evidence only and stop. Report the first gap and stop before tests or fixes.

For an Animation Blueprint pose, skeletal motion, montage playback or an animation notify, follow `${ECU_ROOT}/skills/unreal-standards/references/gameplay-animation.md` for a read-only trace, including after confirmed playback initiated by GAS. Use supplied evidence only and stop before editor discovery or live graph export. If the guide is unavailable, explain the gap and stop. Report what is known and stop before tests or fixes. Keep asset loading and gameplay callers on their own routes.

For the appearance of a loaded material, trace its mesh slot, material instance or graph with `${ECU_ROOT}/skills/unreal-standards/references/materials.md`. Use supplied evidence only and stop before editor discovery, tests or fixes. If the guide is unavailable, explain the gap and stop. Keep asset loading, Niagara emitter visibility and Blueprint caller failures on their own routes.

For empty, inconsistent or costly PCG graph output, follow `${ECU_ROOT}/skills/unreal-standards/references/pcg.md`. Use supplied evidence only and stop before editor discovery, regeneration, tests or fixes. If unavailable, flag the gap and stop.

To diagnose an existing gameplay Blueprint, including a Blueprint compiler message, follow `${ECU_ROOT}/skills/unreal-standards/references/blueprints.md`. Keep diagnosis read-only. If the guide is unavailable, use supplied evidence only and flag the gap. Stop after diagnosis without generating tests, compiling or editing. Continue below only for a requested C++ fix.

For missing or incorrectly loaded assets, follow **Trace a missing asset** in `${ECU_ROOT}/skills/unreal-standards/references/engine-practices.md`. Keep diagnosis read-only and stop before tests or fixes. If unavailable, use supplied evidence only and state the gap.

For Enhanced Input errors at startup or after respawn, remapping or menu changes, trace the failing layer with `${ECU_ROOT}/skills/unreal-standards/references/enhanced-input.md`.

For a lost checkpoint or failed save, preserve the original and reproduce on a copy using `${ECU_ROOT}/skills/unreal-standards/references/save-games.md`.

For stalled NPCs, trace the active decision and path with `${ECU_ROOT}/skills/unreal-standards/references/npc-ai.md`. For missing or lingering Niagara effects, use `${ECU_ROOT}/skills/unreal-standards/references/niagara.md`.

1. **Understand it.** You need three things: what happens, what should happen, and the steps that make it happen. If the steps are missing, ask for them, or read the log (`Saved/Logs/<Project>.log`) and the code to work them out. Say clearly what you are assuming.
2. **Find the cause.** Read the code path. Use the Unreal MCP only to look at the editor (follow `${ECU_ROOT}/skills/unreal-mcp/SKILL.md`), never to change content while investigating. State the cause in one or two sentences before writing any fix.
3. **Reproduce it as a test.** Use `ecu:ue-test-writer` to write an automation test that shows the bug: `<Plugin>.<Module>.<Feature>.<Bug>`.
   - Build, run it (`${ECU_ROOT}/skills/test/SKILL.md`), and **see it fail for the reason you stated**.
   - If you can't make a test fail, say why, and agree another check with the user before fixing.
4. **Fix it.**
   - Make the smallest change that removes the cause, not the symptom. Don't refactor at the same time.
   - If the fix belongs in an Actor, Component or widget, check whether the logic should move into plain C++ (see `${ECU_ROOT}/skills/unreal-standards/references/ue6-readiness.md`). If it should, suggest that as a separate refactor.
5. **Prove it.** Rebuild after the fix and run the plugin suite (`<PluginName>.`). Confirm the exact regression ran and passed in the fresh report. If absent, run it explicitly and investigate the coverage gap. A partial suite cannot establish a pass. Check the editor log for new errors.
6. **Review** (`${ECU_ROOT}/skills/review/SKILL.md`), and fix any CRITICAL or HIGH findings.
7. **Report:**
   - the cause;
   - the fix (files and lines);
   - the test that now guards it;
   - anything related that you noticed but didn't change.

   If asked to commit, use `fix: <what was wrong>`.
