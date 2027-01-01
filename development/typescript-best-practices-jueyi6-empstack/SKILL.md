---
name: typescript-best-practices
description: TypeScript rules for any .ts or .tsx file.
disable-model-invocation: true
---

# TypeScript best practices

Read `../principle-model-the-domain/SKILL.md` first. Examples: `references/patterns.md`.

- **Discriminated unions.** Model variants with a `kind` literal discriminant so impossible states can't be represented. No optional-field bags.
- **Branded types.** Brand primitives with `& { readonly __brand: "X" }` so they can't be mixed up, validated once at the boundary. A brand comes from a verifying type guard (`input is AgentId`), never from `as`.
- **Constructive modeling.** Shape the type so the illegal value can't be built: `[T, ...T[]]` for non-empty, `[T, T][]` for even length, `start` plus `duration` for a range. Not a runtime guard.
- **Simplest total type.** Keep `T[]` while every operation on it stays total. Strengthen to `NonEmpty<T>` only where the loose type forces `!`, a cast, or a "should never happen" throw.
- **`unknown` over `any`** for external data.
- **Schemas before guards.** Before hand-writing a property-by-property type guard, use the repository's runtime schema library and infer the type from the schema, such as `z.infer`.
- **No `as` casts** except after validation. `as const` is not a cast and stays.
- **Narrowing order.** Discriminant switch > `in` > `typeof`/`instanceof` > user-defined type guard > `as`.
- **Type guards** must verify the claim. A lying guard is worse than `as`, since the bug hides behind a name that says it's safe. Name them `isX` or `hasX`.
- **Exhaustiveness.** Put `const _exhaustive: never = x;` in default arms so a new variant is a compile error.
- **`satisfies` over `as`.** It validates without widening literal types.
- **Boundary validation.** Parse where data crosses in, into a named domain type. `Record<string, unknown>` (however spelled) stops at that parse. Trust types inside. See `../principle-boundary-discipline/SKILL.md`.
- **Schema-derived types.** When a schema (`.proto`, OpenAPI, GraphQL, a migration) defines the shape, derive from its generated type. Reach for `Pick`/`Omit`/`Parameters`/`ReturnType`/`Awaited`/`typeof` before declaring a new interface.
- **Object args** instead of positional ones, except on hot paths (per-frame render, tokenizers, parsers).
- **Real tests.** Run what you can instead of mocking it. Prefer the framework's own test APIs with leak and disposable checks, and verify UI in a running build. Mock only what you can't run locally.
- **Structured telemetry.** Structured logger diagnostics with enough context to debug from an id. No `console.log` in shipped code.
