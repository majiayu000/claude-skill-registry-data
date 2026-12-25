---
name: software-blueprint
description: Change a project's architecture model under blueprints/ (nodes, links, flows, lifecycles, decisions, roadmap, tours), check it, look at the boards and the explorer, and refresh the README picture
user_invocable: true
source: "@lightstart/blueprint: light blueprint copies this skill into a project and refreshes it; edit the package's skills/software-blueprint.md"
---

# Work on the blueprint

`blueprints/AGENTS.md` is how to model; read it first. The model is `blueprints/blueprint.ts` and the parts under `blueprints/model/`, merged into one tree.

## Before changing anything

1. `light blueprint:inspect <id>` for each node you will touch: its place, links, flows, decisions and source.
2. Find where a node is defined: `grep -rn '"<id>"\|<id>:' blueprints/model blueprints/sources`. A node from a source is changed through `annotate` in a part.

## A change

1. Add or edit nodes, links, flows, machines, decisions or milestones in the part for that area. Planned work gets `status` and `milestone`.
2. `light blueprint:check`: fix every error; fix warnings unless one is deliberate.
3. `light blueprint:build`, then `light blueprint:render <view>` for each view you changed (`map.<parent>`, `flow.<id>`, `machine.<id>`, `data.<parent>`) and look at the PNGs in `blueprints/renders/`. A level that is crowded or tangled is a modelling problem: group, move or relabel, then render again.
4. When the change is something a reader should meet early, add it to a tour.
5. `light blueprint:readme` if the top level changed.

## Reporting

Say which nodes, links, flows and views changed, the check's result, and the renders you looked at. Never claim a check or render without running it.
