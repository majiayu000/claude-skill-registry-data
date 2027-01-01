---
name: empstack
description: Workflow for non-trivial engineering tasks. The session-start note says when to invoke it.
---

# empstack

Call the Skill tool for an empstack skill in your skill listing. Read and follow any other, such as **arena**, at `../<name>/SKILL.md` from this file. A playbook title is `playbooks/<title in kebab case>.md`.

**How closely you follow this.** A playbook is a short file of steps and checks for one kind of work. Before your first tool call, say in one line which playbook you take, or why you take none. If you take one, read it next.

## Playbooks

Check Wayfind, then Decide, before any other stage.

- **Wayfind** (Wayfinder): work too big for one session, with no clear way there.
- **Decide** (Prototype, Investigation): a run can settle a design choice, or the user wants an answer, not a change. What to build is the user's call, or they ask to plan → **grill**.
- **Decompose** (Decomposition): settled work to split into tickets.
- **Build** (Bug fix, Refactoring, Perf issue, Hillclimb, Visual parity, Authoring a skill or agent, Eval): a change to make. Bug fix is for a bug that reading the code cannot confirm.
- **Ship** (Opening a PR, Babysit, Shipping, Autopilot-full): a change to land.
- **Any stage** (Autonomous run, Worktree cleanup): a long unattended run, or removing old worktrees.

Large work no playbook fits → **figure-it-out**. Otherwise make the smallest change that does the job.

## Triggers

- Two fixes on one premise failed the same check → `../principle-attack-the-premise/SKILL.md`.
- Designing code, writing prose or docs, committing, shipping UI or a CLI, or a measured number → `references/build.md`.
- Working from a ticket, or under a wayfinder map → `references/tickets.md`.
- A long unattended run → `references/unattended.md`.
