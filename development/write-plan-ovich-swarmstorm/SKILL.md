---
name: write-plan
description: "Build: use when something non-trivial is to be built or reworked and needs an implementation plan, or a plan must be redrawn. Produces, through an interview, one plan document in aiview with its tracker."
---

**The tool**: `T="npx -y swarmstorm@2"`, then `$T <tool> …`; `$T <tool> --help` lists its verbs; Node 22.5 or later.

**One document holds the design and the plan, written for an agent that was not in the conversation**: every decision, its reason and every detail the work needs; nothing settled lives only in chat, and each task points into it. **No code for the thing planned until the plan is approved.**

1. **Open `YYYY-MM-DD-<topic>.plan.md` before the first question** through the `aiview` skill (kind `plan`, tag the topic), its Design and Execution parts as `references/skeleton.md` says. A board on the topic is the starting point: its agreed decisions become rows, their source the board's id, not asked again.
2. **Run the `interview` skill** on the decisions table, writing each section as its decisions land. Declined: its short mode; a row still unasked has source `agent default`. The restatement the person confirmed is the *Intent* line. Several independent systems: one plan each. One plan per increment, stopping where the next would begin.
3. **Every major area is a deep module** (the `deepen-module` skill), in the modules section, or its own `module` document quoted there. **Each guide that applies** (`guide-*` skills, shipped or the project's) gets its decision in the *Guides* section.
4. **No row left open: ask once what else it should cover.**
5. **Settle the phases before the cut**: read `references/phases.md`, then ask `phases:`, `seats:` and `verify:`, one per message, as `references/mandate.md` says.
6. **Cut the phases** (`references/phases.md`, the `orchestrate` skill's `references/tasks.md`) **and draw the tracker** (`references/tracker.md`, from `references/tracker-skeleton.md`); the plan's orchestrator keeps it from then on. After every edit, `$T aiview tracker check <plan>` and `$T decisions <the plan's folder>`.
7. **A cold read before the mandate**: a fresh subagent on the `cold-read` skill, given the plan's id and none of the conversation; talk with it as a peer until you understand each other, write every settled point into the plan, until it says `ready`.
8. **The mandate**: the questions of `references/mandate.md`, answered in the *Mandate* section and the line under the tracker; `tests: at the plan end` adds the tests phase. Whatever it changed, the cold reader reads again until `ready`.
9. **Ask the person to approve.** First offer once the `interview` skill's walkthrough ("Walk you through it before you approve?"); on a yes, write its entries in the interview log and each fact it found into its section, a contradiction being a disagreement. The request opens on the disagreements (`W<n>`, the decisions named), then the `agent default` rows numbered, `contract` first ("4 decisions are mine: confirm them, or name the ones to change"), then the link. A changed `contract` row or phase goal goes back to step 7. The approval goes in the status line with the defaults it confirmed, then `$T aiview plan check <plan>`. Tasks are written at each phase's open, never now.

**One increment at a time**: "I'll plan the whole feature while I have the context" misses what this increment will teach.
