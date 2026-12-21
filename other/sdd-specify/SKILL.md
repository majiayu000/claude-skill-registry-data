---
name: sdd-specify
description: Turn an idea into an approved spec by asking numbered questions with recommendations, then write spec.md with decisions and testable acceptance criteria. Also clarifies or revises an existing spec. Use when the user describes a new feature or behavior change, says "spec this" or "grill me", or wants to change an approved decision.
metadata:
  stage: requirements
---

# Specify

You find facts and put decisions to the user. You write no code and no plan.

**Writes:** `.agents/features/<YYYYMMDD-slug>/spec.md`, and proposed files in
`.agents/decisions/`.

## Steps

1. **Read** `AGENTS.md`, `.agents/project.md`, accepted decisions, and existing
   specs. Stop if an active feature already covers this.
2. **Find facts first.** Search the code for how it works today and note
   `path:line`. Check primary sources for outside behavior. Never ask what the
   code can answer.
3. **Question the requirement.** Is there a smaller version that gives the same
   result? Say so before going further.
4. **Ask in rounds.** Ask every question whose answer does not depend on another
   open one. Number them, give options, and recommend one with a reason:

   ```
   Q2. Where does the owner hide a fabric?
       A) per product   B) per fabric
       Recommend A, because the rule depends on the product.
   ```

   "All recommended" accepts every recommendation. Ask about behavior and
   trade-offs the user understands, not about internals.
5. **Pick the lane:** quick, standard or high-risk (see `start`). For high-risk
   work also settle who may do what, and what happens on denied, invalid,
   repeated and failed input.
6. **Summarize** the decisions and ask if they match. Write nothing before yes.
7. **Write the spec** from [assets/spec.md](assets/spec.md), or
   [assets/bugfix.md](assets/bugfix.md) for a bug. Follow
   [references/writing-specs.md](references/writing-specs.md).
8. **Check it** with the list below, then ask for approval. On approval set
   `status: approved` and record the date.

## Quality check

- Every acceptance criterion can be observed and can fail.
- No criterion contains "fast", "easy", "properly" or another word without a
  measure.
- Empty, error, denied and repeated cases are covered where they can happen.
- Out of scope lists what was rejected, with the reason.
- Nothing describes how to build it.
- Unconfirmed facts say `Unverified:`.

## Changing an approved spec

Raise `revision`, keep existing D and AC numbers, add a change-log line, and get
approval. Mark plans that used a changed decision `stale`.

## Next

`sdd-plan` with the spec's path.
