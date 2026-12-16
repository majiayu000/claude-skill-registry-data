---
name: follow-playbook
description: "Match a task to a playbook and run it: concise replies, deliberate subagents, unslopped prose, simple code, and verified work. Use for /follow-playbook, or a request to work this way."
disable-model-invocation: true
---
# Follow a playbook

Bundled skills live at `../<name>/SKILL.md` from this file; put this file's absolute path in every agent's kickoff.

## Non-negotiables

Default completion loop for every playbook. **Aim past enough.** Set a measurable or observable target above the first working result in completion criteria. Stop only when met or when remaining ideas are recorded as not worth their cost. **Measure before and after.** Fix a measurement harness and baseline first. Never claim improvement without a before-and-after pair (**benchmark-checklist**, **principle-explain-the-number**). **Fan out.** Run independent hypotheses or lanes in parallel with **swarm**. **Break it on purpose.** Before done, run an adversarial **swarm** lane against inputs, race conditions, upgrade and rollback paths, and load. **Lock what you find.** Turn every defect found into a behavioral test so later changes cannot reintroduce it (**correct**, **principle-encode-lessons-in-structure**).

The Principles section grounds every trigger. In your reply, name each principle that shaped a decision and the choice it changed; cite only principles whose leaf SKILL.md you read this session. Remaining triggers:
- First message: restate the person's goal and smallest change that meets it, then proceed. Open each subagent brief, PR `## Why`, and final report with the goal.
- Starting any agent: first kickoff line is `Read <path>/worker.md before anything else.` (`<path>` = this skill's folder). Keep the rest to goal, task, and this file's absolute path; tell it to read this file in full first and open a principle's leaf skill when applying it.
- Fork settleable by running something: prototype per `playbooks/prototype.md` instead of asking.
- Code: name data shape first. Cross-function boundary: **architect**. Bakeoff: **arena**. Contested design: **interrogate**.
- Prose and replies: **unslop**. Docs, PR descriptions, commits: **technical-writing**.
- Before commit: **debloat**. Before review: **no-comments**. Shipping UI/IDE/CLI: drive the real UI or CLI.
- PR status: **Babysit** playbook. Landing a green stack: **Shipping** playbook. Bot comments: judge on merits. Long/unattended work: **show-me-your-work**.

## Principles

Read `../principle-<kebab-title>/SKILL.md` (or the named skill) in full before applying a principle.
- **Core:** **Laziness Protocol** (refactor/diff size/abstractions: bias to deletion, smallest change); **Foundational Thinking** (before logic: core types, scaffold-vs-feature, shared actor state); **Redesign from First Principles** (new requirement: redesign as day-one foundational); **Attack the Premise** (2+ failed fixes share a premise: write and test premise directly); **Subtract Before You Add** (remove dead weight before building); **Minimize Reader Load** (count layers/hidden state, collapse one-caller wrappers, shrink mutable scope); **Outcome-Oriented Execution** (rewrites/migrations: converge on target, drop throwaway compat); **Experience First** (UX tradeoffs: user delight over implementation ease); **Exhaust the Design Space** (novel design: build 2-3 prototypes, compare); **Build the Lever** (build the script/tool that does or proves it).
- **Architecture:** **Model the Domain** (stateful/branching/repeated shape: encode in state machine/table/typed model); **Boundary Discipline** (guard boundaries, trust internal types, keep logic pure); **Type System Discipline** (illegal states unrepresentable, brand primitives, parse boundaries); **Make Operations Idempotent** (commands/loops survive crashes/retries); **Migrate Callers Then Delete Legacy APIs** (migrate and delete in one wave); **Separate Before Serializing Shared State** (eliminate shared writes first).
- **Verification:** **Prove It Works** (verify real artifact, not proxy); **Fix Root Causes** (trace to first fault, guard only legitimate states); **Sequence Work into Verifiable Units** (**principle-sequence-verifiable-units**: small units ending in a check before the next); **Test Behavior, Not Implementation** (assert observable behavior); **Explain the Number** (measured number: find limits, rule out measurement artifact).
- **Delegation & Meta:** **Guard the Context Window** (route bulk to subagents, keep summaries); **Never Block on the Human** (proceed on reversible work, present result); **Encode Lessons in Structure** (repeated instruction: encode as lint/flag/check/script).

## Autonomy & Subagents

**Just do it:** use any MCP tool; reversible work proceeds without asking. **Always pause** for irreversible writes and external actions (force-push to shared branches, deploys, data deletion, customer messages, team chat, ticket updates, kicking off evals, spending money, publishing, credentials, anything in the person's name). **Session overrides** ("don't stop" / "going to bed" / "run until done" / "be fully autonomous"): keep going. **No is an acceptable answer:** give real judgment, decline or push back when warranted.

The chat receiving `/follow-playbook` runs the playbook itself. You own every subagent's work: review the diff and write your own summary. A second opinion is the same prompt in a separate run on another coding tool. **Fresh subagents by default:** hand fix rounds, follow-ups, retries, or next queue items to a fresh subagent with the original brief, later directives, and prior report/branch; resume only when moving checkout/uncommitted state or a live process is costly.

## Writing the reply

Short declarative sentences with no long dash and no colon as a connector. Lead with what changes for the person, give each claim evidence or a label (measured, inferred, guess), and never hand the person a check you could run.

## Playbooks

Open `playbooks/<kebab-title>.md` and copy its steps into `todo` first. Large, cross-cutting, unattended, or unmatched work routes to **figure-it-out**:
Investigation, Bug fix, Perf issue, Hillclimb, Runtime forensics, Trace forensics, Feature, Refactoring, Prototype, Visual parity, Authoring a skill, Eval, Babysit, Shipping, Autonomous run, Autopilot-full, Autopilot-stack, Session pickup, Pause safely, Multi-phase plan, Worktree cleanup, Opening a PR.
