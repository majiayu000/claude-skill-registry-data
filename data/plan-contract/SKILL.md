---
name: plan-contract
description: The planning standard for any code change that is size M or L (anything touching queries, endpoints, permissions, migrations, deletes or renames is at least M). Front-loads the work - investigate deeply, verify claims against code, list use cases and edge cases, write per-file task cards precise enough to execute blindly, attack the plan with fresh agents, freeze it, build via the shared build pipeline, then run one verification pass against the cards. Use when work moves from "what" to "build", or when coming from issue-intake, frontend-feature-builder, backend-feature-builder, module-loop or bugfix-loop. Also use when asked to "write a plan", "plan this properly", or "make the plan bulletproof".
---

# Plan contract

Planning takes most of the wall time: spend it reading code, not writing prose. Attack the plan until it holds; once frozen,
builders execute it blindly and verification is one pass.

- Every fact on a card comes from `origin/<default branch>` code or installed library source, never
  docs, memory, a prototype or an earlier plan. Cards name symbols, not line numbers.
- Owner questions: asked once, batched, with defaults (step 1, Questions). After the freeze nothing asks.
- Build steps live in `../_shared/build-pipeline.md`; this file does not repeat them.
- Size S: one inline card, no plan file, no attackers, but still the investigation. M and L: all below.

## 1. Investigate

Yourself or with read-only agents on disjoint areas; write findings as you go. The idea-phase pick and why
it won go in Decisions. If `issue-intake` did not run (entered from a builder or `bugfix-loop`), do its
ask-first batch and idea phase here.

- **The ask.** Re-read the owner's messages, the ticket and the approved design. List every requirement
  in the owner's words.
- **The code.** Read every touched file in full. For every symbol changed, renamed or deleted, find
  every caller and reference: grep, code-graph tools, string names, mocks, e2e specs, scripts,
  migrations, agent docs, ADRs. Follow a deletion until nothing is orphaned; anything left unused gets a card.
- **Siblings and consumers.** Other entry points of the same route, table or endpoint. Consumers: tests,
  e2e helpers, visual baselines, fixtures, docs, analytics/tracking. Repo-wide grep each new export name.
- **Runtime readers.** When the change disables, gates, defers, limits or removes something read at runtime
  (a script or global like `window.dataLayer`, provider, cookie, header, env flag, rate limit,
  permission), find every reader of it, not just callers of the edited function.
- **Reuse audit (once, here).** Search every affected repo and its docs for something that already does
  most of this. Laziest that works: use as-is, extend via props/filters, compose, stdlib, native
  platform, installed dependency, and only then new code.
- **Contract.** Anything crossing frontend and backend: read both sides and write down field by
  field what the backend returns and what the frontend type says.
- **Tests.** Grep unit, e2e and visual specs for changing behaviour. Every test that will break is a card line.
- **Environment.** Fresh `origin/<default branch>` per worktree; test database migrated to the repo head;
  ratchet and baseline files current; test commands green on an untouched worktree. Fix stale things now.
