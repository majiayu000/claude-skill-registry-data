---
name: endform-playwright-verify-changes
description: In Endform projects, verify material changes to what users can see or do before handoff, even without a test request. Includes UI, business rules and backend changes affecting a flow. Also use to verify a flow or run Playwright tests on Endform. Skip automatic Verify for docs, routine upgrades and behavior-preserving refactors.
metadata:
  author: endform
---

# Verify application changes

For local-only work, make no remote calls or suggestions, including through MCP. Use installed local Playwright against a local target as needed. Otherwise look for Endform in dependencies, scripts, config, CI or project instructions. If neither present nor requested, use project checks without introducing Endform.

Work from the package owning the Playwright config, including nested `e2e/` packages. Use its installed CLI (for example `pnpm exec endform test`). **Asked just to run tests?** Run `endform test` with the requested filters, wait for completion and report the result. No exploration needed. Local MCP equivalents are `suite_run_start` and `suite_run_status`.

Use Verify when a change materially affects what users see or do, including changes outside UI files. Skip automatic verification for docs, routine upgrades and behavior-preserving refactors. Respect read-only scope.

## Explore the change

1. Identify the observable outcome and the most important way it could be wrong, such as cancelling, reloading or switching roles. Check that the target serves the changed code. Use authorized test environments, isolated fixtures and synthetic data only. No real payments, invitations or destructive production actions.
2. Read nearby tests and fixtures. Reuse an existing checkpoint with the right role and state **before** the changed interaction, even if the test title is unrelated. Copy the literal relative file, exact title and a unique top-level statement for `after`. Don't write a new spec just to reach the feature.
3. Write a temporary plan with falsifiable hypotheses for the main path and consequential alternatives. Follow [the plan reference](reference/verify.md). Run `endform verify plan.json` once for the batch. Verify validates the plan. A green build or suite doesn't prove a new outcome.
4. Read every verdict, summary, finding and `checkUrl` even on nonzero exit. Separate product defects from bad starting state or infrastructure errors. Confirm surprises against the replay, fix in-scope defects and recheck affected hypotheses. Report actual replay links and unresolved issues. Never count an inconclusive or blocked check as a pass.

If interrupted, recover the existing run before submitting again. Missing tools aren't a local-only instruction: use permitted local MCP execution if available. Hosted MCP alone cannot launch checks. If blocked, explain why and give a runnable plan and command from the actual package when possible. If no safe checkpoint exists, identify what's missing rather than fabricating one.

## Protect critical outcomes

Inspect existing assertions. Keep exploration in the replay unless a release-critical invariant is missing. In scope, extend the closest test for that outcome, adding a new test only for a distinct uncovered journey. Use Intent for actions when configured and explicit Playwright assertions for exact values, permissions and persistence. Check saved state independently of the success banner. Run affected tests with `endform test`. Don't create a spec per hypothesis.
