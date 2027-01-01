---
name: principle-minimize-reader-load
description: When code is hard to trace, cut layers and hidden state.
disable-model-invocation: true
---

# Minimize Reader Load

Cut both things a reader must hold: layers between the question and the answer, and hidden or mutable state.

- Inline layers that only forward: wrappers with one caller, adapters with no second implementation, pass-through methods.
- Shrink state scope: returns over mutations, locals over fields, fields over module state, module state over globals. Derive instead of sync.
- Name an invariant once at the boundary, not in every consumer.

The test: a new reader answers "where does X come from?" and "what can change X?" in under 30 seconds.