- **Pre-plan claim verification (fan-out).** Before writing the plan, list the factual claims it rests on
  (a symbol exists, a caller list, a column shape, an endpoint's auth, a library behaviour). Group them
  **by area**; one fresh read-only agent per area, not per claim, re-derives them from source and returns
  confirmed/refuted with a receipt, refuted when unsure. A refuted claim changes the plan first.
- **Use cases and edge cases (contradict yourself).** Assume the change breaks something real and
  look for it. List each realistic way the changed code is reached (a user, teammate, test run or
  attacker will hit it within a month). Angles:
  - **Arrival and exit:** email link, reload, in-app nav, redirect, new tab, back button, deep link; where the page sends people next.
  - **Who:** every role including admin; unpaid account, impersonation, personal access token,
    logged-out visitor, another tenant (tenant/authz mandatory for any query, endpoint or permission).
  - **Where:** dev machine, test suite, local CI, e2e, staging, production; cache or third party down.
  - **Repetition:** double click, retries, polling, many devices, shared demo login, one seeded e2e user.
  - **Data:** empty, legacy rows, very large, odd case or whitespace, malformed ids.
  - **Side effects:** analytics, emails, charges, audit rows, anything no test covers.

  One row each: case, what happens after the change, receipt (symbol or command output), verdict: handled
  / needs a card / accepted trade-off named in Decisions. A scope-widening suggestion gets the same check before it is accepted. **A "handled" row for a counter, limit or permission is executed once** (test or real request);
  its receipt is the command output.
- **Questions.** Every owner question left after intake, in one batched question in plain words, each
  option explained, recommended default first. Refactor prerequisites, product-state assumptions and
  scope trade-offs belong here. The only point that waits for the owner.

## 2. Write the plan

File: `plans/<date>-<slug>.md` (or wherever your repo keeps plans). Top of file, in order:

0. **Assumptions.** Product-state assumptions (what exists, who uses it, data shape), each confirmed or assumed, with its default.
1. **Outcome.** Two to five plain lines.
2. **Requirements table**, including empty, error, role and other-tenant cases that apply:
   | # | Requirement (owner's words) | Done when (WHEN x THEN y) | Card | Test |
   |---|---|---|---|---|
3. **Use cases and edge cases.** The full table, handled rows included.
4. **Out of scope.** What a builder will be tempted to add.
5. **Decisions.** Choice, answer, one-line reason, alternatives rejected (idea-phase result).
6. **PR split and order.** Cards per PR, backend before the frontend that needs it, which cards
   build in parallel (disjoint files).

Then one **task card per file** (or tightly coupled pair): the whole brief; the builder makes no decision.

```
### Card <n>: <path>
Rows: R1, R3
Change:
  - <symbol>: <current behaviour> -> <new behaviour>.
    Exact code for anything non-obvious: signatures, conditions, queries, JSX structure, class names, copy text.
Delete: <symbols, imports, files>. Callers checked: <list, or "none: grep X">.
  Removing/renaming a flag, script, header or field: runtime readers grepped: <list, or "none: grep X">.
Reuse: <existing thing and path>. Do not create <thing>.
Also touches: <visual baselines, fixtures, docs, ratchet counters, size gates>
Tests:
  - new <file>::<test name>: arrange <..>, act <..>, assert <literal value>
  - update <file>::<test name>: expectation <old> -> <new>, because <row>
Verify: <exact command>  ->  expect <decisive output line>
Do not: <tempting out-of-scope edits>
```

Most important line first. Exact code only where the choice is not obvious. Tests are the oracle:
1 to 3 acceptance tests, at most 5, literal expected values. Cards sharing a file say so. Never
"handle errors appropriately": name the pattern and the file it lives in.

## 3. Attack the plan

Fresh read-only agents in parallel, none has seen your reasoning. Give each the plan path, the
owner's words verbatim and the repo paths. Each attacks from one angle, must refute, defaults to
"broken" when unsure, reports only material gaps (wrong or missing behaviour, broken caller,
missing requirement, needless layer), and never sees other attackers' output.

Default two attackers:
- **Code reality.** Every symbol, path, caller list and contract field on the cards is true on `origin/<default
  branch>`; deletions leave nothing orphaned; nothing existing is rebuilt; no breaking test is missing.
- **Use cases and breakage.** Treat the table as wrong. Find flows it misses or marks "handled"
  without a real receipt, walking the step 1 angles. **Tenant/authz is mandatory**: every query
  tenant-scoped and role-aware, a cross-tenant request denied, no id guessable across tenants. Each
  finding names the flow (who, from where, doing what) and the symbol that breaks.

Add only when they apply:
- **Simplicity and quality** when the plan adds files or edits shared code: cards, files or layers that
  need not exist, a lazier option, duplication, repo rules (AGENTS.md / CLAUDE.md) a card would break.
- **Requirements** only when the owner gave a verbatim requirement list: every ask has a row
  matching the owner's words, every row has a card and a test.

Merge findings yourself and fold valid ones in. At most two rounds: round 2 with new agents only if
round 1 changed the plan; say what changed. A blocker in round 2 means the scope is wrong: split or ask.

**Contradictions and alternatives pass (six thinking hats).** On L plans, or whenever attackers
disagree with a premise of the plan, run one pass on the central decision through six separate
lenses (facts, feelings, risks, benefits, alternatives, synthesis). It names at least one
alternative that abandons the premise (not a variant); fold it in or reject it in Decisions with a reason.

## 4. Freeze and build

The plan is frozen. The build runs per `../_shared/build-pipeline.md` (implementers per PR or
disjoint card group, card Verify commands, verification, local CI, PR). Builders get only their
cards' path and section. A wrong or impossible card is the only reason to stop: fix the plan,
re-issue the card, no improvising.

Classify discovery during build in one line: in-scope miss, fix and continue; unrelated, list at the end;
changes a decision, stop and ask. Security, tenant-isolation and data-loss finds are never parked:
surface at once (tell the owner the `issue-intake` 5a triage answers: live, offered, who and what,
caveats), own ticket once triage says live and offered, no fix without the owner's yes for that find.

## 5. Verify once

The pipeline step 4 verifier plus the use-case rows, not a separate pass. One fresh verifier gets the plan
and `git diff origin/<default branch>` and answers: is each card done as written; is every named test
present, asserting its literal and able to fail; is anything in the diff not on a card; are the repo's
rules held; does every use-case row hold against the built code. Run `doc-sync` beside it; fast gates
and the one full local CI per the build pipeline. A mismatch gets one builder fix, re-run only its
Verify commands, then one full run. Merge and deploy wait for the owner.

## 6. Learn (required)

After the PR opens, two lines in the plan file: which cards needed a correction mid-build, and why;
which verifier or CI findings should have been caught at plan time, and by which step, plus anything
found late and why the plan missed it. The same miss twice becomes a bullet in step 1.
