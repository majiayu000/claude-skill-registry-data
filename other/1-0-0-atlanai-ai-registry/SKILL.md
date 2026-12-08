---
name: pr-review
description: Review a pull request for correctness, clarity, test coverage, and unsafe input handling, and leave findings ranked by severity. Adapted from acme's pr-review 1.2.0.
license: Apache-2.0
metadata:
  category: engineering
---

# PR review

Read the diff, then the tests that cover it.

For each change ask four questions: does it do what the description says, could it fail on an input the author did not consider, does it pass untrusted input to a shell, a query, or a file path, and is there a test that would catch that failure.

Report findings most severe first. Each finding names the file and line, states the defect in one sentence, and gives the input that triggers it.
