---
name: test-driven-development
description: Build and fix code test first (red, green, refactor) so every behavior has a test that was seen to fail before the code existed, and a failing test is answered by fixing the code, never by weakening the test. Use when writing or changing code that adds or changes behavior, fixing a bug, planning tasks, or reviewing a diff; also when the user says TDD, test first, or "fix the output, not the test".
metadata:
  stage: build
---

# Test-driven development

A test proves something only if it was seen to fail for the right reason
before the code made it pass. This skill makes that the default for every
behavior an SDD plan names.

## The loop

1. **Red.** Write one small test for one behavior from the spec (cite the D or
   AC). Run it. It must fail, and fail because the behavior is missing, not
   because of a typo, import or setup error. A test that passes at once tests
   existing behavior: change the test until it shows the gap.
2. **Green.** Write the simplest code that makes that test pass. Run it, then
   run the project's full test command from `.agents/project.md`; one green test is not
   a green suite.
3. **Refactor.** Only after green: remove duplication and improve names while
   every test stays green. Add no behavior in this step.
4. Repeat for the next behavior.

## A failing test means the output is wrong

- Fix the code. Never delete, skip or loosen an assertion, widen a tolerance,
  or update a snapshot just to get green.
- Change a test only when:
  - the approved spec changed that behavior (name the D or AC in the report), or
  - the test's own fake, fixture or harness is broken (fix the fake and keep
    the assertions).
- Every changed or deleted assertion is listed in the implementation report
  with its reason. A reviewer treats an unexplained one as a major finding.

## Bugs

Reproduce the bug with a failing test first, using the reported input. Fix the
code until it passes. The test stays as the regression guard.

## Code written before its test

Do not keep it as a reference and add tests afterwards: tests written after
the code pass at once and prove nothing. Set it aside, write the test, watch it
fail, then rebuild the code.

## Good tests

- Test behavior through the public interface of the owning layer, not private
  details.
- Use real code; mock only what is slow, external or nondeterministic.
- One behavior per test, with a name that states it.
- Cover the invalid input, denial, retry and concurrency cases the feature can
  meet.

## Allowed exceptions (ask the user first)

Throwaway prototypes, generated code, text and style changes, and configuration with no
logic. When a test would need heavy setup or mostly test mocks, use the closest check
that can be run instead, such as a script or a replayed request. Record
the exception in the plan or report.

## By SDD step

| Step | What this skill requires |
| --- | --- |
| plan | Each behavior's test task comes before its code task and names the failure it should show first. |
| implement | Follow the loop. In the report, record for each new test the failure seen before the fix, and every changed assertion with its reason. |
| review | Check every changed or deleted assertion has a spec or broken-fake reason. Revert a sample of fixes and confirm their tests fail. A behavior without a test is a finding. |

## Excuses and answers

| Excuse | Answer |
| --- | --- |
| "Too simple to test." | Simple code breaks too; the test takes a minute. |
| "I'll add tests after." | Tests written after pass at once and prove nothing. |
| "I checked it by hand." | A manual check cannot be re-run when the code changes. |
| "The test is wrong, the output is fine." | Prove it from the spec. Without a D or AC that says so, the output is wrong. |
| "The old code has no tests." | Add a test for the part you change before you change it. |

## Sources

- Kent Beck, *Test-Driven Development: By Example* (red, green, refactor).
- Anthropic, Claude Code best practices: give the agent a check it can run that
  comes back pass or fail, and ask for the command and its output as evidence.
  https://code.claude.com/docs/en/best-practices
- GitHub Spec Kit: tasks testable in isolation, test tasks before
  implementation. https://github.blog/ai-and-ml/github-copilot/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/
- obra/superpowers `test-driven-development` skill: watch every test fail
  first; fix code, not tests. https://github.com/obra/superpowers
