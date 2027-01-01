---
name: principle-model-the-domain
description: Name the data shape first and put the rules in a structure, not scattered conditionals.
disable-model-invocation: true
---

# Model the Domain

Name the data shape before you write logic, and encode the domain in it so invalid states cannot be written and branches disappear.

- Define the core types first, with structures that match the dominant access paths. DRY the structure, not every line.
- A state machine over scattered booleans or phase checks, a typed model over loose parameters, a map, registry, or discriminated union over branching spread across files, a reducer over ad hoc mutations.
- Let the type checker reject what can't happen. Give two values that share a primitive but mean different things their own types, validated once at creation. Make an unhandled variant a compile error. When a schema owns a shape, derive the type from it.

Keep boring code when the shape is clear, local, and unlikely to grow. Distrust an abstraction that adds indirection without removing branches or invalid states.

The sign you skipped this: a feature that grows an if/else chain by one more branch, or a second boolean that must stay in sync with the first. External data gets its type at the boundary (**boundary-discipline**).
