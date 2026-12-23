---
name: manage-project-tasks-recovery
description: >
  Delta of manage-project-tasks for 24-hour attention flags, 72-hour explicit
  stale-claim reclaim, clock uncertainty handling, and crash recovery.
metadata:
  author: Literate AI maintainers <literate-ai-maintainers@users.noreply.github.com>
---

# Recover stale or interrupted tasks

Inherits `skills/agent/manage-project-tasks/SKILL.md`.

1. Inspect stale or uncertain tasks read-only:
   - `litai task stale`
   - `litai task show WORK_ID`
2. Freshness thresholds are exact:
   - **24 hours** without a task update sets a yellow attention flag (`yellow-24h`)
     on active (`unclaimed` or `in_progress`) tasks only. It never transfers
     ownership and never applies to completed tasks.
   - **72 hours** without meaningful action makes a claimed task eligible for
     explicit reclaim (`reclaim-eligible-72h`). Missing, uncertain, or
     future-dated timestamps report `uncertain-clock` and never authorize expiry.
3. Before running `litai task reclaim`, read the latest events and checkpoint,
   inspect any referenced live jobs via their authoritative status, and confirm
   no concurrent owner activity occurred:
   - `litai task reclaim WORK_ID --actor <actor-id> --observed-generation <g> --observed-claim-generation <cg> --observed-last-meaningful-action-at <iso> [--inspected-live-jobs]`
4. Reclaim preserves the prior owner and checkpoint, invalidates the old claim
   token, and increments `claim_generation` to return the task to `unclaimed`.
   It never kills processes, deletes worktrees, or discards dirty changes.
   A late or recovering prior worker must verify ownership and stand down on
   `task.claim_token_stale`.
5. The next claimant inspects the retained checkpoint and runs `litai task claim`
   before resuming work.
