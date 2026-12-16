---
name: code-standards
description: Use before every commit, and when creating a new module or package.
---

# code-standards

Checklist:

- [ ] SOLID: one reason to change per module; new styles/effects are registered, not hard-coded; adapters pass the port's contract test; small interfaces; adapters wired only in the composition root (`packages/mcp/src/container.ts`).
- [ ] Folder shape: `src/domain` (pure, no I/O), `src/application` (use cases), `src/ports` (interfaces), `src/adapters` (implementations), `src/index.ts` (only public API), `test/contract`.
- [ ] Functions ≤ 40 lines, files ≤ 300 lines, complexity ≤ 10, nesting ≤ 3, ≤ 3 params (use an options object).
- [ ] Named exports only; no barrel files except `index.ts`.
- [ ] kebab-case file names with role suffix: `*.port.ts`, `*.adapter.ts`, `*.effect.ts`, `*.test.ts`.
- [ ] Expected failures return `Result` (from `@reelsmith/schema`); exceptions only for bugs.
- [ ] `pnpm check` passes.
