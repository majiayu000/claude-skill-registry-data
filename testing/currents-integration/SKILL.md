---
name: currents-integration
description: "Use for any question about seeing Playwright flakiness, slowest tests or pass-rate trends across CI runs, or which tool tracks them. Sets up Currents.dev with @currents/playwright, currents.config.ts, the reporter, traces, videos and screenshots, and runs via npx pwc."
---

# currents-integration

## Overview

Per [currents-docs][currents]:

[currents]: https://docs.currents.dev/

> "Playwright reports explain a single run. Currents explains your
> test suite over time, and more."

Currents.dev is a SaaS test analytics platform that ingests
per-run results via runner-specific reporters and provides
longitudinal views (flake rate over time, slowest-test trends,
PR-level deltas). It's commonly paired with **Playwright** and
**Cypress**.

This skill covers the **Playwright** integration; the Cypress
integration uses the `cypress-cloud` package (see
[references/ci-and-cypress-integration.md](references/ci-and-cypress-integration.md)).

## When to use

- A Playwright suite has 100+ tests and the team needs over-time
  analytics: which tests flake, which tests slow down across PRs,
  which tests fail on certain CI runners only.
- The team wants to see a PR's failures and flakes next to `main`'s
  without building a custom dashboard (Test Explorer filters by
  branch ([currents-tests-explorer][tex])).
- The team is on Cypress (use `cypress-cloud`; see the references
  file).

If the suite is small (<50 tests) and the team only needs the
per-run report, Playwright's built-in HTML reporter is enough - no
SaaS dependency.

## How to use

1. Confirm the suite is large enough to need over-time analytics (see
   When to use); a small suite is fine on Playwright's HTML reporter.
2. Install `@currents/playwright`.
3. Author `currents.config.ts` (`recordKey` from env, `projectId`
   inline or from env), then connect the reporter ONE way: register
   `currentsReporter()` in `playwright.config.ts` and keep running
   `npx playwright test`, or run `npx pwc`, which injects it.
4. Enable `trace` / `video` / `screenshot` artifacts so Currents has
   per-test data to analyze.
5. Run the tests; open the run URL printed to the console.
6. Wire the same run into CI, recording both main and PR runs - the
   full workflow, the main-plus-PR rationale, and the Cypress
   sister integration are in
   [references/ci-and-cypress-integration.md](references/ci-and-cypress-integration.md).

## Install

Per [currents-pw-quickstart][cqs]:

[cqs]: https://docs.currents.dev/getting-started/your-first-playwright-run.md

```bash
npm i -D @currents/playwright
# Equivalent for pnpm / yarn / bun.
```

## Configure `currents.config.ts`

Place next to `playwright.config.ts`. Per [currents-pw-quickstart][cqs]:

```typescript
import { CurrentsConfig } from "@currents/playwright";

const config: CurrentsConfig = {
  recordKey: process.env.CURRENTS_RECORD_KEY!,
  projectId: "your project id goes here",
};

export default config;
```

The `recordKey` is the project's record-write secret - **never check
it into the repo**. The `projectId` is non-secret (visible in the
Currents dashboard URL); it's safe to inline.

## Register the reporter

