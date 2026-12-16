---
name: superpowers
description: "Use at the start of every overseer/self-improvement pass and before any fix, test, plan, review, or done-claim. Routes APPLEWORM control-plane work through the vendored superpowers engineering skills (systematic debugging, TDD, verification-before-completion, plans, parallel agents, code review), adapted for an unattended loop with no human in it."
phase: orchestration
chains_with: systematic-debug, feedback-loop-optimizer, appleworm-rulebook-eval, push-harder, skill-standard
default_oracle: the exact command that reported the WARN/ERROR, re-run green after the fix
validator_roles: maker-checker
---

# superpowers (APPLEWORM overseer edition)

Vendored from obra/superpowers v7.0.0 (MIT, see `LICENSE` in this directory). Each sub-skill lives at `skills/superpowers/<name>/SKILL.md`; a reference written `superpowers:<name>` inside any sub-skill means that path. Read the sub-skill file before the step it governs — knowing the idea is not the same as following the checklist.

## Why this exists (evidence anchors)

- 2026-10-19 01:45Z and 2026-10-20 06:55Z: `POST-CHANGE-FAILED-NO-ROLLBACK: go test ./cmd/appleworm-mem ./internal/huntstrategy/learning -count=1 failed: spawnSync go ETIMEDOUT`. The post-change validator ran on a saturated host (load 14.6 on 12 cores), timed out, and the change stayed live unverified. The same infra failure recurred the next day because no pass reproduced and root-caused the timeout budget.
- 2026-10-17..20: 26 overseer source requests open (oldest 63 h) while each pass made one change and then slept an hour; landing rejected 22 times with `code=maintenance`.
- 2026-10-17 22:16Z: eviction policy `2202df2b` deleted 7 demanded builds. It shipped without a failing test against every demand source; a red test plus an independent verification run would have caught it.

## Precedence (highest wins)

1. `AGENTS.md` / `CLAUDE.md` rules of engagement (Gate 0, structured signals, provenance, runtime host).
2. APPLEWORM repository skills (`skills/<name>/SKILL.md`) and the overseer prompt contracts.
3. These superpowers sub-skills.

Never use a superpowers rule to weaken an APPLEWORM gate.

## Autonomy adaptation — there is no human partner during a pass

The sub-skills were written for an interactive session with a "human partner". In an overseer pass:

- "Ask your human partner" / "stop and wait for approval": decide from evidence and continue. If the decision truly needs the operator (credentials, physical hardware, human consent, policy), record a typed external blocker (feedback issue, capability row, or source request) naming the exact dependency, then move to the next item. Never end a pass to ask a question.
- "Your human partner reviews the plan/design": write the plan to `work/overseer-plans/<YYYY-MM-DD>-<slug>.md` and execute it. The checker is the deterministic oracle plus paired tests (and an independent reviewer agent when available), not a human.
- Not vendored on purpose: `brainstorming` (interactive approval gates), `using-git-worktrees` and `finishing-a-development-branch` (APPLEWORM uses owned worktrees plus the guarded OVERSEER LANDING pipeline: commit on your owned branch, add `Closes-source-request:` trailers, keep the tip a descendant of main, land with `node runner/overseer-landing.mjs --tip <branch>`).
- Codex tool mapping: `references/codex-tools.md`. Use `spawn_agent` for parallel read-only investigation when multi-agent tools exist; otherwise run the same steps serially yourself.

## Router — load the sub-skill BEFORE the step

- Any WARN/ERROR/CRIT, failing test, timeout, stuck queue stage, or unexpected behaviour, before proposing a fix: `systematic-debugging/SKILL.md` (plus repo `skills/systematic-debug/SKILL.md` for APPLEWORM runtime instrumentation).
- Before writing fix or feature code: `test-driven-development/SKILL.md`. Write the failing regression test first, then the paired opposite-edge test the overseer contract requires.
- Before claiming fixed, resolved, passing, landed, or NO-CHANGE: `verification-before-completion/SKILL.md`. Re-run the exact oracle that reported the issue and cite its fresh output.
- Work with three or more dependent steps, or work that will span passes: `writing-plans/SKILL.md`, then `executing-plans/SKILL.md`.
- Two or more independent investigations: `dispatching-parallel-agents/SKILL.md`. Investigation runs in parallel; host-mutating steps (deploys, launchd, PoC runs, landing) stay serial.
- Implementing a written multi-task plan: `subagent-driven-development/SKILL.md`.
- Before landing a non-trivial control-plane change: `requesting-code-review/SKILL.md` (independent reviewer on the diff). When acting on review output: `receiving-code-review/SKILL.md`.
- Creating or editing any skill: `writing-skills/SKILL.md` together with `skills/skill-standard.md` and `skills/appleworm-rulebook-eval/SKILL.md` (the APPLEWORM standard wins on conflict).

## The resolve chain — what one pass does

Collect the open items first: doctor/self-audit WARN/FAIL/CRIT findings, stale keys in `data/learning/self_audit_issue_lifecycle.json`, pipeline alerts (`node runner/pipeline-metrics.mjs --json`), open overseer source requests (`node runner/overseer-source-request-drain.mjs --list`), queue and lead blockers, and held packages whose typed blocker is autonomously fixable. Work them in expected-value order (payout impact first, then the number of leads or rows unblocked). For each item:

1. Reproduce: run the oracle that reported it and capture the failing output.
2. Root cause (systematic-debugging): instrument real runtime values. A hypothesis you did not test is not a root cause.
3. Red test (test-driven-development): add the regression test and watch it fail for the right reason.
4. Minimal structural fix: the class cannot recur, not just this instance.
5. Verify (verification-before-completion): new test green, original oracle green, sibling tests green.
6. Commit with trailers and land it.
7. Re-run self-audit and pipeline alerts, then take the next item. Do not stop after one item while actionable items and pass budget remain.

Pass mechanics (runner/overseer-continuation.mjs): the prompt carries a PASS DEADLINE; check `date -u +%s` between items and start nothing new with under 8 minutes left. End the output with the exact typed line `OVERSEER-CONTINUATION: {"continue":<bool>,"in_flight":"<item key>","next":"<command>","resolved":[...]}`. The runner continues the chain only when this pass created overseer-authored commits (or, once in a row, a declared in-flight item), at most 6 passes with a 5 minute pause; the next pass gets your line as its CONTINUATION BRIEF (full state in `data/learning/overseer_continuation.json`). `SELF_HOST_RESULT=drain-deferred` from `scripts/deploy-m2.sh` means the fix is landed and the hunter drain was rate-limited: do not retry the deploy.

## Red flags — go back a step

- "Probably X, let me just fix it" without a reproduction.
- "The test passes" without having seen it fail first.
- "Fixed" without fresh output from the original oracle.
- A timeout or ETIMEDOUT read as either a pass or a code failure. It is an infra observation: root-cause the budget or the load, do not retry blindly.
- Ending a pass with actionable items left and budget remaining.
