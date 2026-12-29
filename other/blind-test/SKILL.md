---
name: blind-test
description: Prepares an evaluation where a builder sees the contract and a separate grader checks withheld cases. Use when an example answer could influence the result.
why: A builder with the answer key can fit the examples while missing the underlying requirement.
---

# Blind Test

Separate the public contract, the withheld cases and the grading record. Use synthetic inputs. Keep the expected behavior public and the particular evaluation inputs private.

1. Agree on observable pass conditions and allowed variation. An independent tester prepares cases and expected observations before seeing the candidate. Record the test revision.
2. Give the builder the contract and public examples only. Keep withheld cases, answer keys and prior scores out of the builder’s context.
3. Give a separate grader the candidate, contract, frozen cases and expected observations without the builder’s reasoning. Record observed versus expected behavior and environment for each case.
4. If a case is wrong, preserve its original result. Document the defect, issue a new test revision and rerun all affected candidates on the same revision.

Report any prior exposure. If roles shared a context, call this an open test. Never claim an independent run that did not happen.

## Example

A deduplicator should keep the first record for each ID. Give the builder a simple duplicate. Withhold a separated duplicate whose payload changes. A solution that keeps the last value will return the right count and the wrong record.
