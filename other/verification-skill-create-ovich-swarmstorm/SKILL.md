---
name: verification-skill-create
description: "Check: use when a project has no verifier for an area and an agent should from now on judge delivered work alone (done as asked, usable, finished). Produces the project's verify skill, proven by one pass."
---

**One thing is produced, and a later agent works from it alone**: the project's verifier for one focus, `verify-<app>-<focus>` (plain `verify-<app>` while it has one), short enough for an agent arriving cold to read in a minute. **It validates the product, never the code**: everything is reached and judged through the surface the consumer uses; reading the source is done once, here.

**It opens on its role prompt and leaves the judging to the agent**: one paragraph making the agent the product's quality owner through expert roles, written as `references/role-prompt.md` says. Never a checklist: the agent checks the list and stops.

## Before writing

- **Four decisions are the person's**, through the `interview` skill, one at a time, each proposed with its reason: the focus, the inputs and their defaults, the experts, the feature to prove it on.
- **The focus**: what is judged and through what, the candidates drawn from what the project offers its consumers and how it already runs or judges a part of itself, one recommended. **A verifier with that focus exists: stop**, never overwrite one. A plain `verify-<app>` is renamed to its focus when a second is made, on the person's yes.
- **A project skill that already runs the app stays its own**, named in *Run the app* and never reworded; none: the steps go in the verify skill, moved to a skill of their own by a second verifier.
- **From the repository, never asked**: the consumer and what they come for, the interface, how the app starts and signals ready, the tool the agent acts through, where the specification lives (plans, decisions, prototypes, the design language), and **each input a pass depends on, with its default**: the project's decisions first, its code second, the cheapest pass that answers the focus; with a prototype, the reference's fidelity (experience, layout or pixel) is one.
- **The harness reference** for the tool and its observations: `references/web.md`, `api.md`, `service.md`, `cli.md` or `mcp.md`; a tool the agent operates is built as `references/tooling.md` says.

## The skill

**`verify-<app>-<focus>/SKILL.md`** in the project's local skills, in the shape of `references/verify-skill-template.md`, read before the first line.

## Prove it

**One quality pass through the new skill**, on the smallest delivered feature that exercises the focus, as the product stands now, proposed to the person with how it will run, then run by a fresh agent on `swarmstorm:verifier`, its brief the skill's name, the feature as scope and the inputs that differ from the defaults. **Proven when the pass is complete**: every part reached, judged against its inputs, the verdict and findings in its report; `not ready` proves it as well as `ready`, and what it finds on the app is reported, never fixed here. A part it could not reach is the skill's fault: fix it and run again.

**Handoff**: the skill's path, its focus, the pass's report.
