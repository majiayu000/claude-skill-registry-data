---
name: using-zoom
description: "When the user wants to inspect Zoom meetings, cloud recordings, AI meeting summaries, or past participants, or create or update a Zoom meeting, read this before your first Zoom step."
requires_tools: [SearchAppActions, RunAppAction]
---

# Zoom

Use `SearchAppActions` with `app="zoom"` for exact action schemas and `RunAppAction` against the user's connected Zoom account. Never ask for a Zoom access token in chat.

## Common workflows

1. **Schedule and meeting inspection:** Call `get_current_user`, `list_meetings`, and `get_meeting` to inspect upcoming or past meetings and schedules.
2. **Recordings, summaries, and attendance:** Call `list_recordings`, `get_meeting_summary`, and `list_past_participants` to review completed meetings and follow-ups.
3. **Approved meeting changes:** Use `create_meeting` or `update_meeting` only when the user explicitly requests the change; each runs behind an approval card.

## Boundaries

- Reads run immediately without approval.
- Writes (`create_meeting`, `update_meeting`) mutate live meetings visible to participants and always require explicit user approval first.
- Deleting meetings (`delete_meeting`) or cloud recordings is never offered by Atlas.
