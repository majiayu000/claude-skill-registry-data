---
name: issues
description: Draft, split, and publish outcome-focused Specs, Tickets, and issues. Use when creating, editing, splitting, triaging, or closing issues or managing a backlog.
---

- **Repository conventions.** Read `CONTRIBUTING.md` before drafting or publishing so issue templates, native types, live labels, milestones, hierarchy links, comment or edit rules, and repository issue tooling match the project.
- **Outcome and external-contract boundary.** Separate durable issue definitions from execution planning.
  - **Include.** Concrete user or system problem, observable expected outcomes, verifiable acceptance criteria, explicit non-goals, and hard external contracts such as public CLI flags, routes, status codes, schema compatibility, or invariants.
  - **Defer to execution.** Leave out internal file paths, module or helper names, internal data structures, step-by-step code recipes, and standard lint, test, or build checks covered by `TESTING.md` or `CODING_STANDARDS.md`.
- **Vertical slicing and backlog hygiene.**
  - Split multi-part Specs into small, independently verifiable vertical Tickets across affected layers rather than horizontal database, API, and UI layers. Size each Ticket for one bounded change with explicit blocking edges where order matters, and use expand, migrate in bounded batches, and contract for wide refactors.
  - Inspect live repository labels and assign matching labels per Ticket. Assign milestones only to committed Now or planned Next release Specs; leave exploratory ideas and backlog items unmilestoned.
  - Prune duplicate, superseded, or low-value issues during triage, and pair feature work with targeted reliability, toil-reduction, and codebase-ergonomics slices.
- **Fallback structure.** When the repository defines no templates, keep only sections that add value:
  - **Spec.** `Overview and problem`, `Expected outcome and acceptance criteria`, and optional `Scope and boundaries`.
  - **Ticket.** Optional `Problem`, `Expected outcome`, and `Acceptance criteria`.
- **Preview and confirmation.**
  - Keep the issue tracker read-only until the user explicitly confirms planned creates, edits, links, comments, status updates, or closures.
  - For a single issue edit inside another workflow, preview the exact changes inline in that workflow's summary; for multi-issue batches or standalone tracker writes, read [`references/preview.md`](references/preview.md).
- **Publish and local fallback.**
  - After explicit confirmation, create Specs before child Tickets and blockers before blocked issues using the repository conventions above and native sub-issue and blocking links, then post the created or updated links.
  - When requested or when no GitHub remote is configured, write numbered files under `.scratch/<feature-slug>/issues/<NN>-<slug>.md` instead and post their paths.
