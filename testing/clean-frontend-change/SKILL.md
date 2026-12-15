---
name: clean-frontend-change
description: Enforces vertical slice architecture, small diffs, strict TypeScript compliance, and deterministic CLI verification when creating or modifying front-end features.
---

# Clean Front-End Change Workflow

Follow this exact 4-step protocol whenever implementing a feature or bugfix:

## Step 1: Inspect Existing Primitives First

Before creating any new component, hook, or utility:

1. Search `apps/professional-portfolio/src/components/`, `apps/professional-portfolio/src/services/`, and `apps/professional-portfolio/src/app/` for existing primitives.
2. Check `package.json`-do NOT add new dependencies when existing utilities or native Web APIs suffice.
3. Respect enforced boundaries: features under `apps/professional-portfolio/src/features/` must not import sibling features, and `apps/professional-portfolio/src/components/` must not import features or services (`apps/professional-portfolio/src/architecture.spec.ts` fails otherwise).

## Step 2: Keep Diffs Small & Vertically Bounded

1. Touch the minimum number of files required. Avoid drive-by rewrites of unrelated files.
2. Keep UI components under **150 lines**. Extract pure business logic and data transformations into `apps/professional-portfolio/src/services/` or `apps/professional-portfolio/src/domain/`-style pure functions so they can be tested without mounting React.
3. Explicitly type all function return values and error states.

## Step 3: Write Falsifiable Tests

1. Test behavior and state transitions, not internal implementation details.
2. Include edge-case inputs (empty arrays, nullish fields, network failures) or `fast-check` property assertions for data transformations.

## Step 4: Execute Deterministic Gates (Mandatory)

Run the automated verification pipeline and resolve all failures before responding:

```bash
npm run verify:all
```

For changes touching runtime behavior, routing, styling, or dependencies, also run the deep gate (requires `npx playwright install chromium` once per machine):

```bash
npm run audit:deep
```

`audit:deep` adds dependency-cruiser arch checks, the Jest boundary spec, Playwright smoke + WCAG AA audits plus resilience specs (`apps/professional-portfolio/e2e/`: storage faults, offline navigation, 360px/pt-BR overflow) and pixel-level visual regression (`visual.spec.ts`, platform-suffixed baselines under `apps/professional-portfolio/e2e/visual.spec.ts-snapshots/`), a production-build MemLab leak check, and Lighthouse CI budgets. `verify:all` also enforces gzip bundle budgets via `npm run check:bundle`, jscpd clone detection via `npm run check:clones`, and a production-only `npm audit` gate via `npm run check:audit`. ESLint applies `strictTypeChecked` plus sonarjs complexity, check-file naming, no-barrel-files, and `eslint-plugin-security` rules to `apps/professional-portfolio/src`; external data must be narrowed with runtime type guards, never `as` casts. Web Storage is only reachable through `apps/professional-portfolio/src/app/storage.ts`. CI runs `verify:all`, the e2e job (Playwright + Lighthouse), and incremental mutation testing on PRs; pre-commit runs lint-staged and pre-push runs `npm run verify:push`.
