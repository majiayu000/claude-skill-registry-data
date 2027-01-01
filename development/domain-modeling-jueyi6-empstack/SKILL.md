---
name: domain-modeling
description: Define project terms in GLOSSARY.md and record ADRs.
disable-model-invocation: true
---

# Domain Modeling

Build and sharpen the project's domain model as you design: challenge terms, invent edge-case scenarios, and write the glossary and decisions down the moment they settle. Reading `GLOSSARY.md` alone is not this skill.

## File structure

A layout in `docs/agents/domain.md` wins over this one.

- One bounded context (the usual case): `GLOSSARY.md` at the root and ADRs in `docs/adr/` (`0001-event-sourced-orders.md`, ...).
- A root `GLOSSARY-MAP.md` means several contexts. Each context folder (`src/ordering/`) keeps its own `GLOSSARY.md` and `docs/adr/`; system-wide ADRs stay in the root `docs/adr/`. Infer which context the topic belongs to, and ask when it is unclear.

Create a `GLOSSARY.md` when the first term is resolved and `docs/adr/` when the first ADR is needed, not before.

## During the session

- **Challenge against the glossary.** When the user uses a term that conflicts with `GLOSSARY.md`, call it out at once: "Your glossary defines 'cancellation' as X, but you seem to mean Y. Which is it?"
- **Sharpen fuzzy language.** For a vague or overloaded term, propose a precise canonical one ("account": the Customer or the User?). Where a generic noun (action, event, status, type) would mean two things in one context, qualify it with the concept that owns it: **Message Action**, not **Action**.
- **Stress-test with scenarios.** Invent concrete edge cases that force the user to be precise about the boundaries between concepts.
- **Cross-reference with code.** When the user states how something works, check whether the code agrees, and point out a contradiction.
- **Update GLOSSARY.md inline.** Write each term down the moment it is resolved, in the format in [GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md). No implementation details: it is not a spec or a scratch pad.
- **Offer ADRs sparingly.** Only when the three conditions in [ADR-FORMAT.md](./ADR-FORMAT.md) all hold, in its format.
