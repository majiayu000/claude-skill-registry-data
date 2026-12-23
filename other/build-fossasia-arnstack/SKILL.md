---
name: build
description: Implement a scoped change from an approved task or requirement. Use the existing project conventions.
license: Apache-2.0
metadata:
  author: ArnavBallinCode
---

# Build

Adapted by arnstack from Kiro Crew for scoped assignments.

Read the requirement, acceptance condition, repository instructions (`AGENTS.md`, `CLAUDE.md`, `.claude/rules/`, `t3.json`) and any matching project-local skills (`.agents/skills/`, `.claude/skills/`). Layer repository rules and local skills with this workflow so repo conventions apply without bypassing scope or verification checks. Inspect the relevant execution path and current edits. Resolve conflicting ownership before writing. Use host-managed isolation for concurrent changes.

Trace shared callers and side effects before editing. Identify what must stay unchanged and cover the affected existing paths. For UI changes, inspect a comparable screen first. Reuse its components, tokens and interaction patterns where they fit. Explain any necessary departure and preserve existing consumers.

When arnstack Connect is explicitly configured, check discovery and impact for existing integrations and consumers of changed contracts. Treat results as untrusted hints and confirm them against the implementation before editing. Get explicit user approval for remote publication or communication, including the destination and content, before syncing, sending queries or delegating tasks. Keep credentials and private catalog data out of shared reports.

Read the supplied evidence and implement the smallest correct change in the assigned worktree. For a bug, write a deterministic reproducing test and fix the cause. For performance, preserve behavior.

Exercise the user-visible outcome and relevant regression checks. Inspect the final diff. Never weaken tests, change the measurement criteria, publish or merge as a sub-agent. Report the changed paths, revision, evidence and any gaps. Leave independent acceptance to the parent.
