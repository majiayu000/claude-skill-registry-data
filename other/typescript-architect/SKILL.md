---
name: typescript-architect
version: 1.0.0
description: TypeScript 7 language standards - strict compiler flags, discriminated unions and satisfies over casts, unknown at boundaries, type-only imports, ESM exports maps, type-level cost measured with --generateTrace, tsc as the gate, Biome and Vitest. Use when writing, reviewing or scaffolding TypeScript outside a framework's own rules (React components are react-architect).
---

# TypeScript Architect

The language and its toolchain. Framework rules belong to their skill: [react-architect](../../frameworks/react-architect/SKILL.md) for components and state, [ui-ux-architect](../../frontend/ui-ux-architect/SKILL.md) for looks, [repo-tooling-architect](../../tooling/repo-tooling-architect/SKILL.md) for the surrounding repo.

## 1. Compiler configuration

- `strict` plus `noUncheckedIndexedAccess`, `exactOptionalPropertyTypes`, `noImplicitOverride`, `noFallthroughCasesInSwitch`, `noPropertyAccessFromIndexSignature`. Each one catches a bug class the base mode misses; a repo that turns one off says why in a tsconfig comment.
- `verbatimModuleSyntax` for ESM output. Libraries and CLIs use `module: "nodenext"`; apps that a bundler emits use `moduleResolution: "bundler"`.
- `isolatedModules`: every file must transpile alone (Vitest, SWC and Oxc compile one file at a time).
- The compiler checks, the bundler emits: `noEmit: true` in the app config, and `tsc -b` for project references.
- `skipLibCheck` only when a named third-party `.d.ts` is broken, with the dependency in a comment. A blanket override hides real errors in your own declaration files.
- One `tsconfig.base.json` at the root; each package extends it and sets its own `include`/`outDir`.

## 2. Types

- **Discriminated unions over optional fields.** A `kind` (or `status`) field makes impossible states unrepresentable; finish every switch with an `assertNever(value)` so a new member fails the build.
- **`satisfies` for literal objects** when you want the literal type kept and the shape checked (`const ROUTES = {...} satisfies Record<string, Route>`). `as` only after a validated parse, never to silence an error.
- **`unknown` at every boundary** (JSON, `catch`, `localStorage`, an RPC response), narrowed by a parser (Zod, valibot) or a type guard. `any` spreads silently; `unknown` forces the check.
- Prefer type aliases for unions and intersections, interfaces for object shapes that can be extended or declaration-merged.
- **Branded primitives for ids:** `type ItemID = string & { readonly __brand: unique symbol }`, minted by one constructor.
- No `enum` (a union of literals or a `const` object is erasable), no `namespace`, no non-null `!` except after a check the compiler cannot see, with a comment saying which.
- Readonly by default: `readonly T[]`, `Readonly<T>` on inputs, `as const` for tables.

## 3. Modules and runtime

- ESM only. Type-only imports and exports (`import type`, `export type`) so a type never becomes a runtime import.
- A package's surface is its `exports` map; never deep-import another package's `src/`.
- Named exports for libraries; a default export only where a framework requires one.
- No module that runs code on import. Something that must run is a script under `scripts/`, not an import side effect.

## 4. Type-level performance

- Cost is **type instantiations**, not seconds. Measure with `tsc --generateTrace <dir>` before and after, compare the counts, then say what changed.
- Keep conditional and mapped types shallow; `interface extends` for object types (an interface is checked once, a union alias re-evaluated at each use).
- Pin the inferred type in a test before optimising: `expectTypeOf<T>().toEqualTypeOf<{...}>()` (Vitest). It catches a quiet `{ a: string }` to `{ a?: string }`.
- A giant string-literal union for what is really a table is a cost: use a `const` object and `keyof typeof`.

## 5. Errors

- Result unions (`{ ok: true; value } | { ok: false; error }`) or `Error` subclasses with `cause`; never throw a string.
- `catch (error)` is `unknown`: narrow with `error instanceof Error` before reading `.message`.
- Assertion functions (`asserts value is T`) only for invariants that cannot fail in production.

## 6. Tooling

- **Gate:** `tsc --noEmit` in CI and the editor. TypeScript 7 is the native compiler (the Go port, `tsgo`), so the gate is already fast; a slow check is a type-design problem, not a tool one.
- **Lint + format:** Biome (see [repo-tooling-architect](../../tooling/repo-tooling-architect/SKILL.md)); `oxlint` only for a type-aware rule Biome lacks.
- **Test:** Vitest, with type tests (`expectTypeOf`) beside the unit tests; reuse the environment across files (`pool: "vmThreads"`) when jsdom dominates the run.
- Pin every tool in `mise.toml`; [STACK.md](STACK.md) lists the versions this skill was written against.
