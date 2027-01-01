---
name: agent-history
description: Audit how long coding agents retain local session history across specified machines and plan or verify a retention change. Use for retention settings and cleanup policies.
license: MIT
metadata:
  author: ArnavBallinCode
---

# Check agent history retention

Start with a read-only inventory. Use the user's retention floor, defaulting to at least six calendar months. List the authorized machines, accounts, agent profiles and installations. Get specific permission for each remote connection or external lookup. Mark unreachable machines and unknown versions as unchecked. Do not install agents or collect conversations.

## Establish the effective policy

1. For each installed agent, such as Claude Code, Codex or Antigravity, identify the version and active configuration paths. Use version-matched help, schemas or documentation to verify setting names, units, defaults, precedence and when cleanup runs. Read only relevant keys. Never guess a common key across agents.
2. Distinguish resumable sessions from shell history, project memory and provider-side retention. Check profile overrides, managed policies, cleanup jobs and size or count limits. A time setting alone cannot guarantee retention under an earlier eviction rule. For day-based settings, cover the longest applicable calendar interval. Preserve longer retention and flag policy conflicts or disabled recording for the user.
3. Return a row per machine and profile with the source, effective limit, evidence, gap, proposed minimal diff and rollback. Redact secrets and unrelated settings. State storage and privacy consequences. Distinguish compliant, shorter, unsupported and unverified cases. A future policy cannot restore missing history.

## Apply only a reviewed change

Require explicit approval of each machine, profile, file and new value before editing. Enabling history, changing managed or cloud settings, exporting data, restarting an agent and deleting history each require separate authorization. Never bypass policy or run cleanup to test retention.

Recheck for intervening edits. Preserve unrelated keys, comments and permissions. Keep a private rollback copy within the approved scope. Validate the syntax and read back the effective setting through the agent where possible. Report pending reloads and unverifiable limits separately from confirmed changes.
