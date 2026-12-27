---
name: verifying-agent-work
description: Verify an integrated build against an agreed plan after implementation. Exercise the public result, check the promised tests and return evidence for each requirement. Use for independent acceptance checks or a release audit. Skip implementation, local test writing, design review and review of a patch alone.
when_to_use: >-
  Invoke for “Check the assembled release against the plan”, “Verify the finished work before sign-off” or “Do the shipped tests cover every promised case?”.
  Skip this skill for “Finish this plan” (use executing-agent-work), “Write a regression test” (use writing-tests) or “Find risks in this diff” (use adversarial).
---

Read the user's request, project instructions, `VISION.md` if present and the agreed plan. **Return a verdict on this build.** Keep the product, tests, plan and execution record unchanged. Write only a requested report. Never repair, dispatch, approve a release or start another execution loop.

## Establish what counts

1. Locate the requested revision, public entry points, delivery format and accepted examples. Take expected outcomes from the agreement. Treat worker summaries and passing tests as leads. If the requirement conflicts with the vision or the revision is unclear, record the decision the owner must make.
2. Identify the actual build, including local changes. Match any supplied identifier to what you can inspect. Use a release digest or a reproducible manifest of relevant source, configuration, tests and built files. A commit alone cannot identify uncommitted changes. Exclude the report and progress log. If the requested artifact is missing or stale, identify what is needed. A source checkout cannot stand in for a required package.
3. List every requirement ID and promised check. Include exclusions, side effects, compatibility, coverage and conditions that join assignments. Derive a concrete expectation for each **before** reading the implementation. Mark any element outside the requested review. Say whether you took part in the build. A builder's self-check cannot supply independent acceptance.

## Check which skills the workers used

Compare the actual deliverables and their audiences with the request, project rules, packets and available skill scopes. Check for omissions even when a packet lists no skills. Identify which uses the agreement or project requires. Report missed opportunities separately. Keep the original acceptance criteria.

For each applicable skill, match the build to the assignment, revision, worker and attempt. Look for a host event that supplied the instructions or a successful read before the relevant action. Check the resulting decision or test independently. A catalog entry, a mention, a worker claim, your own read or a correct result alone cannot prove activation. A load alone cannot prove compliance.

Report activation evidence and application separately from product and test results. For required use, mark a confirmed omission or violation `FAIL`. Mark incomplete, inaccessible or stale evidence `BLOCKED`. Absence from a partial log cannot prove omission. Give the missing observation and affected assignment. Continue the product checks. An optional suggestion cannot block acceptance.

## Try the result as a caller

- Follow [the evidence procedure](references/evidence.md). Exercise the assembled result through its public interface. Reproduce the agreed cases and choose an independent input that would expose a plausible wrong result. Check both sides of important boundaries. Test interactions, including state before and after the call.
- Use only authorized tools and data. Inspect commands for side effects first. Use a disposable copy for checks that write. Do not fetch, rebuild or substitute a different target to make a check pass. Where access is missing, record the gap and continue checks you can run safely.
- Inspect and run the delivered checks. Determine which assertions actually ran, which behavior each one could reject and which required cases are absent. **Separate product behavior from test coverage.** Your own probe supplies evidence of behavior. It cannot supply a missing shipped test.
- Check every required item at the agreed granularity. For a large set, collect evidence with a repeatable read-only check. State the denominator and name any exceptions. A sample cannot establish complete coverage.

## Return the evidence

Recheck build identity after the probes. Discard conclusions about a different build. Give the plan path and revision, build identity and how to reproduce it, environment, review scope and independence. For each requirement report the command or action, input, expected and actual observations, relevant test evidence and verdict. Retain the smallest reproducer and name the affected assignment if known.

| Verdict | Use it when |
| --- | --- |
| `PASS` | Direct evidence supports the requirement and any promised checks for it. |
| `FAIL` | The same build contradicts the agreement or demonstrably lacks required coverage. |
| `BLOCKED` | An input, artifact, permission, decision or observation is missing. |

Report confirmed failures first. Retain all blocked items. Otherwise a blocked item keeps the result open. Report overall `PASS` only for complete, current evidence within scope. If independent review is required and unavailable, leave that gate `BLOCKED`. A partial review cannot close the plan.

Return the report to the coordinator or user, including measured cost if available and any unmeasured usage. When the request names a report file, save the complete uncollapsed report there. In chat, keep the overall verdict, confirmed `FAIL` and `BLOCKED` items and required owner actions visible. Link the saved report or supply the supporting checks and costs in the requested format. Leave decisions about repair, cost and escalation to `executing-agent-work`.
