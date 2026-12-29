---
name: launch
description: Start (or attach to) the Apeiron editor for the current folder's project
---

Make sure an Apeiron editor is running for the project in this session's folder. I may have
named another folder.

1. Run `ngine mcp list`, alone. If an editor already has the project open, report its port and stop. Never
   start a second editor for a project that already has one.
2. Otherwise call `editor.context` through the `ngine` MCP server. The first call starts the editor for
   this folder's project, and it closes when this session ends. While it opens, wait and call again.
3. If I named another folder, open it with `project.open` (ask first if the open project has unsaved
   changes).
4. Report what `editor.context` returns. If the answer is `not_entitled`, the editor is not signed in:
   follow "Sign in" in the `apeiron-editor` skill.
   If the editor did not start, quote the reason and follow the `status` skill.
