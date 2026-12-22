---
name: "ac-flow"
description: "Run a medium or large request on the main thread: parallel research, user decisions, build in slices, one ac-oracle review. Use before building anything that touches several files, an unfamiliar area or an open behaviour choice; not for a one-file change."
---

# ac-flow

The default build flow for M and L work. You stay on the main thread: research runs on cheap subagents, the user settles what only they can, you build (L: through workers), and one `ac-oracle` reviews the result. A short plan file carries the run across a summarisation.

## Standing rules

- Sizes are the ac-main S, M and L. When research changes the picture, resize and say so in one line.
- Spend: research on `ac-explore` (this repository, Haiku) and `ac-librarian` (outside it, auto), building on `ac-worker-quick` (Haiku) and `ac-worker` (auto), review on `ac-oracle` (auto). Kiro's built-in general agents inherit the session model; do not use them for these jobs.
- One response per fan-out: every independent `invoke_sub_agent` of a phase goes in the same response, so they run in parallel. Each prompt covers one angle.
- Subagents run as background jobs. After a fan-out, do what does not depend on them, then end the turn with one line naming what runs; each job notification starts your next turn, where you continue at the phase the plan file shows. That is the only turn end inside a run besides an `ask` and the phase 7 report.
- The run is the whole request. When a slice or PR lands, start the next ready one in the same turn; a turn that ends on "next is slice X" or on part of the work leaves the user to say "devam" for nothing.
- A subagent report is a claim: open what it cites before it changes a decision.
- The phase 6 reviews (one per PR or merge when the work lands in several) are the only reviews, plus ac-auto's final check in away mode. Do not spawn another agent to re-check your own work. In away mode ac-auto's rules win over this skill's questions: take the recommended option instead of calling `ask`.
- More than six slices, or work that will not finish in this sitting: stop before phase 4 and ask with `ask` whether to go on here or split the request.

## 1. Size and success check

One line: "M: <what changes>; done when <checkable condition>". Phases 5 and 6 hold you to it.

## 2. Research (M and L)

M: one to three subagent prompts. L: three to five `ac-explore` and one or two `ac-librarian`. Skip an angle one or two reads would settle, and skip the phase when the request names every file. Each prompt:

```
CONTEXT: why this research; the file or symbol you started from
GOAL: the specific question
DEPTH: quick | medium | thorough
BUDGET: explore: a pass count; librarian: a number of web searches (five is the ceiling)
DOWNSTREAM: how you will use the result
REQUEST: what to return, the format, a word cap, what to skip
```

`ac-librarian` does not see the user's research-scope rules unless you put them in its prompt.

## 3. Interview

Answer from the code and the research first; ask only a preference, a priority, a tradeoff or an outward action.
- M: only the decisions that block the build, in one `ask` call of up to four questions (load `tool::ac::ask` once, then `tool_call`).
- L: walk the decisions that shape the result in rounds, each round one `ask` call of up to four questions, until each has an answer or an accepted default; record the defaults you assumed.
- Each option carries the concrete artifact, your recommendation first, in the user's language. A decision that blocks nothing: take your recommendation and say so.

## 4. Build

Before the first edit, write `.ac/flow/<YYYY-MM-DD>-<short-slug>/plan.md` (the slug is fixed for the run): the success check, one line per decision or assumed default, then the steps (M) or the slice table (L) with a Status column (`open`, `running`, `done`, `blocked`). Update a row as it changes and keep the file under about 60 lines. After Kiro summarises the conversation, re-read this file and continue at the first row that is not `done`.

M: implement it yourself, in an order that keeps each step verifiable.

L: show the slice table in your reply too, and mark rows as they land.

| # | Goal | Files | After | Worker | Done when | Status |
|---|------|-------|-------|--------|-----------|--------|

- Slices that run together touch disjoint files; two slices on one file are one slice, or run in order.
- Worker: `ac-worker-quick` for one mechanical file whose edit is fully stated, `ac-worker` for the rest. Do the cross-module or design-heavy slices yourself.
- Send each ready wave (dependencies met, files disjoint), at most three workers in one response, each with the six-section briefing below. A worker reads only its briefing, so fill every section.
- After a wave: compare `git diff --stat` with the slice file lists; a hunk no worker claimed is yours to fix or revert. Then run the per-file checks and related tests of the touched files once for the wave, never the full suite here.
- Fix a worker's small mistakes yourself. Spawn again only for `[BRIEFING GAP]` (repair the briefing) or a tier mismatch (`ac-worker-quick` to `ac-worker`). A dependent slice goes to a fresh worker whose briefing says what the earlier slice produced.

Worker briefing:

```
## 1. Task
Slice <#>: <title>. Overall goal: <the success check>. <what to produce and which existing pattern to apply>
## 2. Expected outcome
Files to Modify: <verbatim from the table>
Done when: <verbatim from the table; a command and its expected result where one exists>
## 3. Must do
- Everything you need is in this briefing; if something is missing, stop and report [BRIEFING GAP].
- <test directive: failing test first for a bug fix; a test after the change for new behaviour in a tested surface; omit when nothing is testable>
- Verify only what you touched: format, lint and analyzer on your files and their tests.
## 4. Must not do
- Do not modify files outside the list, add features, skip or edit tests to pass, add dependencies, or commit.
## 5. Context
<runtime commands, conventions verbatim from CLAUDE.md, pattern references as file:line, reusable code to call instead of rewriting, what earlier slices produced and any gotcha they hit>
## 6. Guardrails
No scope inflation, no premature abstraction, no compatibility shims, no validation of trusted internal input, comments only for a non-obvious why.
```

## 5. Verify

Hold the result to the success check: the changed files clean by their CLI analyzer, the covering tests green (or say nothing covers them), anything user-visible exercised the way a person would. Stop what you started.

## 6. Review

Run the full test suite and the repository lint (in the foreground; they must be green before you report, and a failure counts like a review finding). Then, in one response:

- `ac-oracle`, for every code change, however small: send the diff and the claims it rests on (the success check, the decisions, the research sources). When the work lands as several PRs or merges, each one gets its own review before it merges. Only a change to docs or plain data skips it.
- `skill::ac-qa`, for user-visible work (a screen, a route, a CLI's output) when the user asked for testing or QA, or in away mode; otherwise name `ac-qa` as the next step in the report.

Fix what they confirm and say which findings you left and why. Record each review in the plan file as `Review: ac-oracle <n> findings, <n> fixed` and `QA: <status line>`.

## 7. Report

Result first, in Turkish: what changed, what the review and QA found and what you did about it, the defaults you assumed, and what stayed unverified. Set the plan's rows to their final Status.
