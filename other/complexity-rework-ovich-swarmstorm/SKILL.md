---
name: complexity-rework
description: "Check: use when existing code is hard to follow (long if/else or switch chains, type checks, deep nesting) and should be audited or reworked. Produces a ranked audit, a rework behind tests, or guardrails."
---

**Branching is the symptom; the cause is usually late typing**: data enters typed by a schema and is handled as a bag, so each consumer rediscovers its shape by trying parsers and comparing strings. Look for that before splitting a function, and for a domain rule before touching anything: ifs over values are the domain, and "reviewed, left alone" is a result, even at complexity 40.

| Phase | Produces | Stops for | Read |
|---|---|---|---|
| 1 Audit | families ranked, a shape each, what each must preserve | the person's choice and order | `references/audit.md`, `references/measure.md` |
| 2 Characterize | one commit of tests pinning today's outputs, green on the old code | an output that looks wrong (reported, fixed as its own change) | `references/characterize.md` |
| 3 Rework | one family, commit by commit, the tests unchanged | any diff in a pinned output | `references/rework.md` |
| 4 Guard | a complexity limit, exhaustiveness, a check for the pattern, a convention | the person's yes on the convention | `references/guard.md` |

Read only the running phase's reference; `references/target-shapes.md` when a family gets its shape, `references/languages.md` when a shape or a check is named in the project's language.

**Where to start**: an audit ask, 1 then stop; one function pasted, 1 on it alone, naming the places likely to share its data; an approved family, 2 then 3, one family at a time; guardrails, 4. No rework without its tests, no tests without the family's audit entry.

| Measure | Good | Review | Fail |
|---|---|---|---|
| Cyclomatic (independent paths) | 1 to 6 | 7 to 10 | 11+ |
| Cognitive (nesting-weighted) | 0 to 10 | 11 to 15 | 16+ |

- **A reworked function in a fail band is not done**: split it further, or name its rule in an inline exception; a review band is read, not rewritten by default.
- **Never declare a type the schema, enum or generated client already infers.**
- **No `default` on a switch over a known set**: unknown input is handled once, at the parse.
- **No new dependency without the person's yes**: no analyzer, pattern library or rule engine.
- **Where the project plans its work in documents**, each family is one piece of work running phases 2 and 3.
