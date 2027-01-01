---
name: leo-domain-modeling
description: Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a CONTEXT.md, or recording or editing an ADR.
---

# Domain Modeling

**Adapted from:** MattPocock `domain-modeling` (MIT, https://github.com/mattpocock/skills).

**Adapter:** read `.agents/leo.md` first; if it is missing, run `leo-setup`. `domain-terms` is the glossary file (default `CONTEXT.md`); `adr-dir` is the ADR directory (default `docs/adr/`). Below, `CONTEXT.md` and `docs/adr/` stand for those two values.

Use this skill when you are changing the domain model: challenging terms, inventing edge-case scenarios, and writing the glossary and decisions down the moment they crystallise. Merely reading `CONTEXT.md` for vocabulary does not need it.

## File structure

Most repos have a single context: `CONTEXT.md` at the root and ADRs in `docs/adr/` (for example `0001-event-sourced-orders.md`). If a `CONTEXT-MAP.md` exists at the root, the repo has multiple contexts, and the map points to where each lives: typically `src/<context>/CONTEXT.md` with context-specific ADRs in `src/<context>/docs/adr/`, while system-wide decisions stay in the root `docs/adr/`.

Create files lazily, only when you have something to write: `CONTEXT.md` when the first term is resolved, `docs/adr/` when the first ADR is needed.

## During the session

- **Challenge against the glossary.** When the user's term conflicts with `CONTEXT.md`, call it out immediately: "Your glossary defines 'cancellation' as X, but you seem to mean Y. Which is it?"
- **Sharpen fuzzy language.** When a term is vague or overloaded, propose a precise canonical one: "You're saying 'account': do you mean the Customer or the User?"
- **Discuss concrete scenarios.** When relationships are under discussion, invent edge-case scenarios that force the user to be precise about the boundaries between concepts.
- **Cross-reference with code.** When the user states how something works, check the code. Surface any contradiction: "Your code cancels entire Orders, but you just said partial cancellation is possible. Which is right?"
- **Update `CONTEXT.md` inline.** When a term is resolved, write it right then, not in a batch, in the format in [CONTEXT-FORMAT.md](./CONTEXT-FORMAT.md). `CONTEXT.md` is a glossary and nothing else: no implementation details, spec, scratch pad, or implementation decisions.
- **Offer ADRs sparingly.** Offer one only when all three hold; if any is missing, skip it. Use the format in [ADR-FORMAT.md](./ADR-FORMAT.md). A superseded ADR is replaced by a new ADR that lists the old approach as a considered option, and the old file is deleted; ADRs carry no Status line.
  1. **Hard to reverse**: changing your mind later has a meaningful cost.
  2. **Surprising without context**: a future reader will wonder "why did they do it this way?"
  3. **A real trade-off**: there were genuine alternatives and you picked one for specific reasons.
