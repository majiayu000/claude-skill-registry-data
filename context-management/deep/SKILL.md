---
name: deep
description: Only when you type /deep. Research, a plan with a checkable predicate and a long run to /preship.
disable-model-invocation: true
---

# deep

credit: Dex Horthy's "No Vibes Allowed" talk. the context window is the only lever, so progress goes into files at every boundary.

typed with no task: the open `## cooking` entry is the task. keep its branch, research and plan, redo nothing.

this session is at ${CLAUDE_EFFORT} effort (you see the variable's name: `printenv CLAUDE_EFFORT`). first get [cook](../cook/SKILL.md):

- **high or above:** a file read, never as a skill: its `effort` would pull xhigh or max down to high.
- **low or medium:** load `cook` as a skill, which lifts the turn to high, and again on later turns by its own rule. tell the user once that `/effort xhigh` holds for the run, until `/preship` writes the block at medium.

cook's cap, model table, build lane, review points, verify tiers and ending all hold here. pstack runs the machinery if installed. a pstack playbook is not a skill: load `pstack:poteto-mode` only to open its `playbooks/<name>.md`, and follow that file under the RULES.md overlay. below, `<notes>` is the brain's `~/vault/projects/<repo>/` if installed, else the repo's gitignored `.claude/`.

## 0. size it first

the user called it: xhigh or max on the seats cook's table gives them, up to 4 subagents in flight, inside the cap. brownfield, unfamiliar, "still broken" twice or a failed swarm: sections 1 to 3, then build per the plan. the user steps away and wants it done when they are back: all of it. not for: one or two files with an obvious approach, anything the user wants to watch live, a call only their taste settles (prototype it and show them). one of these anyway: say so in one line, keep the research and the plan short, go on. a cap of 0 (a ram alert, or memory under cook's line): the main thread builds, one piece at a time, the cold reads wait until it clears, and the `reviewed:` line says so. not clear by `/preship`: [its gate](../preship/SKILL.md#the-gate) decides.

past about 40 percent of a context, quality drops. a bloated or apologising context is restarted from the last file, never resteered. subagents exist for context control, not job titles.

each lane's report file is `<notes>/plans/<date>-<topic>-<lane>-report.md`, what comes back per cook's [report rule](../cook/SKILL.md#2-the-build-lane), so the coordinator does not compact mid run. a builder writes its own. a reviewer edits nothing: its block comes back whole, the coordinator saves it to that lane's report file before it hands out a fix, and the trail gets one row with the verdict and each finding argued or parked.

## 1. research, read only

- the repo's `.claude/CLAUDE.md`, the tbd, `AGENTS.md`, any known issues doc.
- pstack `how` for how it works, `why` for why it is shaped so, `recall` for what was already done. without pstack: read only explorers, a narrow brief each.
- an empirical fork gets a quick prototype, not a question to the user.
- output `<notes>/research/<date>-<topic>-research.md`: files and lines, the real flow, what was run for real, what could not be verified. no recommendations. where a tracker and the code disagree, that is a finding.

## 2. plan

`<notes>/plans/<date>-<topic>-plan.md`, in the shape of [notes.md](../playbook/references/notes.md#plans). in the brain, its first line: `hub: [[<repo>]] · log: [[<repo>-log]] · open: [[<repo>-tbd]]`.

- **many prs:** pstack's `multi-phase-plan` playbook skeleton, every heading kept in its order and none added, the edge case register in its risks appendix. check the plan against the skeleton by hand, heading by heading, and again after every fix, until nothing is off. every `opening-a-pr` step and merge box reads "stop at /preship". the live lanes run as a rolling window inside the cap.
- **one run:** pstack `figure-it-out` phases A and B written down, or by hand: the predicate, the quantified scope, how much proof each phase needs, the phase list.

deep adds to that shape (with the pstack skeleton, these and notes.md's decisions table go under the skeleton's own headings):

- **the exit predicate** as its done line: the command and the output that means done ([numbers](../cook/references/lanes.md#the-goal-line)).
- in the register, a row for anything on a timer: it records the step it reached, reruns from there, not from zero, and alerts before the user finds it broken.
- phases riskiest unknown first, builders on disjoint files.
- **the budget**: wall clock, max iterations, and the point where it stops to report instead of spinning.

## 3. the cold read, then the gate

1. **cold read,** cook's first review point, before the user sees the plan: `/review` on the plan's path. fix the plan or argue each point in it.
2. **the gate, the user present.** they read the plan. the pieces it is sure of start on the stage and log path below while they read, the rest waits for their go. start those first, then end the turn with the plan's path, what waits for their go, and one question, so it reaches the user word for word: [the grant's](../playbook/references/briefs.md#a-run-grant), the predicate as its finish line. under it, cook's `/goal` line built from the exit predicate. it stops at `/preship`, never at merged.
3. **the gate, the user away** (they said so, [the one definition](../playbook/references/briefs.md#when-the-user-is-away)). the gate holds no builder. the plan's decisions for the user park under `## the user, now` with your pick as the default, and builders start on the stage and log path. one ping carries the plan's link and the grant question. a yes turns on commits from there.

the stage and log path, and what a yes covers: [a run grant](../playbook/references/briefs.md#a-run-grant). the trail carries the state.

## 4. the run

| shape | pstack | state lives in |
|---|---|---|
| one task to one predicate, hours | the `autonomous-run` playbook | trail plus the tbd |
| one ambitious run, bespoke phases | `figure-it-out` phases C to E, looped as the `autonomous-run` playbook | trail plus the tbd |
| multi-day program, many prs | the `autonomous-run` playbook, one run per pr, in order | the plan's phase list plus the tbd |

without pstack: the same loop by hand, with `/loop` to wake.

cook's build lane holds. phase builders are briefed directly, never through pstack's full feature or bug-fix playbook (a design panel, a worktree and a pr flow per phase makes a big pr take a day), as a pipeline as wide as the cap, each with its slice of the predicate.

**the run loop.**

- the predicate is the plan's, word for word. never relax it to declare victory. a plateau is not a stop.
- wake through `/loop`: a watcher for an event (ci, a build), a 30 minute heartbeat otherwise, its prompt in plain words (`go on from ## cooking`), never `/deep`: a timer cannot run this skill. every wake runs cook's cap and budget checks, reads `## cooking`, then the predicate.
- each iteration: the smallest change the evidence justifies, verify it, commit only under the grant, revert what did not help.
- side discoveries: fix what is local and reversible. "its own pr" becomes a tbd line.
- anything outward, a one way door or a taste call parks (cook section 4). route around it, keep going.

## 5. trail and state

- **trail:** one row per iteration (what was tried, the result, kept or reverted) to `<notes>/plans/<date>-<topic>-trail.tsv` (the brain may keep it in `~/vault/decisions/`), linked from the plan. pstack `show-me-your-work` writes it, else append by hand. a change of direction also gets a line in the plan's decisions.
- **`## cooking`** adds the grant, the plan and trail paths and the last verified predicate state, rewritten after every iteration: a crash gives no warning.
- **after a compact, a clear or a crash:** pstack's `session-pickup` playbook, or read `## cooking`, the trail, the plan, `git status` and `git log`. either way open cook's file again first: a file read does not survive a compact. name the resume point, redo nothing. after a clear or a crash only the user can type `/deep` again, so `next:` in `## cooking` says it.
- **pause:** pstack's `pause-safely` playbook, but the `wip:` commit only under a grant, and the resume note goes into `## cooking`, not `/tmp`.

## 6. prove it

- the predicate checked on the real artifact, never a subagent's self report, on the surface the user uses. phone means a phone size.
- cook's third review point, the full tier beside it. on a contested design or any hard diff, pstack `interrogate` first, for its verdict only, on cook's final review row.

## 7. end at /preship

cook's ending, the grant line deleted there. the report: the predicate and its final state, iterations, what landed locally, what was discarded, what is parked for the user, their move.

## when it goes wrong

- off track twice on the same point: kill the context, restart from the plan and trail with a note on the dead end.
- research that turned out wrong is fixed in the research note before replanning.
- the deep lane fails twice end to end: the thinking is wrong, not the process. back to the plan with the user before a third run.
