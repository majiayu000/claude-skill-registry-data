---
name: case-to-test
description: Convert a manual test case into an automated test that follows the repository's existing framework and conventions, or update a broken test without weakening it. Use when the user asks to automate a test case, or to fix a test after a UI, API, or behaviour change.
---

# Case to test

## Steps
1. Find an existing test in the repository that covers a similar feature, along with its helpers, fixtures, or page objects. Say which file you used as the pattern. If there is none, ask which framework and structure to use. Do not add a new framework or dependency without asking.
2. Write the new test in the same framework, structure, and style, at the level the case needs (unit, API, UI, or end-to-end). Reuse the existing helpers and test data setup.
3. Run it, and report the command and the result. If you cannot run it, say so and give the command.

## Rules
- Assert the observable outcome the case is about: a status, a returned field, a stored state, an output, or what the user sees. Do not assert exact message text unless the case states it or the user confirms it.
- When updating a broken test, keep every assertion. List the assertions before and after the change.
- Never add fixed sleeps, retries, or looser assertions to make a test pass. Wait for a condition instead.
- Never hard-code credentials, tokens, or environment URLs. Use the repository's configuration.
- End with three lines: what the test proves, what it does not prove, and one change to the input or the product that should make it fail.