---
name: tlc-spec-lean
description: 'Spec-driven feature work that freezes what must be true and frees how it is built: one human-reviewed plan with EARS criteria, path, entities, interface, one-way doors, what must never happen and the third-party behavior it relies on, broken by a fresh sub-agent before approval; then the build, one vertical slice at a time; then one review by a fresh sub-agent and one fix pass. Use when the user says "tlc-spec-lean", "plan feature", "specify feature", "build this plan", or "review this work". Also use it when the task level is Lean brief or Lean plan. Do NOT use for Direct work, standalone design documents unattached to a feature, architecture decomposition analysis, or work that already has a task list or checklist to execute.'
license: CC-BY-4.0
metadata:
  author: Tech Leads Club - github.com/tech-leads-club
  version: '3.3.0-tomidev.1'
---

# Tech Lead's Club - Spec, Lean

Local changes are listed in [UPSTREAM.md](UPSTREAM.md). Read the repository AGENTS.md first; its
technical skills and gates apply. When this skill is selected by the project or user, its lifecycle
and artifacts apply. Do not impose this schema or its validators on a different project workflow.

Freeze what must be true. Free the build. Have someone who did not build it look. Derived from
tlc-spec-driven 3.3.0 (Felipe Rodrigues), tlc-plan, and tlc-implement.

```
┌──────┐   ┌───────┐   ┌────────┐
│ PLAN │ → │ BUILD │ → │ REVIEW │
└──────┘   └───────┘   └────────┘
 broken by  slice by    a fresh sub-agent, then one fix pass
 sub-agents slice
 then a human
```

The common failure of a coding agent is a requirement that never reached the work, followed by a
completion claim. Most of it is decided before any code: a product decision nobody asked, a
sentence of the request no criterion carries, a rule left where no test reaches. So the budget
goes into one plan a human approves, and into one reader who did not write the code. There is no
task breakdown, no checklist of proofs and no gate after the build: the builder takes the plan's
slices one at a time, end to end, and works as it sees fit inside each.

## Rules

These hold even if no reference file is read.

1. **Every product decision is asked before the plan is presented**, with your recommendation,
   and so is what must never happen. An assumption saves no question. A third-party behaviour the
   plan relies on is verified - sandbox, test, doc, the vendor in writing - or is a `blocks`
   question; it is never assumed silently. Answers are not the approval: the plan that holds them is
   presented again. The user's approval is written in plan.md as
   `**Approved**: <date> - user: "<their words>"` - never one the user did not give.
2. **Rules run where the repo's tests reach.** What changes an outcome - including filtering,
   searching, sorting and counting - lives in a layer the tests cover, and each rule has a test
   that fails if the rule is wrong. Tests assert what the criteria say, not what the code happens to
   do. A test changes only with the claim it proves; changing one to make a suite pass hides the
   failure it exists to show - stop and ask.
3. **A capture, frame or live site that comes with the request binds** unless the user called it
   inspiration. A binding source is changed only by the user. Removing, renaming or departing from
   something it draws is asked, recorded as a decision in `.agents/designs/STATE.md`, and listed in the
   plan's `## Differences from the source` with `Confirmed: y - AD-NNN`.
4. **The build goes slice by slice.** S1 first, thin and end to end - route, rule, tests, screen -
   then one slice per pass, each written on the plan's `**Slices done:**` line before the next;
   never one layer for every slice first ([build.md](references/build.md)). **The work is done
   when** the repo's own gates for the change pass, a screen has been used in a browser at its
   captures' size, and the review is closed by one fix pass. A commit is not part of done.
5. **The reviewer is a fresh sub-agent, never the author**, and it always runs, once per feature.
   It gets the request, the plan and a fixed prompt, and decides itself how to check, except that
   each capture is compared as an inventory, row by row, `same` or `differs`. It looks for wrong
   behavior, not weak tests: only what a probe confirmed, and each `differs` row, is a finding to
   fix; the rest is a note ([review.md](references/review.md)).
6. An approved plan authorizes local edits only. Staging, commits, `git push`, deploy and
   production data changes each need the user's explicit request.
7. **The files hold the run; the chat does not survive a compaction.** The user's request goes into
   `request.md` verbatim before anything else - the reviewer gets it from there, never from memory.
   Each answer goes into the plan's `## Answers`, verbatim, in the turn it arrives; what the user settles while you build goes
   on the plan's `**Settled mid-build:**` line in their words; a choice you make while building that
   a later feature must follow goes into `.agents/designs/STATE.md` when you make it; the review goes on the
   `**Review:**` line before it is sent, and the fix pass on the `**Fix pass:**` line before the
   report. After a compaction or in a new session, re-read this file and the current phase's
   reference, then resume from the files ([memory.md](references/memory.md)).
