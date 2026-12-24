---
description: Review existing Blueprint graphs and call paths read-only. Independently review Unreal C++ and plugin changes against standards and security rules, then fix findings until no CRITICAL or HIGH remain.
argument-hint: "[base branch or files to review]"
---

# Review

Scope: `$ARGUMENTS`.

For read-only inspection of an existing gameplay Blueprint, including native callers and reflected functions, use `${ECU_ROOT}/skills/unreal-standards/references/blueprints.md`. If the guide is unavailable, use supplied evidence only and flag the gap. Stop after reporting findings, even when given C++ code as evidence. Continue below only for a separately requested C++ or plugin change review.

For C++ Render Dependency Graph (RDG) passes or global compute shaders, read `${ECU_ROOT}/skills/unreal-standards/references/rdg-shaders.md`. For diagnosis or a supplied-record review, use supplied evidence only and stop before project scans, editor discovery, execution or changes. If the guide is missing, flag the gap and stop. Continue below only for an explicitly requested source review.

For Unreal PCG C++ elements or PCG graph review, read `${ECU_ROOT}/skills/unreal-standards/references/pcg.md`. For graph diagnosis use supplied evidence only and stop before editor discovery, diffs or fixes. If unavailable, flag the gap and stop. Continue below for an explicitly requested code review.

For Game Features or Modular Gameplay, read `${ECU_ROOT}/skills/unreal-standards/references/game-features.md`. For diagnosis or a supplied-record review, use supplied evidence only and stop before scans, editor discovery or changes. If the guide is missing, flag the gap and stop. Continue below only for an explicitly requested source review.

For Mass Entity (MassEntity) processors, Actor synchronization with Mass or Smart Object slots, read `${ECU_ROOT}/skills/unreal-standards/references/mass-entity.md`. For diagnosis or a supplied-record review, use supplied evidence only and stop before scans, editor discovery or changes. If the guide is missing, flag the gap and stop. Continue below only for an explicitly requested source review.

For C++ review with an empty scope, review uncommitted changes plus commits not on the main branch.

1. Collect the change: `git diff` (and `git diff <base>...HEAD` if a base was given). Include staged changes and relevant untracked paths. Supply the changed paths and scope so the reviewer can read current files directly. Share missing content only when inaccessible.
2. Launch the `ecu:ue-cpp-reviewer` agent with:
   - the list of changed files;
   - the goal of the change in one or two sentences;
   - paths to the plugin's `.uplugin` and relevant `Build.cs` files;
   - the relevant dependencies and findings from the current project graph. If scope, descriptors, module layout or build rules changed or the graph is missing, run `node "${ECU_ROOT}/scripts/module-graph.mjs" --path <projectDir>`, the module dependency check;
   - For public, reflected or cross-module changes compare the plan with the actual diff. Include new consumers and removed edges from the earlier graph when available. Flag missing coverage. Check affected data with `/ecu:validate-content` within the agreed scope.
   - the current `engineDir` (if missing or stale, use `node "${ECU_ROOT}/scripts/ue-env.mjs"`) to check engine headers. The reviewer has no shell.

   Don't pass your own opinion of the code, because the review must be independent.
3. If the change touches files, processes, network, the MCP server, Python execution, secrets or settings, ask the same agent for a separate security pass against `${ECU_ROOT}/skills/unreal-standards/references/security.md`.
4. Fix every CRITICAL and HIGH finding, and the cheap MEDIUM ones. List LOW (style) findings for the user, but don't churn the code for them unless asked. If you disagree with a finding, say why, rather than ignoring it.
5. **Verify once.** For unchanged inputs, reuse successful evidence from this task. Run missing or stale checks with the `build` and `test` skills. Match all inputs including uncommitted edits, target, platform, configuration, loaded binaries, test scope and relevant editor state. A commit ID alone is insufficient. Honor explicit fresh runs and keep packaging and post-restart checks. During pre-build review inside Unreal Assistant, return pending checks after reviewing fixes. The caller owns the handoff. For standalone review use the build skill for any required handoff.
   - On handoff, match the operation ID, input digest and products using the build skill's `--status`. Require a fresh process and loaded path evidence after restart. Compare expected test names against the new report. Keep partial runs pending.
   - After fixes, independently review changes again. Unless awaiting handoff, rebuild and retest affected behavior and repeat affected editor checks. Stop after a clean round without further edits or after three rounds. Report unresolved findings and unverified checks.
6. Report the findings table (severity · file:line · issue · fix · status) and the verdict: **APPROVE** (no CRITICAL or HIGH), **WARN** (HIGH remain) or **BLOCK** (CRITICAL remain).
