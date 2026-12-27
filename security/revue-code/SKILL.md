---
name: revue-code
description: Review a change (diff, branch, pull request) to find bugs, regressions, vulnerabilities, missing tests and maintainability problems, with ranked, verified remarks. Use before a commit, merge or release.
---

# Code review

## Goal
Stop defects from reaching production, with precise, verified and actionable remarks.

## Prepare
- Scope: `git diff`, `git diff --staged`, `git diff main...HEAD` or the pull request.
- Intent: ticket, description, acceptance criteria.
- Context: read the callers, tests and contracts around the changed lines.

## Reading grid (in this order)
1. **Correctness**: logic, inverted conditions, edge cases, null values, swallowed errors, concurrency, dates and time zones, monetary rounding, units.
2. **Security**: object-level authorisation, server-side validation, injections, XSS, secrets, personal data in logs, added dependencies.
3. **Contracts and compatibility**: public API, schema, migrations, events, configuration, removed behaviour.
4. **Tests**: present, relevant, able to fail, covering errors and permissions.
5. **Performance**: N+1, nested loops over large lists, loading unnecessary data, no pagination.
6. **Maintainability**: readability, duplication, function size, naming, consistency with the repository.
7. **Operations**: useful logs, error handling, feature flags, updated documentation.

## Remark format
```
[Blocking] src/orders/service.ts:84
Problem: the order is fetched by id without filtering on the user.
Scenario: user B cancels user A's order 123.
Fix: where: { id, userId: currentUser.id } + test "B gets 404".
```

## Levels
- **Blocking**: bug, vulnerability or data loss; fix before merge.
- **Important**: real risk or significant debt; fix soon.
- **Suggestion**: optional improvement; does not block.

## Verdict
`approved` · `approved with reservations` · `changes required`, with the list of blocking points.

## Rules
Check every remark in the code before writing it. No personal taste presented as a defect. The reviewer is never the author of the change.
