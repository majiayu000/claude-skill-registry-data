---
description: Diagnose an existing Unreal packaging or cooking failure from supplied AutomationTool (UAT) and cook logs. Read-only.
argument-hint: "<question>"
---

# Diagnose a packaging failure

Question — `$ARGUMENTS`

For a failed UAT run, read **Diagnose an existing run** under **Game packaging** in `${ECU_ROOT}/skills/unreal-standards/references/build-and-test.md` before answering. If the cook log reports a missing package, also read **Trace a missing asset** in `${ECU_ROOT}/skills/unreal-standards/references/engine-practices.md` and apply its failed-cook guidance.

Use only the supplied records for the diagnosis. Separate confirmed events from unknowns. If guidance is unavailable, state the gap. Stop before project or editor discovery, changes, cache cleanup, rebuilding, cooking, launching or retrying.

For missing content in an existing build without a failed UAT run, use the existing missing-asset diagnosis instead.
