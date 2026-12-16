---
name: review-code
description: >
  Reviews a diff, pull request, spec or proposal as a fresh, read-only reviewer
  and reports evidence-backed BLOCKER, IMPROVEMENT and PRAISE findings. Use when
  self-reviewing before a commit, reviewing a PR, briefing an independent
  reviewer, or reviewing a spec or proposal.
metadata:
  source: botcore
  version: 2.4.0
  portable: true
---

<!-- Generated from skills/exports.json; edit the canonical code-reviewer skill. -->

# Code reviewer

A reviewer is useful only if it judges the artifact, not the story behind it. A repository's own review workflow or reviewer profile (lanes, pass limits, tool limits, output format) takes precedence; this skill is the method inside it. A lane that may not run commands reads instead, and says which findings it traced rather than ran.

## Brief a fresh reviewer

The fresh-agent rule: the reviewer gets the artifact, what it must satisfy, and a read-only repository. Nothing else.

- **Give** the diff or file path, the acceptance criteria or spec, and the base commit SHA, using absolute paths: a subagent may start in another worktree, and a reviewer left to find the base may read a stale checkout.
- **Withhold** your reasoning, dead ends and drafts; they lead the reviewer into the blind spots it exists to catch.
- **Delete the previous review before a fresh re-review**, and don't quote it: prior findings anchor the reviewer on old fixes instead of the current artifact. A focused re-check is the exception: it verifies the named fixes and looks for new defects only in what they changed, security anywhere; say that is its whole scope.
- The reviewer reports and never edits; the author fixes.

## Modes

- **Self-review** (no argument): read `git diff origin/main...HEAD` (or the real base), `git diff HEAD` and any untracked files in `git status`. You share the author's blind spots, so this is a first pass, not a substitute for a fresh reviewer.
- **PR review** (`#N` or a branch): read the intent with `gh pr view N`, then `gh pr diff N`. Check the diff matches the description, including unmentioned breaking changes. Return the review to the user; post it with `gh pr review N --comment --body-file <file>` only when asked.
- **Spec or proposal:** judge by the table below.

## Verify against the repository

Ground each finding in something you read or ran, not in memory of how an API usually behaves.

- Read around each change: callers, tests, and any existing helper it duplicates.
- Confirm every API, signature, import, path and command the artifact uses exists in the repository or its installed dependencies. Spec code samples that don't match the real library API are the most common spec blocker.
- Look up external docs only when a finding depends on third-party behaviour you can't check locally; reviewers often have no web access. Say what you couldn't verify.
- Say whether each finding was executed or traced by reading. A risk with no supported path to failure is a question, not a blocker. Drop findings the code already handles.

## What to judge

| Artifact | Judge | Leave alone |
|---|---|---|
| Proposal | The problem is real, the approach solves it, nothing existing already does it, each phase has an exit | Implementation detail |
| Spec or plan | Implements the approved approach; checkable tasks; concrete test plan; edge and error cases | Whether the feature should exist; other approaches unless this one is broken |
| Code | Correctness, security, tests for new behaviour that can break, performance, conventions, docs for changed public surface, scope | Untouched code, future features, restyling to taste |

**Tests the change weakened.** A suite made green by checking less looks like a fix. In a code review, list what the branch did to its tests: where the maintain-gates skill is seeded, run its `scripts/report-test-changes.mjs` from the repository root (or read the report the PR body carries). The report counts and quotes; it does not judge, and an assertion rewritten into a weaker one can pass its counts. Read every changed test file's diff as well, and with no report, every deleted or shrunk test file, skip, config and snapshot change.

