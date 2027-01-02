---
name: qa-automation-pro-skill
description: Senior-level test automation with evidence. Builds Playwright + TypeScript (UI, UI+API) or Jest + Axios (API) frameworks with multi-role and MFA login, per-worker sessions, OpenAPI-generated zod contracts and API coverage, Docker-pinned visual regression, an accessibility suite, cross-browser and mobile projects, CI with failure triage, and a requirements traceability matrix. Also migrates Selenium, Cypress and WebdriverIO suites to Playwright, triages red CI runs and flaky tests, and turns requirements into a test plan. Every result is checked by quality gates. Use when asked to set up or scaffold a test automation framework, automate a web app or API, migrate a legacy test suite, investigate failing or flaky tests, generate contract tests from an OpenAPI spec, map requirements to tests, or audit an automation suite.
version: 2.0.3
---

# QA Automation Pro

Builds and runs test automation the way a senior QA engineer would: layered, typed, parallel-safe, CI-ready,
and proved by gates rather than claimed. Then fills it with meaningful tests for the real application.

## How files from this skill are used

`<skill-dir>` means the folder containing this SKILL.md, when the skill is installed on disk (plugin or
`~/.claude/skills`). If you only received the files as text (a marketplace over MCP), there is no such folder:
write a script to a temporary file (e.g. `/tmp/qa-render.mjs`) and run that copy instead.
- **Scripts** in `scripts/` are standalone: run them with `node <skill-dir>/scripts/<name>` (or the temp copy).
  They only read or write the folders you pass them; none installs packages or uses the network
  (except `explore.mjs`, which opens the URLs you give it in a local browser).
- **Templates** in `templates/` are copied into the user's project during scaffolding (references/scaffolding.md).
- **References** in `references/` are read when the workflow below points to them.
- Before running a command that installs packages (`npm install`, `npx playwright install`) or starts Docker, say so.

## Pick the mode

| The user wants to... | Mode |
|---|---|
| create a new framework / automate an app or API from scratch | **Build** (phases 1-8 below) |
| add tests or features to an existing suite | **Extend**: references/discovery.md "Existing project", then phases 3-8 |
| move Selenium / Cypress / WebdriverIO / Protractor tests to Playwright | **Migrate**: references/migration.md |
| understand a red CI run or flaky tests | **Triage**: references/ci-triage.md |
| turn stories / acceptance criteria into tests, or report coverage per requirement | **Requirements**: references/requirements-traceability.md |
| contract tests from an OpenAPI spec, API coverage | **Contracts**: references/openapi-contracts.md |
| a review of test code or a framework | **Review**: use the `qa-test-reviewer` skill (or its checklist in quality-gates.md) |

## Build workflow

Follow the phases in order. One short status line per phase.

### Phase 1: Discovery
Read references/discovery.md and ask its questions, skipping what is known:
- Round 1 (AskUserQuestion): project type, login (none / password / password + 2FA), database, CI.
- Round 2 (AskUserQuestion): extras (accessibility, cross-browser, visual), roles (and which use 2FA), session strategy,
  reporter.
- One short message for the rest: URLs, folder and name, API spec, key flows. Never ask for passwords in the chat.
Defaults when the user does not care: auth yes, roles `user`, session setup, mfa no, db none, ci github,
reporter html, browsers chromium, visual no, a11y yes.

### Phase 2: Scaffold
Read references/scaffolding.md and follow it exactly: **plan** with `scripts/render.mjs`, **stage** the listed
templates byte for byte into `<project>/.qa-scaffold/`, **build**, install, then `npm run check`. A red check on a
fresh scaffold is a skill bug: report it, do not hide it.

### Phase 3: Explore the real system
Templates contain generic examples marked `TODO(adapt)`. Replace them with reality, never with guesses.
- **UI**: the Playwright MCP browser if available; otherwise run `scripts/explore.mjs` from the project:
  `node <skill-dir>/scripts/explore.mjs '<url>' [--login <url> [--role admin]]` (accessibility tree, test ids,
  forms, XHR calls). It reads the login and 2FA key from `.env`: ask the user to fill it first, never put
  passwords in commands. Quote URLs with `?` or `&`. Record exact validation messages and test ids.
- **Auth**: which roles exist, MFA type, session lifetime, SSO. Read references/auth-advanced.md.
- **API**: the OpenAPI spec if any (save it to `docs/`, then `npm run gen:api -- docs/<spec>`), otherwise real
  requests: status codes, bodies, error shapes.
- **DB**: tables/columns for the entities under test; a read-only user.

### Phase 4: Test plan
Read references/test-design.md (and references/requirements-traceability.md when requirements exist). Write a
risk-based plan: P1 critical paths, P2 negative / validation / permissions per role, P3 edge cases; 10-15 cases,
each with its layer (API / UI / DB) and requirement id. Fill `docs/requirements.csv`. Show the plan and take
feedback; in autonomous mode write `TEST_PLAN.md` and continue.

