---
name: writing-tests
description: Write, review and clean up software tests that verify a release through its public API. Use for integration tests, regression reports, test coverage, flaky suites, parallel execution and deciding whether a failure deserves a test. Skip implementation alone, developer usability studies and agent evaluations.
when_to_use: >-
  Invoke for “Add a regression test for the last message”, “Do we need a test for this TypeError?”, “Clean up these generated tests” or “Why do these tests only pass in CI?”
  Skip for “Implement a new transport” (writing-code), “Can a developer figure out how to send a message?” (synthetic-developer-testing) or “Why did our agent evaluation pass?” (writing-agent-evals).
---

**Test what we release.** If this test fails, what would we change, who would change it and why would we hold the release?

## Find the promise

Read the applicable `VISION.md`, the request, the public guide, a real caller and the nearest tests. Identify the supported environment and the decision this project owns. Find a plausible change that would break that caller and pass the current suite.

For [a reported failure](references/responsibility.md), reproduce the call on the reported version. Separate the cause from the response we promise. Trust documented argument types. A `TypeError` alone creates no obligation to accept the input, add a guard or preserve the exception. If the guide settles the question or an existing check already protects the behavior, show why and **add nothing**. Resolve a new responsibility with the owner before making it permanent.

## Exercise the release

- Write integration tests through the public entry point. Use the shipped artifact when packaging matters. Never import private code, expose internals for tests or calculate expected results with the implementation.
- **Never mock.** Use real dependencies and [supported environments](references/integrations.md). A local server that returns our copy of a provider's replies is a mock. Run the same case locally, in CI and for a user with their own configuration. Report any environment you could not verify.
- Start with a useful call. Change the argument that matters. [Follow the result](references/assertions.md) to its next use. Check exact decisions, promised structure and relationships. Let generated values vary.
- Keep related assertions in one readable example. Extend the nearest scenario when it already does the work. Split independent decisions that need different setup or remedies. Apply writing-code's readability guidance when available.
- **Make every test body async**, even for a synchronous API. Keep synchronous event handlers synchronous. [Run independent scenarios in parallel](references/isolation.md), in any order. Give each its own resources and cleanup.
- Start independent operations together and await them as a group. For overlapping sessions, leave work pending in the first before starting the second. Preserve the order of dependent actions and check each result.

## Check the test

Run the focused case and the relevant suite after the last edit. For a regression, show the failure on the broken version and the result on the repair when available. Check which assertion failed. A setup error cannot establish the regression.

For [coverage or cleanup](references/cleanup.md), identify the release decision each edit protects. Keep the suite useful through a rewrite. Could someone replace the implementation using only the public guide and these tests?

Report what the caller observed and which checks ran. Follow the user’s reporting preferences. Keep failures, skips, remaining gaps and the direct answer visible. For a review or a question, leave files intact. For a test-only request, leave production code intact and report a failing regression honestly.

## Hand off the right question

Use writing-code for implementation and API design. For a combined fix, use the public reproduction to guide the repair, then run it again. Use build-or-reuse for ownership disputes. Use synthetic-developer-testing to study whether developers can discover or understand the behavior. Use writing-agent-evals to evaluate an agent's work.
