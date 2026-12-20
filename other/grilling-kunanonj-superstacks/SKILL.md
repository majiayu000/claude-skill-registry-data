---
name: grilling
description: Use when asked to grill me, stress-test an idea or resolve design decisions whose answers change the plan. Look up facts first and ask only the owner choices that remain.
license: MIT
---

# Grill a proposal

Use `ama` to clarify the assignment. Use this interview when the outcome is known but a design choice changes what someone will experience, what the project pays for or what it risks. If the work is fully specified, skip the interview.

## Build the decision tree

1. State the outcome, the person affected and one observable example of success. Check the implementation, tests, prior attempts and `owner-decisions`. Cite the evidence briefly.
2. Separate facts to look up, settled decisions, reversible engineering choices and open owner decisions. Resolve facts yourself. If evidence is unavailable, mark the gap and block only the conclusions that require it.
3. Give each open choice a stable ID and list the decisions it depends on. Follow consequences through the normal case, failure, recovery and rollback. Check access, cost, privacy and existing users where relevant. Drop any question whose answers lead to the same plan.

## Ask the next useful question

The **frontier** contains only unanswered choices whose prerequisites are settled. Start with the one that removes the most uncertainty. Ask one at a time in conversation. For an asynchronous round, group up to four independent questions using the `ama` format. Never attach an unrelated execution approval to a design choice.

Give one concrete example, the real options, your recommendation and its strongest downside. Distinguish a precedent from a requirement. If you cannot recommend honestly, name the missing fact. Keep the IDs stable across rounds and reuse pending questions.

> Q1. When someone exports a filtered list of 12 out of 300 rows, should the file contain 12 or 300?
>
> A. The 12 visible matches (recommended). The file matches the filter, but exporting everything takes another step.
>
> B. All 300 rows the person may access. This saves a step but includes rows the person hid.

If Q1 is A, check how pagination works. If six matches are on each page and the existing contract already says "all matches", the test expects 12. Otherwise ask whether to include matches across pages. Skip that question entirely for B.

## Close only the answered branches

Match replies to IDs through `owner-decisions`. Recompute the frontier after every answer. Retire obsolete questions, keep explicit holds and continue independent discovery if the owner is away. Never infer consent from silence.

Hand `writing-plans` a short list. For each ID give the selected behavior and source, an example with expected output, exclusions, and any remaining dependency or hold. Identify assumptions separately. Stop when the owner can see the outcome and every open choice either has an answer or a named blocker. A settled design alone does not authorize execution.
