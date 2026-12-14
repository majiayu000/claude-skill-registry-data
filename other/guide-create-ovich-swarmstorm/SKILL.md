---
name: guide-create
description: "Align: use when a project needs its own coding guide: a rule for how one kind of code is written, scoped to its files. Produces the project's guide skill. Not for repo-wide conventions (write-conventions)."
---

1. **Settle with the person** what code it governs, what to do while writing, and what ok at merge means.
2. **Write `<repo>/.claude/skills/guide-<name>/SKILL.md`**:
   - frontmatter: `name: guide-<name>`; `description`, the trigger only, with what it covers; `paths`, **required**, globs of the code files it governs, never docs (all code: `["**/*.{ts,tsx,js,py,go,…}"]`).
   - no title, no *Applies* line: the description says it.
   - `## While writing`: 3 to 5 numbered steps, each a bold rule; a skill it hands to, by name alone.
   - `## Ok at merge`: lines a reviewer can check.
3. **Name no file, module or name a glob does not need**: a guide outlives the code that prompted it.
4. **Show the person the file**; done on their yes.
