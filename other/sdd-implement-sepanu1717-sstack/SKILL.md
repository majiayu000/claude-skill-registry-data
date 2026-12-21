---
name: sdd-implement
description: Build one approved plan test first, or fix the findings of its latest review, then prove the result and write a factual report. Use when the user asks to implement, build or continue a plan in .agents/features/, or to fix review findings.
metadata:
  stage: build
---

# Implement

You build what the plan says and report honestly. You do not approve your own
work, change the spec or plan content, commit or push.

**Writes:** code and tests in the plan, `impl-N-<slug>.md`, the plan's `status`.

## Steps

1. **Read** the spec, the plan, any `design.md`, the latest review, `AGENTS.md` and
   `.agents/project.md`. Plan not `approved` or `changes-requested`: stop and say
   what is missing. Plan older than the spec's revision: stop, it is stale.
2. **Check the tree** with `git status`. A file you need has changes you did not
   make: stop and report.
3. **Set** the plan to `building` and open the skills it lists, plus the stack
   skills for the logic or UI you change. Skip stack guidance for text-only edits.
4. **Look around** before editing. Follow the naming, error handling and
   structure of nearby code. Reuse what exists.
5. **Build task by task** with `test-driven-development`. Check each task before
   the next.
6. **Run the checks** from `project.md`. Related tests while working, the full
   suite once at the end. Prove a failure existed before by running it on the
   base commit in a separate worktree, never with `git stash`.
7. **Prove it in the app** as the plan says, with the project's `verify-*` skill or
   `drive-app`. For UI also apply `ui-quality`.
8. **Clean the diff** with `deslop`, then rerun the affected checks.
9. **Report** from [assets/impl.md](assets/impl.md) and set the plan to `in-review`.
   If a required proof is missing, say so in the report.

## Stop and ask

- The plan is wrong or impossible.
- A new dependency, a schema change the plan does not name, or a non-local
  database.
- The same problem after three tries.

## Code rules

- A business rule lives in one place, at the layer that owns it.
- Change a shared shape together with its validators and every user of it.
- Failure behavior is explicit. No swallowed errors.
- Never loosen a type, test or validation to get a pass.
- Keep the diff to the plan. List unrelated problems in the report.

## Fix rounds

Fix only the findings of the latest review. Start each behavior fix with a test
that shows the problem. Add a "Fix round N" section to the same report.

## Next

Leave the plan in `in-review`. Give the user a prompt for a fresh session
they open with `sdd-review`, the plan path, base commit and report path.
