---
name: triage-issues
description: "Triage a repo's whole open GitHub backlog into a saved, ranked and clustered report — every issue read, top claims verified on the up-to-date base, one self-contained task text per cluster, and a delta against the last run. Also answers lookups such as 'what is in C14' or 'show the open clusters'. Never closes, comments on or labels an issue. Use when asked to triage the issues or what to work on next."
---

# triage-issues

Read every open issue, verify what matters, and order the work into one-PR clusters.

Follow `${CLAUDE_PLUGIN_ROOT}/playbooks/triaging-issues.md`. It starts no cycle and writes no state file.

A lookup runs only the playbook's § Lookup.

Report per `${CLAUDE_PLUGIN_ROOT}/references/output.md`.
