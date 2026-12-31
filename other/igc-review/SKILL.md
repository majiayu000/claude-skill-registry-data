---
name: igc-review
description: "Igotchu: Review current changes (working tree, staged, or a branch) against the project baseline in architectural context."
argument-hint: "[--staged | --base <ref> | files]"
disable-model-invocation: true
---

This command is a thin entry point into the Igotchu skill. All logic, rules and
knowledge live in the core skill so every command shares one context, catalog and evidence model.

SKILL_DIR for this run: `${CLAUDE_PLUGIN_ROOT}/skills/igotchu` (in hosts that do not expand `${CLAUDE_PLUGIN_ROOT}`, resolve the sibling `../igotchu` skill directory in the installed skills root or `skills/igotchu` in the repository).

@${CLAUDE_PLUGIN_ROOT}/skills/igotchu/SKILL.md

Now follow this workflow exactly:

@${CLAUDE_PLUGIN_ROOT}/skills/igotchu/references/workflows/review.md

Request: $ARGUMENTS