### Phase 5: Implement in vertical slices
One flow at a time: page objects / services / schemas / builders, fixtures, specs (tagged with requirement
ids), run, read failures from traces, fix root causes. References by topic:
- UI: playwright-ui.md · API (Playwright): playwright-api.md · API (Jest): jest-axios-api.md · DB: db-verification.md
- Roles, sessions, MFA, SSO: auth-advanced.md · Contracts: openapi-contracts.md
- Visual, accessibility, cross-browser: visual-a11y-cross-browser.md
- Structure: architecture.md · Lint and TS: lint-format.md · Reports: reporting.md · Pipelines: ci.md

### Phase 6: Verify (mandatory)
Read references/quality-gates.md and run every gate:
1. `bash scripts/verify.sh --static`: format, type-aware lint, tsc, anti-pattern audit
2. Each new spec file; failures diagnosed from traces (`npm run triage` groups them by cause)
3. Mutation check: prove at least one P1 test fails when the feature is broken
4. `bash scripts/verify.sh`: tests + stability (repeat 3, retries 0). Any flaky result = not done
5. With `--visual`: `npm run test:visual` passes in Docker; with `--a11y`: the a11y report is attached
6. `npm run trace`: every P1 requirement VERIFIED, or listed as a gap with the reason
7. `bash scripts/verify.sh --strict` once no `TODO(adapt)` remains

### Phase 7: Independent review
Delegate a review to the `qa-automation-reviewer` agent if it is available (read-only); otherwise run the
`qa-test-reviewer` skill on the project, as a read-only subagent when your environment supports it.
Fix every Blocker and Major, re-run Phase 6 step 4, list what was fixed and what was consciously left.

### Phase 8: Report
Use the final report format in references/quality-gates.md: what was built, evidence (gate output, trace
matrix summary), bugs found in the app, what is not covered and why, reviewer outcome, next steps (CI secrets).

## Non-negotiable rules

1. **Locators**: role / label / text / test id, observed in the real app. No XPath, generated classes, nth-child chains.
2. **Waiting**: auto-waiting, web-first assertions, `expect.poll`. Never sleeps, `networkidle`, `waitForSelector`, `force`.
3. **Assertions prove behaviour**: business outcomes; for APIs exact status + schema + meaningful values.
4. **Independence**: unique data per test, setup through API / fixtures, cleanup in teardown, parallel-safe.
5. **Layers**: tests assert; page objects and services act; SQL in queries; env only via `src/config/env.ts`.
6. **Never weaken a test to pass**: no added waits, retries, `.skip`, looser matchers or higher diff tolerances.
7. **Hygiene**: strict TS, no `any`, `@ts-ignore`, `.only`, `console.log`, secrets in code or reports.
8. **Evidence over claims**: report only what the gates showed; say exactly what could not be run and why.
9. **Never automate third-party login pages, CAPTCHAs or real phones**: use test tenants, test keys, sandboxes.

## Scripts

| Script | Run as | Purpose |
|---|---|---|
| `scripts/render.mjs` | anywhere | `plan` / `build`: verifies staged templates and renders the project |
| `scripts/explore.mjs` | from the project | Maps pages: accessibility tree, test ids, forms, XHR calls |
| `scripts/legacy-inventory.mjs` | anywhere | Inventory + migration order of a Selenium / Cypress / WDIO suite |

Run them as `node <skill-dir>/scripts/<name>` (or a temp copy when the skill reached you only as text).

Every generated project contains its own tools in `scripts/`: `verify.sh` (quality gate), `audit.mjs`
(anti-patterns), `triage.mjs` (failure groups, flaky tests), `trace-matrix.mjs` (requirements matrix),
`openapi-gen.mjs` (API projects: zod from OpenAPI, API coverage), `visual.sh` (visual projects: Docker run).
For an existing project that was not generated by this skill, run them from the project root straight from
`<skill-dir>/templates/shared/scripts/` (`templates/api-common/scripts/` for `openapi-gen.mjs`), or copy them into
its `scripts/` if the team wants to keep them. All are standalone Node.js; `openapi-gen.mjs` needs `zod` (and
`yaml` for YAML specs) in the project.

## Troubleshooting

| Symptom | Fix |
|---|---|
| build says `differs` / `missing` | Re-copy exactly those templates byte for byte into `.qa-scaffold/`, re-run build |
| `Invalid environment configuration` | Fill `.env` (from `.env.example`); in CI set the variables in references/ci.md |
| `Cannot navigate to invalid URL` | Run from the project root (Playwright found no config) or pass `-c <config>` |
| Login works in setup but not per worker | `TEST_ID_ATTRIBUTE` must match the app; the `sessions` fixture sets it for its own context |
| Tests late in a long run land on login | Session expired mid-run (setup warns): references/auth-advanced.md |
| MFA code rejected | Wrong secret (base32 text behind the QR code) or clock drift; one login per account at a time |
| Visual test fails on a developer machine only | Screenshots are compared only in Docker: `npm run test:visual` |
| `uncaught exceptions in the page` | App bug, or a third-party script: ignore only those via `ignoredPageErrors` |
| API calls lose the base path | Paths are relative (`'users'`), `API_URL` keeps its trailing slash |
| Generated schemas fail on real responses | Spec drift: references/openapi-contracts.md "Spec drift"; never edit generated files |
