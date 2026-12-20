---
name: browser-qa
description: Use to check a web change in a real browser, covering the user flows it touches, console errors, layout at key sizes, keyboard use and failed network requests, and to record screenshots as evidence. Use before calling UI work done.
metadata:
  id: quality.browser-qa
  title: Browser QA
  version: 1.0.0
  status: stable
  summary: Drive the changed user flows in a real browser at key viewport sizes and record console, network, keyboard and screenshot evidence.
  domains: quality
  capabilities: browser-testing, end-to-end-testing, visual-verification
  skill_type: procedure
  keywords: browser qa, test in browser, playwright, end to end test, ui testing, click through the flow, screenshot, console errors, responsive check, manual qa
  inputs: running-app-url, changed-flows, acceptance-criteria
  outputs: qa-report, screenshots, defects
  risk.level: low
  risk.confirmation: never
  compatible_harnesses: generic, claude-code, codex, cursor
  related_skills: _core.verification-before-completion, quality.design-and-slop-audit
  upholds: D37, D39, D40
  quality.maturity: production
  quality.test_status: scenario-tested
---
# Browser QA

Unit tests do not see a page. Browser QA does: it loads the change the way a user would and records what happened.

## When to Use

Use for any change a user sees in a browser: new pages, changed forms, layout changes, client-side logic, and dependency upgrades that touch the front end.

## Inputs

- A running build of the change, locally or on a preview URL.
- The user flows the change touches, each with its expected result.

## Procedure

1. List the flows to check, including at least one error path (bad input, empty state, failed request).
2. Open each flow in a real browser, scripted with Playwright where possible so the run can be repeated.
3. Record the console during each flow. Any error or unhandled rejection is a finding.
4. Record network requests. Any 4xx or 5xx response the flow did not expect is a finding.
5. Check layout at a phone width, a tablet width and a desktop width. Take a screenshot of each key state.
6. Complete each flow with the keyboard alone. Note focus order and any trap.
7. Write the report: flows checked, results, findings with screenshots, and anything not checked.

## Decision Points

- **A flow needs a real account, payment or message send**: use a test account or sandbox; never act on real users' data.
- **A failure appears only sometimes**: rerun several times, record the rate, and report it as flaky rather than passing.
- **The preview is behind authentication you lack**: stop and say what access is needed.

## Verification

- Each listed flow has a pass or fail result and at least one screenshot.
- The console log for each flow is attached or summarized, with errors quoted.
- A repeatable script, for example `npx playwright test e2e/checkout.spec.ts`, exists for flows that will be checked again.
- Anything not checked, such as a browser or size, is listed as unverified.

## Safety and Boundaries

QA reads and clicks in test environments. Do not submit forms that send real messages, spend money or change real accounts. Do not report a flow as passed if you did not run it (D39).
