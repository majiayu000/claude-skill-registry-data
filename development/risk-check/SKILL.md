---
name: risk-check
description: "Answers the project's risk checklist for a change: cost and limits, stored data, permissions, accessibility, messages, secrets and supply chain. Use before or after changing routes, uploads, permissions, deletion, retries, messaging, interface controls, dependencies or deployment."
argument-hint: "[files or change]"
---

Check this change for risks: $ARGUMENTS (if empty, the uncommitted changes and this branch).

1. Read `docs/dev/RISK-CHECKS.md` (or the path in "Project facts"). If there is none, use the headings in
   `${CLAUDE_PLUGIN_ROOT}/references/lenses.md`. Read `OPEN-RISKS.local.md` if it exists.
2. Answer each matching section from the code, with `file:line`. Say which sections you checked and which you skipped.
3. Say whether the change touches or closes an open item.

Change nothing. Findings about unfixed security problems go only into a `*.local.md` file, and only if the owner says so.
