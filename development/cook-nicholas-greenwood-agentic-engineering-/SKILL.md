---
name: cook
description: turn a broad goal into a linear plan and verified PRs
disable-model-invocation: true
---

stay the orchestrator from investigation through delivery.
own the decisions and handover. handle small tasks yourself and delegate substantial work.
use `/model-routing`. call fable natively in claude code and through `/cross-harness-sub-agent` in codex

## investigate

- start with a way to distinguish real gains from normal variation.
  for example, before optimising performance, build or validate a repeatable benchmark that reflects real use
- establish a baseline and identify what must stay true
- follow the research guidance in `/plan`. have sub-agents including fable explore different approaches.
  give them room to follow leads, build prototypes, run experiments and challenge the premise
- look for easy wins and changes that raise the standard across the system.
  for example, when tightening types, what mistakes could the compiler prevent across the codebase?
- test the most promising idea even if it looks hard. set an ambitious outcome you can demonstrate

## plan

- use `/plan` to write 1 linear plan. include how you'll verify the combined effect of the PRs
- for each PR, read and follow `## loop or mini loop` in `.agents/skills/mini-loop/SKILL.md`.
  record `full loop` or `mini loop` in that PR's plan entry and pass the choice to its owner.
  reassess whenever you add a PR or change its scope, including during delivery
- give a fresh fable session the goal, evidence and saved plan.
  ask where the plan aims too low, how it could fail and what to add, cut or change
- test its suggestions, experimenting where evidence is missing. revise the plan where warranted and proceed straight to delivery

## deliver

read and follow `.agents/skills/orchestrate-multi-pr-work/SKILL.md`.
choose each PR writer with `/model-routing` and set high effort
leave merging to the user unless authorised

- make reversible decisions within the goal. when only the user can settle something, recommend a choice and keep independent work moving
- add, drop, split, combine or reshape PRs as you learn. keep linear, the status file and owners in sync with the revised plan.
  before dropping a parent, rebase or replan its children. stop work on dropped PRs and close any you opened for them
- deliver PRs the user can merge without reviewing code. have owners resolve findings from independent review and verification, then recheck affected work.
  keep PRs with unresolved safety concerns out of the merge list
- before marking the run done, verify the PRs together against the original baseline and what must stay true.
  if the gain is small, revisit the approach even if every PR passed.
  if another pass would materially advance the goal at reasonable cost and risk, take it

## handover

in the orchestration's final report, expand the outcome summary into this handover

- lead with what the PRs together enable, the before and after, and how you checked the main risks. distinguish measured results from expectations
- explain in plain words what each linked PR changes and why it matters, in merge order
- highlight decisions the user may want to revisit, especially product choices. give the reasoning and trade-offs
- for any remaining concern or gap, give its impact, what you tried and the smallest action still needed. flag anything unsafe to merge
