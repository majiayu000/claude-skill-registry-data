---
name: requirement-scope
description: "Decide what this version changes and what it leaves out. Triggers: appetite, timebox, 改动范围, 影响范围, MVP 边界, 版本切片, 哪些先不做, 非目标, 兼容与回滚边界. Goal still open → requirement-intent."
---

# Requirement Scope

Use this skill once the goal is settled and the open question is how far the change should go: what it touches, what can wait, what it depends on, how to split it into versions, and how much time it is worth. The result is a scope table that someone else can review and approve.

## Rules

1. **A person decides what the core of P0 includes and leaves out.** Lay out the options and what each one costs, and say which you recommend, but do not choose. Mark this decision `human-decision` in the table. The product goal, the core path, the level of cost and any commitment about acceptance are not yours to decide either.
2. **How the system works today does not tell you what should change.** Code, data and architecture show what exists. They cannot settle whether this version should change it.
3. **Describe scope as behavior that a reviewer can check.** "Users can export up to 1,000 orders as CSV" is a boundary. "Improve the experience" is not.
4. **Decide whether there is a limit on how much time or money to invest, and record it if there is.** Shape Up calls this limit an [appetite](https://basecamp.com/shapeup/1.2-chapter-03): you first fix how much to spend, then fit the scope to it.
   - If the user asks for an investment decision, or a limit already applies, record the confirmed limit and what will be cut if the work runs over. If nobody has decided what to cut, keep the limit, mark the missing part `open`, and finish the rest of the table. Never cut core scope, lower an acceptance requirement or promise a date yourself.
   - Add a manual fallback only when the business has to keep running without the feature, when it has to degrade gracefully, or when an approved decision calls for one. Otherwise say why none is needed; do not invent one to fill the table.
   - If the user only wants to know what a change affects, and there is no investment to decide, you may set the appetite to `not-applicable`. Give the reason, based on what the task covers.
   - If the user asks for a short version, leave details out of what you show them, but keep every confirmed constraint and open decision in the closure table. Hiding a constraint does not remove it, and hiding an open decision does not settle it.
5. **Fill in only your part of the closure table.** The four requirement skills share this table. It has one row per requirement, and shows what is settled, who settled it and on what evidence. Its only definition is `requirement-doc-writer/references/requirement-closure-contract.md`.
   - Your fields are version, scope, appetite, dependencies and acceptance. Each field has several parts. For each part, record how you arrived at the value, who had the authority to decide it, and the evidence of that decision.
   - You may settle a part yourself only if it is a single detail of display or wording, low-risk, reversible and outside the core, and only if an approved policy that you can cite allows it. Then set its `decision_authority` to `bounded-agent-policy`.
   - As long as any part that applies is open, the field and its whole row stay `open` or `blocked`.
6. **Two words mean something different here than in `requirement-intent`.** Here, a *non-goal* is something that this version deliberately leaves unchanged, postpones, keeps compatible or does not migrate. A goal that this version does not pursue belongs in `requirement-intent`. Here, *acceptance* says what must be true when each version slice is accepted and what acceptance does not cover. It is not the pass/fail condition of a single feature.

### Security four questions

Answer these questions whenever the scope touches identity, billing, quota, tenant or user isolation, permissions, deletion or overwriting. The scope is not finished until all four answers are in the scope table and the negative cases, which check that misuse is refused, are in the acceptance scope. If it touches none of these, write "no security-sensitive input". Never write that when it does touch one.

1. Read `requirement-doc-writer/references/security-four-questions.md` first. It holds the exact questions and says where this skill records the answers. Do not answer from memory or from a summary.
2. Answer each question, and name `security-four-questions.md` in the scope table as the file you worked from.
3. Ask `feature-risk-router` to rate the risk and choose the gates. When the work enters the delivery plan, return to `product-rd-workflow`.

If you cannot open the file, do not say that you read it:

- Write `basis: unavailable (<reason>)`.
- Answer as well as you can from the short version in `agent-context/session-start.md`, mark the section `interim`, and say what would complete it.
- Pass the gap and its risk tags to `feature-risk-router`. The risk owner may agree to a delay, but a delay does not close the section: someone still has to read the file and answer every question again. Neither you nor the person who asked for the change can declare it closed.

## Steps

1. Start from the clarified requirement or the facts in the baseline, and cite them. If a fact about the current system is missing, mark it unconfirmed, say how to find it, and carry on. Send the work back to `requirement-baseline` only when the user wants an inventory of the current system, or when too much is missing to produce a useful table. In the second case, ask the user to decide.
2. List what the change affects. Go through the users and flows, then the ten kinds of affected object in the table below, one at a time.
3. Write what is in and what is out (rules 2 and 3).
4. Split the work into versions. List P0, later versions, migration, compatibility, and rollback or graceful degradation separately. Decide whether an appetite applies (rule 4).
5. Note the dependencies and risks, including anything that triggers the security questions, work that other teams or systems must do, and risks to data.
6. Update the closure table (rule 5).
7. Write the acceptance scope: for each slice, a condition that can pass or fail and what acceptance does not cover. Add a negative case for each security-sensitive item.
8. Say what comes next: a risk review, the PRD, the development plan, the test strategy or test cases.

## What the scope table contains

| Part | Content |
| --- | --- |
| In scope | The users, objects, flows and rules that this version must change, and the results in the UI, API or data |
| Out of scope | What this version deliberately leaves unchanged, postpones, keeps compatible or does not migrate |
| Affected objects | Roles, pages, entry points, APIs, data, operating rules, notifications, reports, permissions and documents |
| Version slices | The MVP, later versions, migration and compatibility work, and how far the change can be rolled back or degrade gracefully |
| Appetite / timebox | Whether one applies and why. If so, the confirmed limit, what will be cut if the work runs over, and any fallback that is needed |
| Dependencies | Decisions made upstream, external systems, data preparation, design, and work by legal, operations or support |
| Risks | Permissions, isolation, billing or quota, deletion or overwriting, data migration, and release complexity |
| Acceptance scope | For each slice, what can be observed when it is accepted, and what acceptance does not cover |
| Requirement closure table | Version, scope, appetite, dependencies and acceptance boundary, as the shared contract defines them |

## Before you call it complete

If any of these is missing, call the result `interim`:

- Everything in and out of scope is a behavior that a reviewer can check.
- You went through all ten kinds of affected object (roles, pages, entry points, APIs, data, operating rules, notifications, reports, permissions, documents) and wrote "none" where nothing is affected.
- Every slice says what can be observed when it is accepted **and** what acceptance does not cover.
- You decided whether an appetite applies. Each part that applies is decided or marked undecided, and "not applicable" has a reason. Open items are still visible, and they did not stop you from finishing the rest.
- What the core of P0 includes and leaves out is marked `human-decision`, and you did not settle it yourself.
- Fields and rows in the closure table with an open part are still `open` or `blocked`.
- All four security questions are answered and the file you worked from is named, or the table says "no security-sensitive input". Every security-sensitive item has a negative case in the acceptance scope.

## When another skill fits better

- The goal is not settled, or it is unclear what the requirement is → `requirement-intent`.
- You need an inventory of what the system does today → `requirement-baseline`.
- You need a risk rating, a gradual rollout, or a choice of reviews and gates → `feature-risk-router`.
- You need an implementation plan, a release plan or work that spans several stages → `product-rd-workflow`.
- You need to choose test layers, a test matrix or a CI gate → `testing-strategy`. For structured test cases → `test-artifact-management`.
- You need the full PRD → `requirement-doc-writer`, once `product-rd-workflow` has issued `PRD Ready`.

## Template

Write it in the user's language.

```text
Change scope
- Goal:
- In scope:
- Out of scope (unchanged, postponed, kept compatible, not migrated):
- Affected objects:
- Version slices:
- Appetite / timebox (does it apply, and why; if so, the limit, what will be cut, any fallback needed):
- Dependencies:
- Risks:
- Acceptance scope (and what acceptance does not cover):
- Requirement closure table:
- Security four questions: no security-sensitive input / <all four answers>
- Basis: <the file behind the four answers: `security-four-questions.md` if you read it; otherwise `unavailable (<reason>)`, and mark this section interim. Never leave this empty when you give answers>
- Next owner:
```
