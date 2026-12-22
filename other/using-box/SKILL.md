---
name: using-box
description: "When the user wants to browse Box folders, inspect files, search Box content, read or post file comments, create folders, or create shared links, read this before your first Box step."
requires_tools: [SearchAppActions, RunAppAction]
---

# Box

Use `SearchAppActions` with `app="box"` for exact action schemas and `RunAppAction` against the user's connected Box account. Never ask for a Box access token in chat.

## Common workflows

1. **Browse folders and metadata:** Call `get_current_user`, `list_folder_items` (folder `"0"` is the root folder), `get_folder`, and `get_file` to locate documents and inspect details.
2. **Search and review comments:** Call `search_content` with keywords or ancestor folder IDs, and `list_file_comments` to read existing discussion on a file.
3. **Approved Box changes:** Use `create_folder`, `create_comment`, or `create_shared_link` only when the user explicitly requests the change; each runs behind an approval card.

## Boundaries

- Reads run immediately without approval.
- Writes (`create_folder`, `create_comment`, `create_shared_link`) create or share content visible to others and always require explicit user approval first.