8. **A plan with a third-party write or a one-way door is broken before it is presented.** A fresh
   sub-agent gets the request, the plan and the fixed prompt in [plan.md](references/plan.md), and
   reports critical and high findings only; nothing critical is a valid answer. One round, before the
   final questions, and never a second. Where the host has `jd-judge-a`, it is the fresh sub-agent; when
   the host's judges are owed for a difficult or ambiguous plan, their review carries this prompt's
   focus and counts as the round, so it never runs twice: record it as round 1, however many passes
   the judges took (`round 1 - judges, <n> passes to consensus - critical: <n> - ...`). It goes on
   the plan's `**Break the plan:**` line. It does not replace the review after the build. Order:
   the product decisions that shape the plan are asked first; then this round runs, judges or not;
   what it leaves open is asked with the plan when it is presented.

## Artifacts

```
.agents/designs/
├── STATE.md                    # Decisions log (AD-NNN)
└── features/<feature>/
    ├── request.md              # the user's request, verbatim, saved before anything else
    ├── plan.md                 # problem, must never, external behavior, shape, surface, doors, criteria; approval, slices, settled, review, fix pass, break lines
    ├── captures/               # binding source files
    └── review.md               # the reviewer's verdict and findings
```

All of `.agents/designs/` stays private and git-ignored. Under the request, `request.md` also notes
the base commit and any path already modified before the build.

## Levels

Use the task levels the project defines; otherwise these. Never decide by the number of files, lines,
repositories or tests. Direct work (understood, not high risk, and someone could finish it from the
request and `git diff` alone) does not use this skill.

- **Lean brief** (high risk, but every decision is settled and someone could finish it from the
  request and `git diff` alone): skip `plan.md`. Write each decision and, for high-risk work, the cases that must
  fail under the request in `request.md`, build, and still send the one review with `request.md` as
  its only spec. `request.md` then carries the `**Review:**` and `**Fix pass:**` lines.
- **Lean plan** (after asking, the design still needs the user's approval; or a hard-to-reverse
  choice has no agreed shape; or the request and `git diff` alone would not be enough to finish):
  all the phases below. If the host adds a plan review, such as judges for a difficult or ambiguous
  plan, it happens before the plan is presented, changes that same plan, and counts as the break
  round when one is owed (rule 8).

A decision the user already made is recorded, not asked again. A feature across repositories has
one request or plan, in the repository that owns the contract, and one review covering them all.

**Moves, migrations and refactors.** Current behavior is the spec. Before building, compare the old
and new flow of each caller: inputs, eligibility, outputs, side effects, errors, timeouts and config.
Any difference nobody approved is a regression, even if it looks like an improvement; suggest
improvements as follow-ups. If parity would keep a security or privacy problem, ask once. Each
access or tenant control that moves needs its denied and cross-tenant cases written and tested.

**Reviewer model.** Choose its capability by the difficulty of the review and tell the user which
model and why. A model the user chose wins.

**Features started on 2.1** (their folder has `checks.md` or `state.json`): do not convert them. If one
is still open, finish it with the one review and fix pass, using its existing request, plan and
`checks.md` as the spec. Save the result in `review.md`, with the `**Review:**` and `**Fix pass:**`
lines at its top. Its old proofs and verdicts do not count as a current review.

## Phases

| Phase | What it produces | Reference |
| --- | --- | --- |
| Plan | problem, must never, external behavior, shape, surface, doors, criteria; broken by a fresh sub-agent, then the one stop for a human | [plan.md](references/plan.md) |
| Build | slice by slice, S1 first: code and tests through every layer, used in a browser when there is a screen | [build.md](references/build.md) |
| Review | a fresh sub-agent's verdict, then one fix pass and the report | [review.md](references/review.md) |

Decisions and resuming: [memory.md](references/memory.md).

## Scripts

Resolve `<skill-dir>` as the directory containing this `SKILL.md` and run
`python3 <skill-dir>/scripts/<name>.py`. Pass `--root` when cwd is not the project root. A non-zero
exit means stop and fix. Run a script rather than read it: its messages say what to change. On
Windows, where `python3` may be the Microsoft Store alias, run `python` or `py -3`.

| When | Command |
| --- | --- |
| Before presenting the plan, and after the break round | `validate_plan.py <feature>` |
| Only when the user asks for a commit, and the repo uses Conventional Commits or has no convention | `check_commit.py --message "<msg>"` - it also names untracked files and what follows the commit |
| After editing a script or the plan template | `selftest.py` |

## Requires

| Needs | For | Without it |
| --- | --- | --- |
| Python 3.8+ (standard library only) | `validate_plan.py`, `check_commit.py` | read the template in plan.md against your plan, and the commit rules in build.md against each message, by hand |
| sub-agents | the break round and the review | run the prompt in a new session, or hand it to the user, and say so on the plan's line and in the report |
| a browser the agent can drive | using a screen at its captures' size | hand the steps to the user |

## Output

Produce the artifact; do not narrate the phase. Lead with the verdict and state decisions plainly.
Section headings stay in English; prose follows the project; identifiers are never translated.
