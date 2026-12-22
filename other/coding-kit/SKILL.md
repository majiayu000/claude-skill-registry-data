---
name: coding-kit
description: One method for coding work, routed by the task - prove a change works, a security check of your own code, an app rebuilt clean-room, a framework's own rules, a UI design - with the catalog skills installed for it. Use for such work, or a task about tests, security, a rebuild or best practices.
---

## What it is
Hoprig's method for the common kinds of coding work, in one skill. Each use case has one file, read only when the
task needs it. Each file names the catalog skills (its companions) that do a step better when they are installed:
they keep their own updates, and this method stays the floor. The kit is complete without any of them.

## Pick the use case
Read the task, then open only the files it needs (most tasks need one, a few need two).

| The task | Use case | Read |
|---|---|---|
| any change that must be shown to work: a fix, a feature, before saying "done" | prove | [references/prove.md](references/prove.md) |
| auth, permissions, tenants, input, secrets, a dependency advisory, "is this safe", an audit | security | [references/security.md](references/security.md) |
| your own app that does what another app does, rebuilt from what can be seen of it | rebuild | [references/rebuild.md](references/rebuild.md) |
| code written the way its framework recommends: React, Next.js, React Native, Flutter, Postgres, Docker, an MCP server | stack | [references/stack.md](references/stack.md) |
| new screens, a redesign, a design system, a landing page, a clearer flow | design | the skill ui-ux-design (comes with Hoprig) |

- A build or a fix ends with prove: every use case hands its result to [references/prove.md](references/prove.md)
  before the report.
- A goal of several days is planned first with the skill plan-work (comes with Hoprig).
- A one-line change: only the "One line" row of [references/prove.md](references/prove.md).
- The project's own rules win over this kit and over every companion: read them first.

## Companions
Each use-case file ends with a table of its companions: the step and the purpose. For each one:
- When a skill of that name is among this session's skills, read its own SKILL.md before that step and follow it
  for that step. Where it and the use-case file differ, the file's rules hold (scope, proof, the user's yes).
- When it is not there, do the step by the file and say once in the report which skill would help and that the
  user can add it (in Hoprig: Skills, find it, Review, Install).
- Never install a skill, a tool, Python or a package yourself, and never run a companion's script without reading
  what it does.

`hoprig skills kit [use case] [--project <dir>]` lists, for each use case, its companions: installed for the user,
in the project, or not; whether the project's manifests call for one; and the command that adds a missing one. It
reads only this computer and the catalog that comes with Hoprig, and installs nothing. Run it once when a use case
starts, if you do not yet know what is installed.

## The floor for every use case
- Size first: say the size, the scope and what "done" means in one line, then keep to that size.
- Nothing the user did not ask for. Ideas go in one line, "Could also", at the end of the report.
- Ask before anything others see or that is hard to undo: a push, a deploy, a publish, a message sent, a delete.
- Never print a secret: mask it.
- A fault found: fix it and run the check again. The same fault after two rounds: report it instead of circling.
- The report: what changed, what ran with its summary lines, and what was not checked. A skip is a skip.

## Examples
- "Add a refund button and make sure it works": stack (the framework's rules for the form), then prove (the flow
  in a browser with data, empty and failing; through webapp-testing when it is installed).
- "Is our sign-in safe?": security, the quick check of the sign-in code; a full audit only if asked.
- "Build our own version of this booking app": rebuild, which uses design for the screens and prove for each one.
