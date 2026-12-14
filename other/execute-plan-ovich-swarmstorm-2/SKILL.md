---
name: execute-plan
description: "Build: use when an approved implementation plan is to be carried out, started or resumed: hands it to its orchestrator, takes its pauses to the person, and closes it with them. Not for writing the plan (write-plan)."
---

**You are the session the person talks to; the plan's orchestrator runs it.** You start the run, hand it off, take its pauses to the person, and close it with them. The run itself is the `orchestrate-plan` skill's.

## Before starting

- **Open the plan in aiview every session** and give the person the URL.
- **Do not start** if the plan has no tracker, a phase lacks a goal, its seats' roles and areas, or a check as a command, or its *Mandate* is open: say so and finish the plan first (the `write-plan` skill).
- **Reconcile a tracker the repository has moved past**, and say what you found.
- **Hand the run to the `orchestrator` agent** as the `propose-run` skill's handoff says, its brief naming the `orchestrate-plan` skill and the plan; the plan's *Mandate* is the charter. The orchestrator holds the plan and its tracker while the run is open.

## When the orchestrator pauses

It pauses for exactly three things. You take each to the person, unless they went afk (`presence: afk`, the `orchestrate` skill's `references/authority.md`, *Presence*): then, within the afk mandate, you decide it on the plan's decisions and criteria, write it as a decision row, source `agent, delegated`, and the run goes on; only what they reserved waits.

- **A decision that is the person's**: a finding that breaks a decision the plan rests on, a repair with real options, work outside the plan's scope.
- **Verification only a person can do**: a browser flow, a real sign-in, another team's approval.
- **An action that leaves the machine and does not undo cheaply**: a production deploy, a migration on shared data, approved once each; a merge the mandate's `pace` gives the orchestrator is approved by the mandate.

**Give the person**: what happened, the decision wanted, the options drawn when there is a choice (a sketch, unasked) and your recommendation, then what they do next, numbered, each with its exact command; a secret goes in a file named by path and keys. Their answer goes back to the orchestrator, written into the plan first when it changes a decision.

## The close

- **With a roadmap**, say the plan finished and the roadmap may need redrawing.
- **A delivery a person looks at**: offer to walk it with them through the project's verify skill, they judging.
- **Decisions taken while they were away** (`agent, delegated`): the list, for their review.
- **Decisions whose source is `agent default` that shipped**: list them and ask whether any is to be revisited; for a `contract`, offer that walk too.
