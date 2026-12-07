---
name: planning-and-handoff
description: How to agree a plan for work that spans several files, layers or sittings, and how to leave a handoff when you stop. Use when work is bigger than one sitting, or when you stop with work still open.
metadata:
  scope: shared
---

# Planning and handoff

## The rule

Bigger work goes wrong at the start, not the end. A change that spans several files, layers or sittings gets a plan the engineer has agreed before any code is written, kept wherever "Where we track work" in `AGENTS.md` says. When you stop, whether the work is done, blocked or just paused, you leave a handoff in the same place, written for someone with none of your context.

## Steps

1. **Find the open decisions.** Scope (what's in and what's out), anything a client depends on, new packages, and every item under "When you stop and ask" in `AGENTS.md`.
2. **Ask about each one on its own.** Give the options, say which one you recommend and why in a sentence. One question per decision, so the engineer can answer each quickly.
3. **Don't ask what you can reasonably decide.** A small choice that's easy to undo isn't a question: pick the likely option, say which, and carry on.
4. **Say the scope back.** One short paragraph of what will and won't change. Start only when the engineer agrees.
5. **Write the plan where the work is tracked.** If `AGENTS.md` says not set, ask the engineer once (an issue in GitHub, Jira or Azure Boards, the pull request description, or a Markdown file they name) and offer to fill in that line. Until then, keep the plan in the conversation. Break it into phases, each with concrete items as checkboxes and the commands that prove the phase is done.
6. **Keep the plan current.** Tick items as they finish, run a phase's checks before you start the next one, and change the plan rather than quietly doing something else.
7. **Leave a handoff as you stop.** Add it wherever the plan lives:
   - **Done:** what changed, with the files.
   - **Checked:** which commands you ran and what they showed. Say plainly if anything failed or was skipped.
   - **Left:** the unticked items, in order.
   - **Open questions:** anything waiting on the engineer.

## Example

``` markdown
## Phase 1: Add the GetReviewsByAuthor query
- [ ] Query, handler and validator in `src/Application/Reviews`
- [ ] Repository method and its integration test

Checks: `dotnet build`, `dotnet test`, `dotnet format --verify-no-changes`
```

Each item is a task you could finish ("Validate the star rating on update"), not a theme ("improve reviews"). Checks are commands anyone can run, not "try it by hand".

## Don't

- Set up a tracker, board or workflow to hold the plan.
- Bundle several decisions into a wall of text.
- Tick an item you haven't checked.
- Write the handoff from memory later.

## Check

The plan and the latest handoff are where "Where we track work" says. Every ticked item has a check that was run, and everything waiting on the engineer is listed under open questions.
