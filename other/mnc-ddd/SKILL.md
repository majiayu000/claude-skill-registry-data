---
name: mnc-ddd
description: 'Model the domain before the code: ubiquitous language, bounded contexts, aggregates with their invariants, domain events and a context map. Saved to .mnc/evidence/domain.md. Use for business logic with real rules (orders, billing, scheduling, permissions). Skip for plain CRUD or glue code.'
---

# Domain-driven design, kept small

> Department: **Architecture** · Phase: `design` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

DDD pays off when the rules are the hard part. For a form that saves a row, it is overhead. Decide first.

## Is it worth it?

Use DDD when two or more are true: the rules change often; experts use words the code does not; one change breaks things in far-away modules; the same noun means different things in different places. Otherwise write "DDD skipped: <reason>" in `hld.md` and use `mnc-lld` directly.

## Procedure

1. **Language.** List the terms the user or the docs use, with a one-line meaning each. Code names must match these words. Save as a glossary table.
2. **Bounded contexts.** Group terms where one meaning holds. A word with two meanings (an "account" in billing and in login) means two contexts.
3. **Context map.** For each pair that talks: who is upstream, and the pattern: shared kernel, customer and supplier, conformist, or an anti-corruption layer. Use an anti-corruption layer (an adapter) at every border with a third-party or legacy model.
4. **Aggregates.** For each context, the clusters that must change together in one transaction. For each aggregate:
   - its root (the only entry point);
   - its invariants: rules that must always hold, written as checkable sentences;
   - references to other aggregates by ID only.
5. **Value objects.** Money, email, date range and other things defined by their value: immutable, validated on creation.
6. **Domain events.** Past-tense facts other contexts react to (`OrderPlaced`). Name, payload, who publishes, who listens.
7. **Where it lives.** Map contexts to folders or modules. Domain code imports no framework, database or HTTP code. Those sit in adapters around it (ports and adapters).
8. Save to `.mnc/evidence/domain.md`, then hand the aggregates and ports to `mnc-lld` and the events to `mnc-api-contract`.

## Template

```md
## Glossary
| Term | Meaning | Context |
## Contexts and map
| Upstream | Downstream | Pattern |
## Aggregates
### <Name> (root: <Entity>)
- Invariant: <rule>
## Events
| Event | Payload | Publisher | Listeners |
```

## Rules

- Keep aggregates small. A big one means slow, locked writes.
- One transaction changes one aggregate. Across aggregates, use events and eventual consistency, and say so to the user.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event architecture design "domain modelled"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
