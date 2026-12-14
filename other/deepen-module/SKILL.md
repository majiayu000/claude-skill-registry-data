---
name: deepen-module
description: "Align: use when a person wants to design a module's interface or rework one whose callers know too much about it. Produces a module document in aiview: how callers use it, its entry point, the gap from today."
---

**The goal is to hide accidental complexity**: the codebase knows the module's entry and nothing behind it, as if it were an unpublished package. A **building block** (one job, several callers, built into other modules) has no document of its own, but its entry meets the same rule.

**One `module` document per module, from the first finding, never in chat**: through the `aiview` skill, kind `module`, `YYYY-MM-DD-<module>.module.md`, tagged the module, in the plan's group when a plan waits on it.

1. **Today** (an existing module): its actual boundaries first, its files wherever they are, its callers, its dependencies on the application. A new module starts at 2.
2. **Usage**: the complete code a caller writes, or a component's tag with its inputs and outputs; the caller's intent only, no wiring, ordering, configuration or internals.
3. **The entry**: one public entry point per case the callers are in, written as signatures; callers bound by different rules get an entry each, over a core they cannot import. An option that picks the mode hides which rules apply.
4. **Outside**: what stays in the project, its data and the one binding that passes the project's names in.
5. **The conditions**, each marked held or broken today: all access through the entry; no import from the application, collaborators passed in (for a building block or infrastructure); no environment or global state read; every project-specific name an option with a working default; tuning numbers named once in a constants file beside the entry; tests through the entry only, and a boundary test enforcing these.
6. **The gap**: exports, imports and every caller that changes; drawn before and after (the `write-diagrams` skill).
7. **Open decisions**, numbered, each with options and a recommendation, resolved through the `interview` skill into the sections they change. Challenge every export: name the caller that needs it, or it stays inside; an option nobody passes is surface.
8. **Agreed** when the list is empty and the person says so: dated, the entry frozen, a later change a new decision. **The rework is a task** that quotes the agreed entry word for word.

Sections marked provisional while an open decision could change them.
