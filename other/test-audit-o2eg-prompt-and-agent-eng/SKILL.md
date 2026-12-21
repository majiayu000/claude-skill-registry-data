---
name: test-audit
description: Audit a test suite for missed defects or rejection of valid implementations when coverage increases, assertions change or the same agent writes code and tests.
---

# Test audit

## Purpose

Establish whether the tests reject real defects and accept valid alternatives allowed by the contract.

## When to use

Use this to review a regression test, assess a coverage claim or investigate why an accepted change failed in use. Keep the working tree unchanged for an audit-only request.

## Required context

Follow the client's precedence rules for project instructions and local overrides. Check root and test-directory instructions (`AGENTS.md` or `AGENTS.MD`) and any relevant `S.md`. Derive the expected result from `md_specs/` or the agreed contract. Locate past failures in `md_protocols/` and `md_reviews/` or their equivalents. Identify the candidate revision, local changes, fixtures, runner settings and CI command.

## When to ask before acting

If the contract leaves the expected result ambiguous, ask before changing assertions or declaring a defect. For example, “Must the API preserve order, or may it return the same IDs in any order?” If a run could affect shared data and no isolated target is known, ask before running it. Continue inspecting test discovery and assertions.

## Procedure

1. Choose a high-impact behavior. Write down one input, the expected observable result and a plausible defect. For a list of documents with IDs 17 and 23, a response of `[17, 17]` has the right length and the wrong contents.
2. Check discovery. Compare selected, executed and skipped test names. Inspect removed assertions, refreshed snapshots, swallowed exceptions and conditions that bypass the check.
3. Trace the assertion back to the behavior. Look for expected values computed by the code under test, mocks that replace the decision being tested, and success messages that conceal a failed write. Check saved data through a separate read when persistence is the requirement.
4. Verify the command and target before executing any steps copied from logs. Run the named test against the baseline. In an isolated copy, replay a known bad version or introduce one small violation. Confirm the test loads the changed code. Repeat with the same command and data.
5. If the contract allows alternatives, try a different valid implementation or output. For unordered IDs, `[23, 17]` must pass while `[17, 17]` must fail. Preserve multiplicity. For ordered results, verify the promised order instead.
6. Propose the smallest correction. With permission to edit, repeat the baseline, defect and alternative cases after changing the test.

## Verification

For a limit of ten attachments, checks at nine and eleven pass with both `count <= 10` and `count < 10`. At ten, the correct version must accept the request and the faulty version must fail the acceptance test. Verify the failing assertion and rerun the correct version.

## Common failure modes

- A syntax error, failed import or missing fixture makes the comparison inconclusive.
- An equivalent code change cannot demonstrate a weakness in the test. Show how the changed behavior violates the requirement first.
- Counting calls to a private helper can reject a valid indexed lookup when only the returned records matter.

## Stop conditions

Stop when the scoped risks have evidence or a specific gap. If isolation is unavailable, give the static finding and a reproducible experiment. Label any unexecuted check explicitly.

## Report format

Reply in the user's language. When citing the textbook, link to the edition that matches the user's language. The available editions are English (`en`), Russian (`ru`), Spanish (`es`), Simplified Chinese (`zh`) and Korean (`ko`). Replace `/en/` in the URL with the matching language path and keep the section anchor unchanged. For all other languages, keep the English link.

For each risk give the requirement, test, command and observed results. Distinguish missed defects, rejected valid alternatives and inconclusive runs. Include the smallest useful correction.

## Related textbook sections

- [Do the agent's tests actually catch bugs?](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-test-audit)
- [Checking acceptance tests against known defects](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-independent-verification)
- [Auditing the verifier](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-verifier-audit)
- [What tests with full coverage can miss](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-coverage-lab)
