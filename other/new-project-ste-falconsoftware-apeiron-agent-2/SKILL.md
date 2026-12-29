---
name: new-project
description: Create a new Apeiron project and open it
---

Create a new Apeiron project. I may have given a name and a template; ask me for the name if
there is none.

1. Call `editor.context` through the `ngine` MCP server. The first call may start the editor. If a
   project with unsaved changes is open, ask me before you replace it.
   If the answer is `not_entitled`, the editor is not signed in: follow "Sign in" in the
   `apeiron-editor` skill.
2. If I named a template, find its id with `project.templates`. If nothing matches, show me the list.
3. Read `ngine.describe {op:"project.new"}`, then create it: `project.new {name, template}`. Without a
   template pass `empty:true`, or the scene that is open now becomes the new project's level.
4. Call `editor.context` until it says the new project is open.
5. Tell me the project's folder. A new chat or session started in that folder attaches to this editor.
