---
name: manage-project-tasks-checkpoint
description: >
  Delta of manage-project-tasks for recording durable progress, blocker, and
  live-job checkpoints without losing ownership or faking meaningful activity.
metadata:
  author: Literate AI maintainers <literate-ai-maintainers@users.noreply.github.com>
---

# Checkpoint active task progress

Inherits `skills/agent/manage-project-tasks/SKILL.md`.

1. Checkpoint before long work, at meaningful boundaries, and before stopping:
   - `litai task checkpoint WORK_ID --actor <actor-id> --claim-token <token> --last-action "<action>" --result "<result>" --next-action "<next>" [--artifact-ref <ref>] [--running-job <id:status:backend>]`
2. Record unresolved blockers with `--blocker "<detail>"`. Recording a blocker
   keeps `in_progress` ownership intact and preserves evidence; never drop
   original failure evidence.
3. Do not reset the 72-hour inactivity clock with empty heartbeats: pass
   `--cosmetic` for non-substantive status pings so `last_meaningful_action_at`
   stays accurate.
4. Keep public tracker checkpoints shareable (identities, commit/branch refs,
   summaries, and custody pointers); never post secrets or raw private paths.
5. An observation timeout is not a terminal result and does not justify
   restarting a live job without inspecting its authoritative status.
