---
name: to-spec
description: Write the plan for a task as a thin spec — intent, test seams, decisions, behaviour-level done criteria — saved under .scratch/. Use whenever you are asked to plan, spec, or design a change before building it, or when the conversation has settled what to build.
---

# to-spec

Turn settled conversation into a **thin Plan**. Capture what was decided; don't re-interview. If intent is still unclear, suggest `/grill-me` first.

**Scale to the task.** A trivial change (a one-line fix, a rename, a message tweak) gets a few lines of Plan in your reply and nothing else: no `.scratch/` file, no seam check, no extras question. This overrides the publish policy and process steps 2–4 below.

**Read-only planning modes.** When the harness is in a mode that forbids edits until the plan is approved (such as Claude Code's plan mode), present the Plan for approval first and write the file once approved.

## Publish policy

1. **Always write local** under `.scratch/<goal-slug>/`, so the plan outlives the session and work can resume from it.
2. **Also mirror to GitHub** only when the user asks for GitHub, or already pointed at an issue URL/id. If `docs/agents/issue-tracker.md` exists, follow its GitHub conventions for that mirror.
3. Never skip the local write, except for a trivial change. Never ask which tracker after a local-only run.

## Process

1. **Orient if needed.** If the touched area isn't already understood, explore it. Prefer any domain vocabulary / decision docs the repo already has; discover them — don't invent a layout.

2. **Sketch test seams.** Prefer existing seams; pick the highest seam that still exercises the behaviour; minimise their number (ideal: one). **Check with the developer before writing:** show the full draft Plan — what/why, seams, decisions, and done criteria — and ask them to confirm the seams and any open decisions. A seam check without the done criteria is incomplete.

3. **Write a thin Plan** into the leaf doc:
   - Undecomposed goal: `.scratch/<goal-slug>/task.md`
   - If the leaf doc already has an Intent (e.g. a slice written by `to-tickets`), fill or replace only the `## Plan` section.
   - If starting fresh, write Intent (short what+why) + Plan.

   Thin Plan contents only:
   - what / why
   - test seams (how it will be verified)
   - implementation decisions
   - behaviour-level `done` criteria

   No brittle file paths or code. Exception: a decision-encoding prototype (schema, type, state machine) may be inlined when the shape *is* the decision.

4. **Ask once about extras.** After the thin Plan is written, ask whether to also include any of: user stories, out of scope, further notes (or other sections the developer names). Default is no. Add only what they pick.

5. **GitHub mirror (opt-in).** If publishing to GitHub, create/update the issue from the same Plan body. Local remains source of truth for resume.

## Leaf shape

```markdown
# <feature title>

## Intent
<what + why>

## Plan
<what/why · test seams · implementation decisions · behaviour-level done criteria>
<!-- optional extras only if the developer asked for them -->
```