- A test deleted, skipped or loosened (fewer tests or assertions, a changed expected value, a looser matcher, a lowered threshold, a rewritten snapshot) with no reason stated in the PR or commit is a BLOCKER. A reason clears it only if the diff bears it out: the behaviour under test changed on purpose, the code it tested was removed, the test moved (the report's totals show the net), or it duplicated another.
- When the report includes an `Added test proof` section (`report-test-changes.mjs --prove-added`), treat each `passed-without-the-change` case the same way: require a stated reason (such as pinning existing behaviour before a refactor) and block an unexplained test that passed without the change.
- The report's `Added tests` section weighs the lines the branch added to test files against the lines it added to source, and lists each new test file. It is a prompt, never a BLOCKER. For a new test file, or tests well over the source they cover, ask which existing test file or table could hold the cases, and whether each case can fail for a reason the others cannot. Accept a stated reason: a bug that needed its own harness, a first test of untested code, a table of real cases.
- A bug fix with no test that was seen failing before the fix is an IMPROVEMENT: ask for the test and its red evidence, such as its output against the parent commit. A test never seen red may test nothing.

**Tests worth asking for.** Ask for a missing test only when it would catch a real regression: behaviour that can break (a rule, a guard, parsing, a state change, the logic a fix changed) with no test that fails when it does. Do not ask for a test of what the types or a schema already guarantee, of a message's wording, of wiring that only passes a value through or of a static render, nor for the same behaviour again at a second layer. Where the repository states what to test (often in `CONTRIBUTING.md`), hold your requests to it. A new test with little signal is a finding too, an IMPROVEMENT that names its fix: fold it into the existing case or table, delete it, or keep it at one layer. That covers a test that mirrors a mock's calls, one that repeats a case another layer already has, and one that cannot fail for a reason the others cannot. This paragraph is about tests the branch adds or lacks; a test it deleted, skipped or loosened stays under the rules above.

**Phased delivery is normal.** Don't flag phasing itself; flag a phase that leaves the product broken or a contract half-changed, and deferred work the plan doesn't name.

**Specs hold interfaces:** signatures, types, schemas, diagrams and usage examples a few lines long. An implementation body (handler logic, a component, test code) is a BLOCKER, because whoever implements the spec copies it instead of designing; keep illustrative blocks to a few lines.

## Classify and report

| Label | Meaning |
|---|---|
| BLOCKER | Must fix before merge: a demonstrated bug on a path real use reaches, a security or data-loss hole, broken contract or unmigrated breaking change, new behaviour that can break left with no test that would catch the break, unmet acceptance criterion. |
| IMPROVEMENT | Worth doing, doesn't block: reuse, docs, types, duplication, polish (say when minor). |
| PRAISE | A specific pattern worth keeping or copying. Optional. |

Severity follows impact, not how easy the fix is. A blocker says what reaches it (the caller, input or timing) and that the product supports that path. A failure that needs contrived input, timing the code never meets or a setup the product does not support is at most an IMPROVEMENT marked as an edge case; don't ask for new machinery (locks, tokens, retries) or a test for each such case. Input an attacker or an untrusted caller controls is never contrived: security and data loss keep their label. Report every finding you can support; the author decides what to act on. Blockers first, one line each:

```text
BLOCKER src/store.ts:42 — what is wrong and its impact. Evidence: what you read or ran. Fix: the smallest change.
```

End with a verdict: approve, or revise with the blockers listed. Return the review in your reply or on the PR, not as a file in the working tree, where it gets committed or anchors the next reviewer.

The author owns the outcome: it takes the findings it agrees with, records why it declined any other, blocker or improvement, and asks for a re-check only where a fix could have broken something. A focused re-check verifies the fixes it names and reports new defects only in what they changed, apart from security. Passes that keep finding new blockers point at the design, not at one more pass.

**Record the verdict where the merge reads it.** When a branch goes to botcore-factory's merge lane through the factory gateway, the author records each lane's verdict with `factory-cell call review-record` (`{worktree, lanes: [{lane, model, effort, verdict, fixed?, deferred?}]}`, adding `"session": true` when an interactive session hands its branch to the lane). It records the worktree's clean, committed head, so commit the fixes first; a new commit needs a new record. The lane and the `factory/review` check read that record, not the pull request body. A lane with an unresolved blocker (not fixed, deferred or declined with its reason) is `fail`, a lane named twice is refused, and so is a passing self-review with no independent lane.
