---
name: mnc-principles
description: 'Check a design or a diff against KISS, YAGNI, DRY, SOLID, high cohesion and low coupling, with concrete smells and the fix for each. Use on the LLD before coding, and in review. Flags only what costs something; it is not a style checklist.'
---

# Design principles, applied with judgment

> Department: **Architecture** · Phase: `design` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

Principles are tools for keeping change cheap. Apply one only where breaking it has a cost you can name.

## The checks

| Principle | Smell | Usual fix |
|---|---|---|
| KISS | A pattern, layer or config where an `if` would do. You cannot explain the design in three sentences. | Remove the layer. Inline it. |
| YAGNI | Hooks, options or abstractions for a case nobody asked for. | Delete it. Add it when the second real case arrives. |
| DRY | The same rule (not the same-looking code) written in two places that must change together. | One function or one source of truth. Leave look-alike code alone if the rules may drift apart. |
| S: single responsibility | A module changes for two unrelated reasons (pricing rules and email layout). | Split by reason to change. |
| O: open/closed | Each new variant means editing a long `switch` in shared code. | A strategy, a registry or a plugin point. Only after the third variant. |
| L: Liskov substitution | A subtype throws "not supported" or ignores a parent rule. | Composition, or a smaller interface. |
| I: interface segregation | Callers depend on methods they never call. | Smaller interfaces per caller role. |
| D: dependency inversion | Domain code imports the database, HTTP client or framework. | Domain owns an interface; an adapter implements it. |
| Cohesion | A file of unrelated helpers (`utils.ts` with 40 functions). | Move each next to its only user, or into a named module. |
| Coupling | A change touches many files; the code graph shows high fan-in or a cycle. | An adapter or event at the border; break the cycle. |

## Procedure

1. Run `mnc-code-graph` for fan-in, fan-out and cycles on the files in scope.
2. Go through the table for the LLD (before code) or the diff (in review). Note each hit as: file or design part, principle, cost if left, fix.
3. Keep only hits with a real cost: harder tests, a likely next change, a bug risk. Drop the rest.
4. Add the kept items to `.mnc/evidence/lld.md` under "Principles" (design) or to `review.md` (review).

## Rules

- KISS and YAGNI win ties. Do not add an abstraction to satisfy SOLID on code that has one caller.
- Never refactor unrelated code under this skill. Log it to `.mnc/backlog.md`.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event architecture design "principles checked"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
