---
name: debug-and-fix
description: "Use when the user asks to diagnose a concrete symptom or CI failure, apply a scoped fix, and verify a regression check. Do NOT use when the request is diagnosis-only, the failure is unconfirmed, or the task is new feature delivery. 中文触发：诊断具体故障并完成范围受限的隔离修复"
---

## Permissions

Read: authorized-scope only | Write: authorized-scope only | Shell: authorized-scope only | Network: prohibited | Destructive: prohibited.
These limits do not grant authorization. Follow the user's scope and the stricter Skill instructions, including all conditions on temporary artifact exceptions.

## Execution Contract

Mode: `standard` (bounded implicit invocation allowed). Stay within this Skill's scope and pause for new material decisions or authorization.
For a human-only blocker, give the location, action, success signal and resume step. Never ask for secret values or assume completion.
Always reply, ask clarifying questions, and write human-facing summaries in the user's language (e.g., Simplified Chinese when the user writes in Chinese), while keeping code, file paths, identifiers, and CLI commands exact.
Use `audit` for high-risk work. Read `references/execution-modes.en.md` when mode selection is unclear.

# Debug and Fix

Load the [guarded workflow](references/guarded-workflow.en.md). Follow Scan, Scope Gate, Isolated Fix and Independent Verify in one run. Stop a dependent stage only for missing authorization, an unresolved risk or unusable evidence.

During Scan, trace the symptom or first credible CI failure to a falsifiable root cause using logs, code and safe reproduction. A suspected cause does not authorize a fix. Identify a regression test that fails on the defect and passes after the fix. If existing coverage cannot catch the defect, agree the test path at the Scope Gate and add one focused regression test in the candidate.

Use the [workspace checklist](references/user-workspace-safety.en.md) and inspect only matching sections of the [language safety index](references/language-security-boundaries.en.md). Reuse the authorization already given. A clean worktree and a confirmed low-risk local fix can use the regular scoped edit and direct regression check. Use the isolation and snapshot rules when user edits or material scope risks are present. Conclude with the fix, observed check and any verification gap. Include a receipt when requested or emitted by Hooks.

## Output Contract

Report what changed, the actual check and result, and remaining gaps. Include the isolated worktree or patch location when used and the PR receipt when requested or emitted by Hooks.
