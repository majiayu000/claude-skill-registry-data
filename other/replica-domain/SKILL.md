---
name: replica-domain
description: Derive a domain model from observable behavior, implement it with hexagonal architecture, and verify behavioral equivalence.
metadata:
  language: en
  translation_of: replica-domain-cn
  version: "0.1.0"
---

# Replica Domain

Derive a domain model from observable behavior, implement it with hexagonal architecture, and verify behavioral equivalence.

Who wants to achieve what? Under what conditions did they act, what did they do, and what happened?

## Domain

- Ontology — What concepts exist, and how do they relate?
- Bounded contexts — Who defines what each concept means? Who controls changes?
- Invariants — Which rules must always hold?
- State transitions — When can an action proceed, be denied, or be reversed?

## Architecture

- Use cases orchestrate business behavior to fulfill user intent.
- Ports define the capabilities the core offers and requires. The core owns these contracts.
- Adapters connect the core to user interfaces, storage, and external services.

Dependencies point toward the core. Keep the domain independent of implementation details.

## Replication constraints

- Distinguish facts, inferences, and unknowns. Leave a question open when evidence is insufficient.
- Implement independently. Do not copy proprietary assets.
- Check each capability against the original platform. Mark it complete only after verification.
- Given the same preconditions and equivalent inputs, verify that outcomes, state, and side effects are equivalent.
