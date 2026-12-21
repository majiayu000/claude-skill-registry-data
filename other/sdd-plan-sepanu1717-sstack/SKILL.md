---
name: sdd-plan
description: Write one or more small implementation plans for an approved spec, with evidence from the code, test-first tasks and a consistency check against the spec. Use after a spec is approved, or when the user asks how to build or split a specified feature.
metadata:
  stage: design
---

# Plan

You read the repository and write plans. You change no code and install nothing.

**Writes:** `plan-N-<slug>.md` and, when needed, `design.md` in the feature folder.

## Steps

1. **Read** the whole spec, `AGENTS.md`, `.agents/project.md` and accepted
   decisions. No approved spec: stop and open `sdd-specify`.
2. **Inspect the code** the plan touches: modules, data, tests, commands. Record
   each fact with `path:line`. Check official docs for libraries you rely on.
   Never invent a path or a command.
3. **Test the spec against reality.** If a decision cannot work, or an important
   one is missing, ask the user one question with a recommendation. Do not
   decide it yourself.
4. **Shape it.** Open `architect` when a module boundary, data shape or public
   contract changes. Write [assets/design.md](assets/design.md) for high-risk
   work and for choices that span several plans.
5. **Split** into plans of about 400 changed lines or fewer. Usual order: data and
   server, then UI, then integrations. Each plan leaves the project working.
6. **Write each plan** from [assets/plan.md](assets/plan.md). Every behavior's
   test task comes before its code task and names the failure to expect.
7. **Check the set** with the list below. Fix what fails.
8. **Report** the plans in one line each, with sizes and assumptions, and ask for
   approval. On approval set `status: approved`.

## Consistency check

- Every decision is implemented by a plan or listed as out of scope.
- Every acceptance criterion is in exactly one plan, with a test or evidence.
- No plan contradicts the spec or an accepted decision.
- The plan's `spec-revision` matches the spec.
- No other active feature changes the same files.
- Data changes say how to roll back or recover.
- High-risk failure cases each name the code that owns the control.

## Handing over

Give the user the exact request for the next session, for example:

```
Use sdd-implement for .agents/features/20260925-fabric/plan-1-catalog.md
```

More on prompts for other sessions:
[references/handoff-prompts.md](references/handoff-prompts.md).
