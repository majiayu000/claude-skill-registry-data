---
name: add-command
description: Use when adding a new edit command (an undoable revision of the edit plan) to packages/edit.
---

# add-command

Every user revision ("remove this cut", "make the bars blue") is an `EditCommand` in
`@reelsmith/edit`: a plain-word `description` plus pure `apply(plan)` and `undo(plan)`, each
returning `Result<EditPlan, PlanIssue[]>`. Turning the user's words into a command call is the
agent's job; this package only takes typed options.

## How a command works

- A factory `(plan, options) => Result<EditCommand, PlanIssue[]>` lives in
  `packages/edit/src/domain/commands/<area>.command.ts`. It addresses items by stable id (or word
  index for captions), never by array position.
- It builds the new value of one plan **slice** (`cuts`, `captions`, `style`, `canvases`,
  `visuals`, `camera`, `grade`, `music`, `sfx`; see `plan-slices.ts`) and hands it to
  `prepareEdit(plan, { key, value, description })`.
- `prepareEdit` parses the resulting plan with `parseEditPlan` (zod plus shape checks), stores
  the slice before and after (defaults filled), and refuses an edit that changes nothing
  (`NO_CHANGE`). Apply and undo only swap that slice when it still holds what they expect
  (`PLAN_CHANGED` otherwise) and parse again, so a command can never produce an invalid plan.
- Expected failures return issues; never throw. Use `itemNotFound` for an unknown id (its hint
  lists the ids that exist) and the `withoutItem` / `withChangedItem` / `sortByStart` /
  `undefinedIfEmpty` helpers in `commands/id-items.ts`.

## Steps

1. Pick the slice. A change that touches two slices is two commands joined with
   `buildComposite` (one user request, undone as one step), not one bigger command.
2. Write the factory in the matching `*.command.ts` (or a new one), with an options object and a
   past-tense description naming the id, e.g. `Removed cut cut-3`. Keep functions ≤ 40 lines.
   Optional sections (visuals, camera, sfx) are dropped when their last item goes.
3. Export it from `packages/edit/src/index.ts`.
4. Add a case to `CASES` in `packages/edit/test/contract/commands.test.ts`. The coverage test
   fails until every exported factory has one. The contract checks: apply then undo is
   deep-equal to the original, nothing mutates the input (plans are deep-frozen), ids stay
   unique, redo gives the same plan, and undo on the wrong plan is `PLAN_CHANGED`.
5. Add behaviour tests next to the command (sorting, unknown ids, `NO_CHANGE`, schema issues).
6. A new plan field needs a new slice: ask the lead to add it to `packages/schema` first, then
   add a reader and writer in `plan-slices.ts` and its path in `slice-command.ts`.
7. `pnpm changeset` for `@reelsmith/edit`, then `pnpm check`.

## Notes

- `buildComposite` prepares each step against the plan the earlier steps produce, and each step
  must leave a valid plan, so order steps to avoid passing through an invalid state (for
  example, remove an old cut before adding one that overlaps it).
- `EditHistory` is linear: undo always reverses the latest applied edit. With
  `{ analysis }` it also rejects edits that `checkPlanAgainstAnalysis` finds errors in.
- Options are typed; validate untrusted JSON at the boundary (the MCP tool) before calling.
