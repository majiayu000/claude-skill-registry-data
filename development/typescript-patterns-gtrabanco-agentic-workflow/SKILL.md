---
name: typescript-patterns
user-invocable: false
version: 5.0.3
metadata:
  internal: true
author: "Gabriel Trabanco <1969593+gtrabanco@users.noreply.github.com>"
license: MIT
description: >
  Internal advanced-TypeScript reference for this repository's own `.ts`
  sources: type-level patterns, modern compiler features with their measured
  behaviour, and the anti-pattern rules the compiler enforces. Repo-internal,
  never shipped to a target project. Triggers: "conditional type", "mapped
  type", "satisfies", "type predicate", "using", "as any", "erasable syntax",
  "enum migration", "TS5114".
---

# TypeScript Patterns (internal)

The reference this repository works from when a change touches its own TypeScript
(`packages/*/src/**/*.ts`). Two rules bound it:

- **Repo-internal.** `metadata.internal: true` keeps this skill out of
  `npx skills add`, so it advises *this* tree and never a target project — the
  workflow ships stack-agnostic skills, and a language axis stays here
  (`decisions.md` `D1`).
- **Measured, never remembered.** Every behaviour below was compiled on the
  pinned compiler (TypeScript 7.1.2). Where a widely repeated claim does not
  hold, the page states the measurement and names the claim it contradicts
  (`D5`).

## Turn contract

Load and verify the **canonical**
[Turn contract](../orchestration-envelope/references/TURN_CONTRACT.md) before
ending every turn; the **read-only profile** substitutes boxes 1–5 (this skill
reads and advises — nothing is edited, committed, pushed, or created). The
closing `→ Next:` block is canonical-owned and not restated here.

## When to use

- A change introduces or edits a type-level construct: a conditional, a mapped
  type, a recursive type, a utility composition.
- A type "does not narrow", a `satisfies` does not behave as expected, or a
  compile fails with `TS5114` (infinitely circular instantiation).
- A change is about to write `as any`, a type assertion, an `enum`, a value
  `namespace`, or a constructor parameter property.
- The compile got slower after a type change and the cost has to be attributed.
- A migration is planned from `enum`, from assertions, or from a deep recursion.

Not for: framework patterns (React/Vue), build-tool configuration, or test
frameworks — those are the target project's own business.

## Step 0 — Discover the project (always first)

Never assume the compiler version, the flag set, or the depth budget. Read them:

1. **The shipped checker** — the tree ships no `typescript` package (fix 1042,
   D9), so the checker is Bun's own: `bun --version` names the release, and
   `bun check` runs it. A pattern's version floor (`references/MODERN_TS.md`) is
   compared against the TypeScript semantics `bun check` implements, never
   against a release you remember.
2. **The declared flags** — `packages/*/tsconfig.json`'s `compilerOptions`. When
   `erasableSyntaxOnly` and `verbatimModuleSyntax` are on, three of the rules
   below are already enforced by the compiler and the review need not re-check
   them by eye.
3. **The tree's own budget** — this repository measures the cheap/costly fixture
   pair in its root suite (`bun test tests/typescript-patterns.test.ts`); a
   new shape of that class belongs in
   `scripts/fixtures/typescript-patterns/` so the measurement covers it.

**Step 0 is the only version reader.** The tree's `build` scripts run the shared
emit owner (`scripts/package-build.ts`, the bun `--no-bundle --dts` form) and
its diagnostics run `bun check`; a TypeScript compiler
binary is not installed here, so a command that assumes one fails.

Missing a fact and the tree does not carry it → STOP and ask; the ask-don't-infer
rule (`skills/unit-lane/references/DESIGN.md`) is not suspended for a
type-system question.

## The catalogue

24 patterns, each with a compiled fixture (`scripts/fixtures/typescript-patterns/patterns.ts`)
and its reasoning in the reference named beside it.

Reasoning for each one lives in one of three references:
[type-level programming](references/TYPE_LEVEL.md),
[modern TypeScript](references/MODERN_TS.md), or
[anti-patterns and migrations](references/ANTI_PATTERNS.md).

| id | pattern | reference |
|---|---|---|
| P1 | basic conditional type | `TYPE_LEVEL.md` |
| P2 | distributive conditional over a union | `TYPE_LEVEL.md` |
| P3 | `infer` extraction | `TYPE_LEVEL.md` |
| P4 | tail-recursive accumulator | `TYPE_LEVEL.md` |
| P5 | mapped type over `keyof` | `TYPE_LEVEL.md` |
| P6 | key remapping with `as` | `TYPE_LEVEL.md` |
| P7 | modifier propagation (`readonly`, `?`, `-?`) | `TYPE_LEVEL.md` |
| P8 | template-literal keys | `TYPE_LEVEL.md` |
| P9 | depth-limited recursive value type | `TYPE_LEVEL.md` |
| P10 | bounded deep transform | `TYPE_LEVEL.md` |
| P11 | built-in utility composition | `TYPE_LEVEL.md` |
| P12 | the advanced built-ins (`Awaited`, `ReturnType`, `Parameters`, `InstanceType`) | `TYPE_LEVEL.md` |
| P13 | discriminated union narrowing | `TYPE_LEVEL.md` |
| P14 | `satisfies` validates without annotating | `MODERN_TS.md` |
| P15 | `as const satisfies` keeps the literals | `MODERN_TS.md` |
| P16 | `const` type parameters | `MODERN_TS.md` |
| P17 | inferred type predicates | `MODERN_TS.md` |
| P18 | `using` declarations | `MODERN_TS.md` |
| P19 | `as const` object instead of an enum | `ANTI_PATTERNS.md` |
| P20 | explicit readonly fields instead of a parameter property | `ANTI_PATTERNS.md` |
| P21 | bounded recursion instead of an unbounded walk | `ANTI_PATTERNS.md` |
| P22 | branded type instead of a bare string | `ANTI_PATTERNS.md` |
| P23 | keyed record instead of a hundred-member union | `ANTI_PATTERNS.md` |
| P24 | narrowed `unknown` instead of an `as any` escape | `ANTI_PATTERNS.md` |

