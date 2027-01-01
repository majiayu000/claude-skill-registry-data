---
name: principle-test-behavior-not-implementation
description: In tests, assert observable behavior, not internals.
disable-model-invocation: true
---

# Test Behavior, Not Implementation

A test is a claim about what users of the code can observe through its interface: return values, errors, state they can read back, and effects on outside systems, including what an external service receives. Private helpers, internal call order, and intermediate data are implementation.

Judge each test against two imagined edits:

- **Break the behavior** (a wrong value, a skipped or doubled effect). If the test still passes, it proves nothing. The usual causes are a loose assertion, an expected value computed by the code under test, and an assertion on data the test built itself.
- **Change the internals** and keep every observable result. If the test fails, it is pinned to the implementation.

Keep a test that catches the first edit and survives the second; rewrite or delete the rest. Derive the expected value from the requirement, not the code. Pair "this never happens" with a case where it does happen. Assert the error type that callers branch on, not the message.

A script you write to run tests prints its verdict, not the run. Passing is one line with the counts (`✓ 187 pass`). Failing prints the counts, each failure on a line with its cause and place, and the path of a log that holds the whole output. It exits with the real status. An agent cuts test output with `| tail` or `| grep` before it sees it, so anything the verdict leaves out is lost.
