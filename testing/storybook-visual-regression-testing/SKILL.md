---
name: storybook-visual-regression-testing
description: "Use when a repo already has Storybook and wants a visual test per story: the hosted Chromatic addon, or the self-hosted Storybook test-runner with a postVisit hook that screenshots each story and compares it with jest-image-snapshot, plus CI setup."
---

# storybook-visual-regression-testing

## Overview

Storybook documents two paths to visual regression testing:

1. **Hosted (Chromatic addon).** Install
   `@chromatic-com/storybook`; every story becomes a Chromatic snapshot
   automatically. Review happens in the Chromatic UI. This is the
   default recommendation in the [Storybook visual-testing docs][st-vt].
2. **Self-hosted (test-runner + image snapshots).** Install
   `@storybook/test-runner` and `jest-image-snapshot`, and add a
   `postVisit` hook that takes `page.screenshot()` and compares it with
   `toMatchImageSnapshot` ([test-runner README][tr-readme]). Baselines
   live in the repo, no external service.

Storybook 10 is the last version the test-runner supports: the
[test-runner docs][st-tr] call it incompatible with Storybook 11 and
point to the Vitest addon (accessed 2026-12-19).

[st-vt]: https://storybook.js.org/docs/writing-tests/visual-testing
[st-tr]: https://storybook.js.org/docs/writing-tests/integrations/test-runner
[tr-readme]: https://github.com/storybookjs/test-runner#image-snapshot
[jis]: https://github.com/americanexpress/jest-image-snapshot
[pw-matcher]: https://github.com/microsoft/playwright/blob/main/packages/playwright/src/matchers/toMatchSnapshot.ts
[cc-success]: https://github.com/open-cli-tools/concurrently/blob/main/docs/cli/success.md

This skill covers both. Pair with `chromatic-visual-regression-testing`
for the Chromatic CLI (TurboSnap, exit codes, config file), and with
`playwright-snapshots` for page-level tests run by Playwright Test.

## When to use

- The repo has `.storybook/` with a working Storybook config.
- The team wants per-story visual coverage (atom-level), not page-level
  coverage.
- Either: the team is already paying for / using Chromatic (path 1), or
  the team prefers committed-to-repo baselines (path 2).

## Path 1 - Hosted via Chromatic addon

### Install

```bash
npm install --save-dev @chromatic-com/storybook
```

### Activate

Per [storybook-visual-testing][st-vt], the addon registers itself in
Storybook on next start. Sign into
Chromatic from the Storybook UI, link the project, then click "Catch a
UI change" to capture the **first baseline** ([storybook-visual-testing][st-vt]).

After the first baseline, every story functions as a visual test
automatically - no per-story `parameters` block, no custom assertion
code.

### CI integration

Chromatic CI invocation is identical to running it standalone - see
`chromatic-visual-regression-testing`
for the `npx chromatic` CLI flag set, exit codes, TurboSnap, and
`chromatic.config.json` schema.

## Path 2 - Self-hosted via test-runner

### Install

```bash
npm install --save-dev @storybook/test-runner jest-image-snapshot
```

Then add `"test-storybook": "test-storybook"` to the `package.json`
`scripts` ([storybook-test-runner][st-tr]).

### How it works

`@storybook/test-runner` turns every story into a Jest + Playwright test
([storybook-test-runner][st-tr]) against a running Storybook (default
`http://localhost:6006`) or a published static build.

### Lifecycle hooks

Configure in `.storybook/test-runner.ts` - three hooks
([storybook-test-runner][st-tr]):

| Hook                      | When                                    | Use for                                          |
|---------------------------|------------------------------------------|--------------------------------------------------|
| `setup()`                 | Once, before all tests                   | One-time setup (e.g. starting a mock server).    |
| `preVisit(page, context)` | Before each story renders in the browser | Set viewport, inject auth, mock APIs.            |
| `postVisit(page, context)` | After each story has fully rendered      | Visual snapshot, accessibility audit, custom assertion. |

`context` carries `id`, `title`, and `name` for the current story.

### Visual regression via postVisit + jest-image-snapshot

The test-runner runs on Jest with jest-playwright, not Playwright Test,
so Playwright's `expect(...).toHaveScreenshot()` throws
"toHaveScreenshot() must be called during the test" there
([Playwright matcher source][pw-matcher]). Use the README's image
snapshot recipe in `.storybook/test-runner.ts` ([test-runner README][tr-readme]):

