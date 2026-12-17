---
name: kernel-audit-monorepo
description: "Audit or refactor a monorepo's package architecture. Audit mode: inspect actual workspace files (manifests, tsconfigs, aliases, cross-package imports) against a rubric covering workspace structure, Turborepo/pnpm usage, TypeScript-vs-runtime truth, boundary schemas, Hono RPC, Expo/web sharing, TanStack Query, and Drizzle layering — producing a per-package keep/merge/split/remove assessment, duplication map, and prioritised refactor plan. Refactor mode: implement a target architecture with explicit layer responsibilities, concrete naming, and one-way dependency flow. Includes a dead-weight proving pass: import graphs over analyzer claims, app-vs-test usage counts, fresh-clone reproducibility checks, dependency removal proven by building, and automation audits — every finding cited, behaviour preserved."
license: MIT
---

# Monorepo Architect

## Definition of done

- Actual workspace files and package boundaries were inspected
- Findings cite concrete evidence and the proposed change preserves behavior

## Modes

Use this skill in one of two modes:

1. **Audit mode:** analyze the monorepo and produce a concrete refactor strategy. Read [audit-rubric.md](references/audit-rubric.md).
2. **Refactor mode:** implement or plan architectural changes across packages. Read [refactor-contract.md](references/refactor-contract.md).

If the user asks for a review, diagnosis, assessment, or plan, default to audit mode. If the user asks to reorganize, rewrite, wire, or implement, use refactor mode after gathering enough context.

## North Star

Prefer:

- less code
- fewer layers
- fewer duplicated concepts
- clearer package boundaries
- stronger alignment between runtime truth and TypeScript truth
- explicit cross-layer mapping
- incremental, behavior-preserving changes
- boring, enforceable structure over abstraction theater

Do not recommend a rewrite unless the existing structure is fundamentally broken and incremental migration is not credible.

## Required Context Gathering

Before giving recommendations or editing code, inspect the actual repo shape. Use fast local tools first:

- `rg --files`
- workspace manifests such as `package.json`, `pnpm-workspace.yaml`, `turbo.json`
- package-level `package.json` files
- `tsconfig` and path alias configuration
- API/RPC/router/schema/db directories
- app/web/mobile query and client usage

When making code changes, preserve user work in a dirty tree. Do not revert unrelated changes.

## Audit Output

For audit mode, produce:

1. Executive summary
2. Current architecture assessment
3. Package-by-package assessment
4. Cross-cutting duplication and over-engineering map
5. Code reduction map
6. Target architecture proposal
7. Prioritized refactor plan
8. Risk and regression analysis
9. Final recommendation

Use [audit-rubric.md](references/audit-rubric.md) for what to inspect and how to score findings.

## Refactor Output

For refactor mode, produce or implement:

1. Target package/layer structure
2. Explicit boundary rules
3. File naming and artifact naming rules
4. Migration phases
5. Concrete edits, if requested
6. Validation commands
7. Residual risks

Use [refactor-contract.md](references/refactor-contract.md) for layer responsibilities, anti-patterns, and transformation rules.

## Style

Be skeptical, concrete, and migration-safe. Prefer high-signal findings over generic architecture advice. Explain why each recommendation reduces code, removes duplication, clarifies ownership, or lowers future maintenance cost.

## Measuring first

Before judging size or dead weight, measure: file/line counts with folder
exclusions (`rg --files`, `wc -l`) are enough at this altitude — the former
`codebase-inspection` skill's pygount walkthrough is deliberately not carried
over. What does carry over, and is load-bearing, is its proving discipline in
[dead-weight-audit.md](references/dead-weight-audit.md): import graphs over
analyzer claims, app-vs-test usage counts, fresh-clone reproducibility via
`git archive`, dependency removal proven by building, and auditing the
automation itself. Read it before recommending any deletion.
