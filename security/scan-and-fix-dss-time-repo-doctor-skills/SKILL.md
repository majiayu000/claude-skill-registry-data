---
name: scan-and-fix
description: "Use when the user asks to scan an existing repository and fix a confirmed issue in one workflow. Do NOT use when the user requests a read-only health report, a known one-file fix without a scan, or a new feature. 中文触发：扫描仓库问题并验证一个范围受限的隔离修复"
---

## Permissions

Read: authorized-scope only | Write: authorized-scope only | Shell: authorized-scope only | Network: prohibited | Destructive: prohibited.
These limits do not grant authorization. Follow the user's scope and the stricter Skill instructions, including all conditions on temporary artifact exceptions.

## Execution Contract

Mode: `standard` (bounded implicit invocation allowed). Stay within this Skill's scope and pause for new material decisions or authorization.
For a human-only blocker, give the location, action, success signal and resume step. Never ask for secret values or assume completion.
Always reply, ask clarifying questions, and write human-facing summaries in the user's language (e.g., Simplified Chinese when the user writes in Chinese), while keeping code, file paths, identifiers, and CLI commands exact.
Use `audit` for high-risk work. Read `references/execution-modes.en.md` when mode selection is unclear.

# Scan and Fix

Load the [guarded workflow](references/guarded-workflow.en.md). Follow Scan, Scope Gate, Isolated Fix and Independent Verify in one run. Stop a dependent stage only for missing authorization, an unresolved risk or unusable evidence.

During Scan, perform a read-only repository scan. Rank observed issues by severity and give each a path, evidence, impact and proposed scope. Keep suspected issues out of the automatic selection.

Use the [workspace checklist](references/user-workspace-safety.en.md) and inspect only matching sections of the [language safety index](references/language-security-boundaries.en.md). Use the locked scope for the isolated fix. Run the independent verification stage and produce a PR receipt from observed results. Keep worktree paths, changed files and any remaining limitations explicit.

## Output Contract

Report findings by severity, the selected issue and authorized paths, the isolated worktree and patch summary, the actual verification command and result, Change Guard findings, the PR receipt path, and any blocked or unverified work.
