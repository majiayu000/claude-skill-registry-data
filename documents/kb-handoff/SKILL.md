---
name: kb-handoff
description: Record a lesson learned during the work (a decision, a trap solved, a procedure, a change of project state) as a handoff note in the project repository, to be folded into the knowledge base later. Use at the end of a job when you learned something that cannot be derived from the code, or when the user asks to note or pass a lesson to the KB.
---

# kb-handoff

The KB and the wiki are read-only for Codex. Lessons travel through a note in the project repository.

1. Create `docs/kb-handoff/YYYY-MM-DD-<slug>.md` at the root of the current repository
   (today's date, short kebab-case slug).
2. Structure of the note:

   ```markdown
   # <short title>

   Source: Codex CLI, project <repo name>, <date>.

   ## What was learned
   <verified facts, with the commands or files that prove them; keep what you verified
   apart from what is only stated by documentation or third parties>

   ## Scope
   <only this project, or in general? for which versions and environments?>

   ## Where it goes
   <suggested KB or wiki files, e.g. `project-memories/<project>.md`,
   `wiki/projects/<project>.md`, `patterns/patterns.md`>
   ```

3. No secrets, tokens, passwords or personal data in the note.
4. Do not commit or push unless the user asks: the note stays in the working tree.
5. A local Claude Code session folds the note into the KB and the wiki with `/kb-ingest handoff`
   (`/memoteca:kb-ingest handoff` with the plugin).