Option 1 (the quickstart's recommended path): in `playwright.config.ts`,
per [currents-pw-quickstart][cqs]:

```typescript
import { defineConfig } from "@playwright/test";
import { currentsReporter } from "@currents/playwright";

export default defineConfig({
  reporter: [["html", { open: "never" }], currentsReporter()],
  // ... other config ...
});
```

If you already have reporters, append `currentsReporter()` to the
list rather than replacing it ([currents-pw-quickstart][cqs]), then
keep running `npx playwright test`. The reporter forwards every test
event (start, finish, attachments) to the Currents API. Option 2 is
`npx pwc` (see Run) - use one or the other, not both.

## Enable artifacts

Per [currents-pw-quickstart][cqs], the `use` section should enable
the three artifact types Currents consumes:

```typescript
use: {
  trace: "retain-on-failure-and-retries",
  video: "retain-on-failure",
  screenshot: "on",
}
```

Playwright's own default for all three is `"off"`
([playwright-testoptions][pwopts]), which leaves Currents with results
but nothing to inspect. The `retain-on-*` modes record every run and
keep the artifact only for failed (or retried) runs, which bounds the
artifact volume; `"on"` keeps everything.

## Run

Per [currents-pw-quickstart][cqs]:

```bash
# Option 1 - reporter registered in playwright.config.ts:
npx playwright test

# Option 2 - no reporter in the config; pwc reads currents.config.ts
# and injects it:
npx pwc
npx pwc --key XXX --project-id YYY
```

`pwc` is the Currents-aware Playwright wrapper: it reads
`currents.config.ts` and injects the reporter into the Playwright
configuration. Either way the console prints a run URL at the start
and results stream to the dashboard in real time.

## Worked example

A 120-test Playwright suite, first Currents run:

1. `npm i -D @currents/playwright`.
2. `currents.config.ts` alongside `playwright.config.ts`:

```typescript
import { CurrentsConfig } from "@currents/playwright";

const config: CurrentsConfig = {
  recordKey: process.env.CURRENTS_RECORD_KEY!,
  projectId: "abc123def",
};

export default config;
```

3. In `playwright.config.ts`, append the reporter and turn artifacts on:

```typescript
reporter: [["html", { open: "never" }], currentsReporter()],
use: {
  trace: "retain-on-failure-and-retries",
  video: "retain-on-failure",
  screenshot: "on",
},
```

4. Export the secret and run:

```bash
export CURRENTS_RECORD_KEY=...     # from the Currents dashboard
npx playwright test
```

The reporter streams each test event to Currents and prints a run URL. After the second run on `main`, the dashboard's trend
graphs start showing flake rate and slowest-test movement across runs.

## Operating in CI

Run the tests from the CI job (`npx playwright test` with the reporter
registered, or `npx pwc`) with `CURRENTS_RECORD_KEY` supplied as a
secret, and trigger on both `push` to `main` and `pull_request`: the
trend views can then be filtered to `main` ([currents-tests-explorer][tex])
instead of reflecting only work-in-progress branches. Keep
Playwright's HTML report as an `if: always()` artifact fallback for
when the dashboard is unreachable. The full GitHub Actions workflow,
the main-plus-PR recording rationale, and the Cypress sister
integration are in
[references/ci-and-cypress-integration.md](references/ci-and-cypress-integration.md).

## Anti-patterns

| Anti-pattern                                                       | Why it fails                                                              | Fix |
|--------------------------------------------------------------------|---------------------------------------------------------------------------|-----|
| Hardcoding `recordKey` in `currents.config.ts`                     | Secret leaks into git; bad actors can pollute the dashboard.              | Read from env (see Configure `currents.config.ts`). |
| Running both Playwright's default HTML reporter and `currentsReporter` without artifact handling | Doubled artifact size; CI runner disk pressure. | Keep both reporters; rely on the `if: always()` upload (see Operating in CI). |
| Sending production / staging real-user CI runs to Currents          | Mixes test signal with monitoring signal; analytics pollute.              | Send only test runs; production observability lives elsewhere. |
| Turning `trace` off to "save space"                                  | Currents's value is per-test trace inspection; disabled traces gut the analytics. | Use a `retain-on-failure` mode as a middle ground (see Enable artifacts). |
| Recording PR runs without recording main runs                        | Nothing stable to compare against; the trends show only work in progress. | Record main on every push too (see Operating in CI). |
| Registering `currentsReporter()` AND running `npx pwc`              | `pwc` injects the reporter itself; the quickstart presents them as alternatives. | Pick one (see Register the reporter). |
| Treating the run's exit code as gate-only                            | The dashboard surfaces flake / regression context the CI exit code hides. | Read both: pass/fail from CI; flake / regression from the dashboard or its API. |

## Limitations

- **SaaS dependency.** Currents is a managed service. Air-gapped
  / offline CI can't use it directly.
- **Per-run cost.** Recording every PR push to a public repo with
  100s of tests can hit the plan's recorded-test-count quota.
  Consider main-only recording for low-traffic projects.
- **No first-party Jest / Mocha integration.** The platform is
  Playwright + Cypress focused; other runners need custom JUnit XML
  ingestion (which loses per-test artifacts).
- **Doc URL drift.** Per the redirect chain observed in this skill's
  source-fetch (currents.dev → docs.currents.dev → versioned
  paths), Currents docs occasionally move. Pin a version of the
  SDK package and re-verify URLs at each upgrade.

## References

- [currents-docs][currents] - Currents.dev overview, "test suite
  over time, and more" positioning, supported runners
  (Playwright explicit; Cypress in the references file).
- [currents-pw-quickstart][cqs] - Playwright integration: install,
  `currents.config.ts` shape (`recordKey` + `projectId`),
  reporter registration vs `npx pwc` (alternatives), artifact config
  (`trace` / `video` / `screenshot`).
- [currents-tests-explorer][tex] - Test Explorer metrics (flakiness
  rate, duration trends) and its branch filter.
- [playwright-testoptions][pwopts] - `trace` / `video` / `screenshot`
  modes and their `"off"` defaults.

[tex]: https://docs.currents.dev/dashboard/test-suite-performance-explorer/tests-explorer
[pwopts]: https://playwright.dev/docs/api/class-testoptions
- [references/ci-and-cypress-integration.md](references/ci-and-cypress-integration.md) -
  full GitHub Actions workflow, main-plus-PR recording, and the
  Cypress sister integration.
- `junit-xml-analysis` - pair
  with Currents to keep CI gating self-hosted (JUnit) while
  Currents handles longitudinal analytics.
- `test-management-sync` - sibling
  test-management integrations (different role: test management
  vs analytics).
