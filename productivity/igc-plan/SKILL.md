---
name: igc-plan
description: "Igotchu: Assess a feature or architectural choice before coding: missing requirements, risks, design fit, and verification plan."
argument-hint: "<feature, task, or architecture question>"
disable-model-invocation: true
---

This command is a thin entry point into the Igotchu skill. All logic, rules and
knowledge live in the core skill so every command shares one context, catalog and evidence model.

SKILL_DIR for this run: `${CLAUDE_PLUGIN_ROOT}/skills/igotchu` (in hosts that do not expand `${CLAUDE_PLUGIN_ROOT}`, resolve the sibling `../igotchu` skill directory in the installed skills root or `skills/igotchu` in the repository).

@${CLAUDE_PLUGIN_ROOT}/skills/igotchu/SKILL.md

Now follow this workflow (and load `references/workflows/architecture.md` if evaluating an architectural trade-off):

@${CLAUDE_PLUGIN_ROOT}/skills/igotchu/references/workflows/plan.md

Request: $ARGUMENTS
