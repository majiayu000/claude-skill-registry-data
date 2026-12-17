---
name: project-operations
description: "Invoke with: the project operation to perform."
license: MIT
---

# Project Operations

> Invoke with: the project operation to perform.

## Definition of done

- project frontmatter validates against the contract
- work-tracking state (planned, active, archived) is consistent

Read the matching reference before changing a project. Lifecycle and work tracking are binding; documents and operations use the specific reference that matches the request.

- Start with [project-frontmatter-contract.md](references/project-frontmatter-contract.md) for structural changes. The project list and identity map are private; ask for them rather than guessing a project's name or owner.
- Use [work-tracking.md](references/work-tracking.md) for planned, active, and archived change work.
- Use the `write-docs` skill for project documentation and PRDs, and `copy` for emails and marketing copy. Keep lifecycle and operational decisions here.
- Load operational references only for the requested activity (hiring, onboarding, or metrics).
- Read [canon-principles.md](references/canon-principles.md) before making an operating decision.
