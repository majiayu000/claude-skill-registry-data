---
name: project-refinement
description: Monthly refinement of everything in projects/ — whether each project's goal, size, shape and status are still right and still worth doing, what should start next, and ideas that should become projects. Builds on the weekly /project-review.
agent: pm
---

# Project refinement

Runs monthly. The weekly `/project-review` (project-assistant) keeps the project files factually up to date:
tasks ticked, Log entries, decisions acted on, handoffs chased. This review asks whether the projects
themselves are still right. Read `projects/README.md` ("Reviews") first.

## Start from the weekly reviews

1. Read `hq-private/reports/projects/current.md` and its history since the last refinement
   (`git log -p --since=<last run> -- reports/projects/current.md`): what moved, what's flagged, and
   the items under **For other roles** addressed to pm. Say in your report which of those you picked up.
2. Read last month's refinement (`hq-private/reports/project-refinement/`, the latest file) for proposals
   still waiting on the maintainer, and check their hq issues.
3. Skim other reports since then for ideas and findings that belong to a project.

## Per project

- **Refine the project itself**: is the goal clear and testable? Is it the right size, or should
  it split/merge? Do "Soon"/"Distant" items now have the feedback they were waiting on (check
  process reports)? Still worth doing?
- For a free-form project that has grown many steps or approval gates, propose the fuller shape
  (Goal / Context / Plan with tagged tasks / Decisions / Log) as a draft in the report; leave
  short projects short.
- Is it really a policy (`projects/README.md`)? Propose the move and a draft of the policy.
- Is it in the folder for its status? Active projects that look finished (propose moving to `projects/done/`)
  or abandoned (propose `projects/shelved/` with a dated reason).

## Across projects

- Dependencies, conflicts, and what should be next to start given capacity and the product line strategies
  (`strategies/<line>.md`): say when a project runs against its line's.
- Ideas raised in process reports that deserve to become projects (draft them for `projects/proposed/`).
- Proposed projects: is any now drafted enough to be ready (move to `projects/ready/`), or better shelved?
- Ready projects that should start given capacity (propose moving to `projects/active/`).
- Ongoing projects: still worth carrying?
- Shelved projects: has anything changed (platform, demand) that makes one worth reviving?

Apply what's plainly right without a decision (a missing `summary:`, a fuller shape the maintainer already
asked for). Everything else is a proposal.

## Output

Write `hq-private/reports/project-refinement/YYYY-MM.md`: a **Handoffs picked up** line, then a
**Refinements** section per project with a proposal (proposed edits as diffs or drafts), then
**Across projects**. Leave out projects with nothing to propose.

Every proposal needing a decision goes in the project's hq issue (label `project` + area, one per project,
per "Issues and PRs" in `AGENTS.md`), linking back to its section here; update the project's existing issue
rather than opening another, with a `<!-- hq:needs-action -->` comment saying what's new.
