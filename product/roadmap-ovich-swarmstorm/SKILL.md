---
name: roadmap
description: "Align: use when a project needs a roadmap above its pieces of work, or it must be redrawn, or someone asks where the project stands. Produces the roadmap of deliverable slots and the technology decisions."
---

**The tool**: `T="npx -y swarmstorm@2"`; Node 22.5 or later.

**The roadmap is the one document above the pieces of work**: what is delivered in what order, what exists for each piece, what must be decided before the next one starts.

- **A slot is something a customer can use or a system that can be deployed**; a screen, a service, a migration or a board is a piece of work under it. **Done when delivered and working**, never when its last plan finished. **An iteration** groups the slots delivered together.
- **A project from scratch starts with one slot, the foundation**: the smallest deployable system the features build on, at the product's own domain, its first piece of work the repository and its conventions file.
- **No big design up front**: the next iteration's slots named precisely, later ones a title, an outcome and a rough list. A slot is split into its pieces of work when the work reaches it.

## The two documents

Through the `aiview` skill, in the product's group (created after the product when none exists); their contents and rows are `references/documents.md`, read before drafting or redrawing either.

- **`YYYY-MM-DD-<project>.roadmap.md`**, kind `roadmap`, kept for the life of the project, opening on its tracker: drawn to the `write-plan` skill's `references/tracker.md` (*Slots*), one subgraph per iteration ("later" for the coarse ones), one node per slot with its state's glyph, dependency edges, the state node. Look at it in aiview after every edit.
- **`foundation.reference.md`**, kind `reference`, undated: the technology decisions, one row each, a code-layout row among them. **A row closes before the slot that needs it starts**, never inside one plan.

## Slots and their state

- **Tag each document of a slot with the slot's slug yourself** (`$T aiview update <doc> --tag <slug>`), at declaration and at every redraw, once the person confirms which slot it serves; a product-level board takes the roadmap's tag.
- **The state is derived from what the tag finds, never typed**: empty, in design (a board, or a plan not yet approved), drawn (prototypes), planned (an approved plan), in progress (a tracker with a ▶), landed (the person's evidence: a URL, a deployment, a customer). In the tracker only in progress is ▶ and only landed ✅.
- **Decisions go through the `interview` skill**, logged in the roadmap: question, options, recommendation, answer as given.

## Declare

1. **Read everything that exists**: the project's documents, its code and conventions file, any register the person names.
2. **Name what is missing**: slots nothing covers (accounts, billing, the foundation), foundation rows no decision covers, unstated dependencies.
3. **Draft both documents whole**, a recommendation with its reason in every open place; give the person the URLs as something to correct.
4. **Interview on the draft**: the iterations' order, each existing piece's slot, the rows the first slot needs; later rows stay open with their slot named. Name and domain rows: the person checks candidates at their registrar first.
5. **Close** on the state node naming the first slot and its next step.

## Redraw

When a slot lands, a plan finishes, a board opens for a slot, or the picture changed: derive every state again (landed only on the person's evidence), tag what is new, split the slot the work reached into pieces of work, ask the rows the next slot needs and hold it while one is open, write what changed and why in the redraw log, and retire the landed slot's groups.

**Status**, read-only in chat: the iteration, the slot in progress, what blocks, the open rows for the slot ahead, the pieces the next slot lacks.