The anti-pattern rule table (`R1`–`R8`), the compile-time rules (`C1`–`C6`) and
the three migrations (`M1`–`M3`) are `references/ANTI_PATTERNS.md`'s, not this
file's.

## The typing ladder

```text
typing-ladder@1
branch | rule | why
compile-time | model the invariant in the type when the value is produced by this code and every caller is checked by this build | the compiler proves it once, the check costs nothing at runtime, and a violation is a compile error instead of a ticket
runtime | validate with a parser at every boundary the compile does not own — untrusted input, a file, a network payload, an environment variable | the type is a claim about bytes this code did not see; only a runtime check can refuse them
hybrid | types inside, a parser at the external boundary, and the parser's output typed from the same declaration | one declaration serves both sides, so the runtime schema and the compile-time type cannot drift
```

The hybrid row is the default for this repository's own boundaries: an internal
API is typed, and the value that enters from outside is parsed before it becomes
that type. A compile-time-only answer to an external-boundary question is the
mistake the ladder exists to prevent.

## The five rules that pay

1. **Name the type, not the shape.** A named type is a place to fix a bug once;
   an inline conditional is a place to fix it per call site.
2. **Prefer the built-in.** `Pick`/`Omit`/`Partial`/`Awaited` compose; a
   hand-written equivalent is a shadow copy that drifts from the standard
   library.
3. **Bound every recursion.** A depth parameter is a termination proof and a cost
   ceiling (`P21`).
4. **`satisfies` before `as`.** An assertion stops the check; `satisfies` keeps
   it (`P14`).
5. **Measure before defending a shape.** The fixture pair reports the counters;
   "it compiles fine" is not a measurement.

## Integration plan

Documented, not applied — the five points issue #871 names, each with the state
this unit leaves it in. A shipped (discoverable) skill never gains a language
axis, so the two rows that name one stay documented (`D2`).

```text
integration-plan@1
surface | wiring this unit delivers | state
skills/execute-phase/references/ | a TYPESCRIPT_PATTERNS.md reference for the executor's design step would repeat this catalogue; the executor reads this skill instead, so the plan is the pointer and no second copy ships | documented
skills/review-code/SKILL.md | a TypeScript axis in the shipped review pass would put a language recommendation on every target project, so the anti-pattern table stays here and the review reads it only when the project's own guide says the pass applies | documented
skills/skill-lint/SKILL.md | this repository's own lint is JS; a TypeScript axis belongs to the compiler flags this unit switched on, which run in every build instead of in a lint script | documented
skills/unit-lane/ | the lane's design step cites this skill for complex type work through the reference row above, never by copying the patterns into the plan | documented
tests/typescript-patterns.test.ts | the suite that proves the catalogue, the refusals and the measurement; it runs in the root suite's worker pool like every sibling | applied
```

## Guardrails

- **Never widen the surface.** This skill is repo-internal; quoting it into a
  shipped skill, an issue template, or the scaffold is the leak `D1` forbids.
- **Never assert a compiler behaviour you did not compile.** A claim about a
  version floor, a diagnostic code or a flag's effect carries the measurement
  that produced it; the fixture corpus is where a new claim gets one.
- **Never relax `R3`–`R8` by hand.** They are compiler-enforced; a red build is
  fixed in the code, and disabling a flag to clear it is the change the rule
  exists to refuse.
- **Never state a clean tree you cannot show.** The `as any` budget is two named
  sites; describing them as fixed is a false claim until a unit fixes them.
- **Never substitute this page for the project's architecture doc.** Type-level
  choices that encode a domain constraint belong in that project's own docs, cited
  from here.

## Relationship to other skills

- `skills/unit-lane/references/TESTS.md` — a new pattern arrives with its fixture,
  and the fixture is the test the pattern deserves.
- `skills/review-code` — the correctness pass reads the `R1`–`R8` table when a
  change touches types; the table is this file's, never a second copy there.
- `skills/verification-contract` — an acceptance criterion that claims a compiler
  refusal names the diagnostic code it expects.
- Issue #870 — the performance-patterns proposal: runtime and algorithmic cost,
  where this skill covers the compile-time and type-system cost. It stays a
  proposal until its own unit lands; this skill cites it as related, never as a
  shipped surface.
- Issue #867 — the complementary proposal the requester pairs with #870; cited
  for the same reason.

## Done when

- The pattern the change introduced has its fixture block in
  `scripts/fixtures/typescript-patterns/patterns.ts` and the suite is green
  (`bun test tests/typescript-patterns.test.ts`).
- Every refusal hit while writing the change is attributed to a rule id (`R3`–`R8`)
  and fixed in the code, never by disabling a flag.
- A new claim about the compiler carries its measurement and, when it is a
  version floor, its source — the model's memory is not a source.

```
→ Next: /unit-lane <unit> — carry the pattern into the unit that needs it
  · a compiler refusal you cannot attribute → re-read references/ANTI_PATTERNS.md's rule table
  · a cost question → reproduce the fixture measurement before choosing a shape
  · a target project's stack question → that project's own guide, never this skill
```
