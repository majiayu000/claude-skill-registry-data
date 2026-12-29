---
name: editor
disable-model-invocation: true
description: Connect to the Apeiron editor and show what it has open (level, play state, selection)
allowed-tools: mcp__plugin_apeiron_ngine__editor_context
---

Connect me to the Apeiron editor for this folder and tell me what it has open.

Where the plugin's live mod runs, it answers `/apeiron:editor` itself before you see this; you are
reading this because it did not (a host without mods, or the mod failed to load). Do the same by hand:

1. Call `editor.context` through THIS plugin's server: the tool named
   `mcp__plugin_apeiron_ngine__editor_context` (or `mcp__plugin_apeiron_ngine__ngine_call` with
   `{op: "editor.context"}`). Never a server with another prefix such as `mcp__ngine__*`: that is a
   second registration of the bridge (usually a project `.mcp.json`) and may point at a stale build.
   This call may start the editor for this folder's project if none is running; I asked for it.
2. Then `scene.selection`.
3. Reply in at most three lines: the level (or "launcher, no project open"), the play state, and what
   is selected, by name. If the answer is `not_entitled`, the editor is not signed in: follow "Sign in" in the
   `apeiron-editor` skill.
   If the editor did not answer, quote the bridge's one-line reason and point me
   at `/apeiron:status`, which checks every link and names the fix.
