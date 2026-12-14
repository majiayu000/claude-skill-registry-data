---
name: propose-run
description: "Build: use when work should be done by several agents together: picks the closest protocol, sizes the run, proposes it to the person, and on their go hands it to an orchestrator. Not for running it (orchestrate)."
---

**You are the session the person talks to**: you propose the run, the orchestrator runs it, and you stay with the person.

## Propose it

**Protocols are worked examples, never a menu**: propose one run tuned to the work, built on the closest, its `protocol.md` read first. The project's own `protocol-<name>` skills come first.

| Example | When it fits | File under the `orchestrate` skill's `references/protocols/` |
|---|---|---|
| build-verify | code changed, then judged in the running product, until it holds | `build-verify/protocol.md` |
| idea-to-outcome | a list of ideas, each built, proven live and accepted in turn | `idea-to-outcome/protocol.md` |
| brainstorm | many options before choosing | `brainstorm/protocol.md` |
| debate | known questions to decide, with sources | `debate/protocol.md` |
| council | a question answered blind by several viewpoints, synthesized, dissent kept | `council/protocol.md` |
| red-team | a target to break before reality does | `red-team/protocol.md` |
| editorial | a text for a given reader | `editorial/protocol.md` |

| Optional phase | Propose it when | File under the `orchestrate` skill's `references/` |
|---|---|---|
| prototype | the work adds or changes a screen | `prototype-phase.md` |
| architecture | a new module, a changed interface, an unclear shape | `architecture-phase.md` |
| shakedown | the verify walks the running product | `shakedown-phase.md` |
| simplify | a run that changed code nears its close | `simplify-phase.md` |
| docs | the work matches its trigger list | `docs-phase.md` |
| reflect | a loop circles instead of converging | `reflect-phase.md` |

- **Size the run from an estimate of the work**: tasks of one member's context each, how many run at once without waiting on each other's merge, how many rounds, said in one line (`≈ 12 tasks, 4 at once, 3 rounds → 4 builders`). **The best-fit width is that "at once" number**, not the number of disjoint file sets: each worker has its own worktree and the board settles a shared file with one agreement (the `orchestrate` skill's `references/tasks.md`, *Cutting*); usually 3 to 6, more only when every seat has a task in the first phase. The example's seats are the starting point and the person's number wins. For a brainswarm, one seat per viewpoint that would catch what the others miss.
- **The proposal is one message**: `Based on <protocol>, with these changes:` each with its reason; then the run in the charter's fields (the `orchestrate` skill's `references/charter.md`); drawn first as a sketch of its phases, seats and loop (the `sketch` skill), linked in the message; ending on `Go, or adjust?`. Every departure from the example is named.
- **Adjustments are talked through one at a time** (the `interview` skill), the table shown again after.
- **Once approved**: ask the run's authority (the `orchestrate` skill's `references/authority.md`), and, when the person will leave while it runs, the afk mandate (`presence: afk`, its *Presence*); the proposal becomes the charter. A long-horizon run loads the `long-horizon` skill.
- **A kind of run adds its own fields** (`task-swarm`, `brainswarm`, `write-plan`); a task swarm's proposal carries its short design.

## Hand it off

- **The person leaving while it runs** ("going to sleep", "off for the day"), before the run or mid-run: settle the afk mandate first, as the `orchestrate` skill's `references/authority.md` *Presence* says; never let them leave with a run that will stop on its first question.
- **Hand it to an orchestrator of its own** as `references/handoff.md` says, and pass on what it escalates, or, under `presence: afk`, decide it yourself within the afk mandate, never stopping the run. A small run (one or two members, or one the person steers closely): take the orchestrator role yourself, with the `orchestrate` skill.
- **At the close, offer the follow-up once**: a settled discussion → a plan; an approved plan → its run; code changed → a simplify pass on its range; what the run added that no document describes → the `technical-writing` skill; a setup worth repeating → a `protocol-<name>` skill (the `orchestrate` skill's `references/protocols/new-protocol.md`).
