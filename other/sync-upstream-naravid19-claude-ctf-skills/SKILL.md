---
name: sync-upstream
description: Bring upstream ljagiello/ctf-skills changes into this repository with scripts/sync_upstream.py, from plan to pull request. Use when the weekly "Upstream sync:" issue opens, when asked to sync or update from upstream, or when reference/ctf-skills has new commits.
---

# Sync upstream

The full skill is at `.agents/skills/sync-upstream/SKILL.md`. Read that file and follow it.

The skill has a single copy in `.agents/skills/`, which Antigravity reads. Claude Code reads `.claude/skills/`, so this stub points it to that copy ([ADR 0005](../../../docs/adr/0005-dual-target-harness.md)).
