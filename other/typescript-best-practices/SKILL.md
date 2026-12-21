---
name: typescript-best-practices
description: Write or review TypeScript with strict types, clean modules and package boundaries - tsconfig, types vs validation, errors, naming, workspace packages, lint. Use for any .ts/.tsx change, tsconfig or eslint changes, type errors, or when the user says TypeScript best practices.
metadata:
  stage: stack
---

# TypeScript best practices

## Goal

Types that catch bugs at compile time and packages with one job each.

## Rules

### tsconfig (base, shared by every package)

Set explicitly; do not rely on defaults (TS 6 changed several):

```json
{
  "compilerOptions": {
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "exactOptionalPropertyTypes": true,
    "noImplicitOverride": true,
    "noFallthroughCasesInSwitch": true,
    "verbatimModuleSyntax": true,
    "isolatedModules": true,
    "module": "esnext",
    "moduleResolution": "bundler",
    "target": "es2023",
    "skipLibCheck": true
  }
}
```

### Types

- No `any`, no non-null `!`, no `as` except right after a validator at a parse boundary.
- `unknown` for outside data, then validate into a typed value once.
- Discriminated unions for states (`{ status: 'idle' } | { status: 'exporting', progress: number }`) with exhaustive `switch` (`satisfies never`).
- `readonly` data by default; `as const` objects for fixed lists instead of enums.
- Branded types for ids and units. A brand comes from a check, never from `as`.
- Type guards must verify what they claim. Prefer the project's schema library and infer the type from the schema.
- Build shapes that cannot hold the wrong value: `[T, ...T[]]` for non-empty, `start` plus `duration` for a range. Use them only where the loose type forces a cast or a "should never happen".
- `satisfies` over `as`. Derive with `Pick`, `Omit`, `ReturnType` before declaring a new interface.

### Modules

- Named exports only; one barrel `index.ts` per package, none per folder.
- `import type` for types.
- Pure functions in logic packages; no DOM, React or IPC in them.
- Package boundaries enforced by `eslint-plugin-boundaries`.

### Errors

- Expected failures are values (`Result`-like union), not thrown strings.
- Throw only for programmer errors; catch at the UI boundary and show a message.

### Code style

- No comments; names explain. Small functions, early returns.
- DRY: extract on the third copy. KISS: no generic helpers without two real callers.
- Files under ~200 lines.

### Lint

- `typescript-eslint` strict-type-checked + stylistic-type-checked presets.
- No floating promises, no misused promises.

## Output

Code that passes the project's type check and lint with zero warnings.

## References

- tsconfig reference: https://www.typescriptlang.org/tsconfig/
- typescript-eslint shared configs: https://typescript-eslint.io/users/configs/
- TSConfig cheat sheet: https://www.totaltypescript.com/tsconfig-cheat-sheet
