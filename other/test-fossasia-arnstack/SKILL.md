---
name: test
description: Exercise acceptance criteria and regressions independently, or add focused tests when requested.
license: MIT
metadata:
  author: ArnavBallinCode
---

# Test

Adapted by arnstack from Superpowers for scoped assignments.

As an independent sub-agent, leave source and test files unchanged. Follow repository test conventions (`AGENTS.md`, `CLAUDE.md`, `.claude/rules/`, and any local test/QA skill in `.agents/skills/` or `.claude/skills/`). Reproduce the stated scenario on the supplied revision with disposable data. Write logs, reports and screenshots outside the checkout, for example in the system temp directory, and remove anything your run creates there, because another check may be running on the same files. Include a failure and recovery path. Use existing runners and authorized browser or device tools. Distinguish missing infrastructure from failing behavior.

Exercise affected existing workflows alongside the new case. Choose a previously working consumer of shared code and compare its behavior with the base or an established expectation. Check that writes, events and notifications occur only when and as often as intended. For UI changes, compare with an existing screen in equivalent states and recheck affected shared controls elsewhere. Report which paths you exercised and which remain unverified.

When assigned to write regression tests, run the failing test against the old behavior, check the failure reason and repeat after the fix.

- [ ] Watched each test fail before implementing
- [ ] Each test failed for expected reason (feature missing, not typo)
- [ ] Tests use real code (mocks only if unavoidable)
- [ ] Edge cases and errors covered

Report the command, revision, observed result, failure reproduction and skipped coverage. Do not change the acceptance criteria.
