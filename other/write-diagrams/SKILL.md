---
name: write-diagrams
description: "For agents: use when a document could carry a diagram, or a design question would settle faster shown than said. Picks the diagram that answers the question and keeps it readable. No open question, no diagram."
user-invocable: false
---

**A diagram makes a boundary, an ordering or a dependency visible early enough to argue about cheaply**, and stays as compressed context for the next reader. **`references/diagrams.md` maps each open question to the diagram that answers it**: read it before drawing. No open question, no diagram; two questions, two diagrams.

- **Draw while the question is open**, not only in the final document: the `?` on the contested arrow, then "which of these two?".
- **One diagram per question**; one that restates a paragraph is deleted, and a boundary only described in prose is one nobody checked.
- **A one-line caption above the fence**: its catalog type and the question it answers.
- **Every arrow labelled** with what flows and which way, unless every arrow means the same thing and no node branches.
- **Real names** of services, tables and modules; a box whose responsibility you cannot state in a phrase is deleted.
- **2 to 4 diagrams for a feature**; the full C4 set only for a new system. A changed design updates its diagram in the same edit; a boundary a document depends on and no diagram shows is drawn then.
- **Mermaid in ```mermaid fences**; C4 as `flowchart` with `classDef` (person, system, external), never native `C4Context`.
- **Colours as eight-digit hex, translucent** (`#7f7f7f1a`), never `rgba(...)` (its commas break a `classDef`); meaning carried by colour is in the label too.
- **Look at it in aiview after every edit**: a block that fails shows `mermaid failed`.
