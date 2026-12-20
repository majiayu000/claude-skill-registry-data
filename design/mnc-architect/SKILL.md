---
name: mnc-architect
description: 'Write the high-level design: components, boundaries, data flow, the main risks and how the change fits the existing system. Use for new services, big features or cross-module changes, before mnc-lld.'
---

# High-level design

> Department: **Architecture** · Phase: `design` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Read the existing structure first: run `mnc-code-graph` for a map of modules and their links.
2. Write `.mnc/evidence/hld.md`:
   - components and what each owns;
   - boundaries: which component may call which;
   - data flow for the main use case, as a numbered list or a Mermaid sequence diagram;
   - where state lives and who writes it;
   - the three biggest risks and how the design reduces each;
   - what changes in the existing system, and what must not.
3. If the work has real business rules, run `mnc-ddd` and draw the components along its bounded contexts. Otherwise write "DDD skipped: <reason>".
4. Check it against the spec's acceptance criteria. Every criterion must have a home.
5. Run `mnc-principles` on the component split (coupling, cohesion, KISS).
6. Hard-to-undo choices go to `mnc-decision-record`.

## Rules

- Prefer boring, proven components the repo already uses, and proven libraries over new code (`mnc-library-first`).
- A new service needs a reason a module cannot satisfy.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event architecture design "HLD written"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
