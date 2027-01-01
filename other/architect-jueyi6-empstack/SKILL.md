---
name: architect
description: Before coding, sketch two designs for types, signatures and module boundaries, and pick the one callers need to know least about.
disable-model-invocation: true
---

# Architect

Trace every system that interacts with the change, then outline two different shapes (types, signatures, module boundaries) instead of patching with workarounds. In both, each piece of state has one owner and each task has one way to be done. Pick the shape where callers need to know the least.

For a large design affecting multiple systems, or one with hard-to-reverse decisions, follow `../arena/SKILL.md` instead of outlining alone. To stress-test a chosen design, follow `../interrogate/SKILL.md`.