```typescript
import { TestRunnerConfig, getStoryContext, waitForPageReady } from '@storybook/test-runner';
import { toMatchImageSnapshot } from 'jest-image-snapshot';

const customSnapshotsDir = `${process.cwd()}/__snapshots__`;

const config: TestRunnerConfig = {
  setup() {
    expect.extend({ toMatchImageSnapshot });
  },
  async postVisit(page, context) {
    // Skip stories explicitly opted out
    const storyContext = await getStoryContext(page, context);
    if (storyContext.parameters?.visualRegression?.disable) return;

    await waitForPageReady(page); // fonts and assets loaded
    const image = await page.screenshot();
    expect(image).toMatchImageSnapshot({
      customSnapshotsDir,
      customSnapshotIdentifier: context.id,
    });
  },
};

export default config;
```

This writes one PNG per story to `__snapshots__/<context.id>.png`, and
diffs of failed comparisons to `__snapshots__/__diff_output__/`
([jest-image-snapshot][jis]). Per-story opt-out via a story
`parameters.visualRegression.disable = true`.

Tolerance: `failureThreshold` with `failureThresholdType` (`pixel`
default, or `percent`); `customDiffConfig.threshold` is per-pixel
sensitivity ([jest-image-snapshot][jis], accessed 2026-12-19).

### Running

Two-step: start Storybook, then run the test-runner against it
([storybook-test-runner][st-tr]):

```bash
# Terminal A - long-running
npm run storybook

# Terminal B
npm run test-storybook
```

For CI, build a static Storybook and serve it locally during the test
run:

```bash
npx storybook build && \
  npx http-server storybook-static --port 6006 --silent &
SERVER_PID=$!
npx wait-on http://localhost:6006
npm run test-storybook
kill $SERVER_PID
```

The `wait-on` step is important - `test-storybook` will fail
unhelpfully if the server is not up before it starts.

## Choosing between paths

| Question                                                  | Path 1 (Chromatic) | Path 2 (self-hosted) |
|-----------------------------------------------------------|:------------------:|:--------------------:|
| Want a hosted UI for diff review?                         | ✅                 | ❌                  |
| Need TurboSnap (story-aware change detection)?            | ✅                 | ❌                  |
| Want baselines committed to the repo?                     | ❌                 | ✅                  |
| Acceptable to add a paid SaaS dependency?                 | ✅                 | ❌ (free)           |
| Cross-browser baselines?                                  | ✅ built-in       | ⚠️ `test-storybook --browsers chromium firefox`, one snapshot name per browser |
| Per-story opt-out granularity?                            | ✅ via `parameters.chromatic.disableSnapshot` | ✅ via `parameters.visualRegression.disable` |

A common mid-size setup: **Path 1 in CI**, with **Path 2 for local
authoring** so engineers can iterate without consuming Chromatic
snapshot quota.

## CI integration

For Path 2, the workflow is the standard test-runner pattern with
Playwright browsers installed:

```yaml
# .github/workflows/storybook-visual.yml
name: storybook-visual

on:
  pull_request:
  push:
    branches: [main]

jobs:
  test-storybook:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5

      - uses: actions/setup-node@v4
        with:
          node-version: '20'

      - run: npm ci

      - name: Install Playwright browsers
        run: npx playwright install --with-deps

      - name: Build Storybook
        run: npx storybook build

      - name: Serve + test
        run: |
          npx concurrently -k -s first -n "SB,TEST" -c "magenta,blue" \
            "npx http-server storybook-static --port 6006 --silent" \
            "npx wait-on http://localhost:6006 && npm run test-storybook"

      - name: Upload image diffs
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: storybook-image-diffs
          path: __snapshots__/__diff_output__/
          retention-days: 14
```

`-k` kills the server when the tests exit (without it the job hangs);
`-s first` lets the first command to exit, the test run, set the result
([concurrently `--success`][cc-success], accessed 2026-12-19).

## References

- [storybook-visual-testing][st-vt] - official Chromatic addon path
  for visual coverage.
- [storybook-test-runner][st-tr] - `@storybook/test-runner` install,
  lifecycle hooks, integration with Jest + Playwright; incompatible
  with Storybook 11.
- [test-runner README][tr-readme] - hooks, `getStoryContext`,
  `waitForPageReady`, `--browsers`, the jest-image-snapshot recipe.
- [jest-image-snapshot][jis] - `customSnapshotsDir`,
  `customSnapshotIdentifier`, `failureThreshold`, `__diff_output__`.
- [Playwright matcher source][pw-matcher] - `toHaveScreenshot()` needs
  a Playwright Test `testInfo`.
- `chromatic-visual-regression-testing` - Chromatic CLI behavior, exit codes, TurboSnap.
- `playwright-snapshots` - `toHaveScreenshot` for page-level tests run
  by Playwright Test (not inside the test-runner).
