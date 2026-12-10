---
name: grill
description: Use BEFORE decomposing any new feature into slices. Interrogates the feature idea to surface ambiguity, edge cases, and unstated decisions while they're cheap — instead of discovering them at Tier 3 after burned retries. Produces a grilled spec.
---

# Grill

Do NOT start planning or writing code. Ask questions first. Ambiguity resolved here
costs one message; ambiguity discovered mid-slice costs retries, tokens, and rework.

## Method
Ask ONE question at a time (this is a conversation, not a form). Pull threads in
this order, skipping what's already answered:

1. **Actor & outcome** — who does this, and what changes in the world when it works?
2. **The unhappy paths** — what should happen when input is wrong, the network fails,
   the record doesn't exist, two users collide? (Most unstated decisions live here.)
3. **Data shape & lifetime** — what's stored, what's derived, what can be deleted,
   what must never be? Any field that's expensive to change later?
4. **Boundaries** — what is explicitly OUT of scope for this feature? Get a "no" list.
5. **Existing patterns** — does the codebase already do something similar this must
   match? (Check before asking — then confirm.) Name the FEATURES.md entry the work
   belongs to, or the id of the new feature it starts. On the project's first feature,
   settle the layout once and record it as an ADR: one folder per feature
   (`src/<feature>/` with its own tests, `src/shared/` only for code two features use),
   unless the framework fixes where files go. Settle how each feature is verified live:
   locally by default; a check that needs a device, a cloud account or real credentials
   is opt-in, decided here and recorded, never assumed.
6. **Reversal cost** — which decisions here are one-way doors? Decide each one now,
   with the human, and record it as an ADR — no slice may carry an open human decision.
   Ask the risk questions too: what could this delete or overwrite, what can't be
   rolled back, which secrets, money or personal data does it touch, how many users does
   a mistake reach? For personal data, settle why each field is stored, how long it is
   kept, how it is erased and which actions are audited (audit-and-privacy skill). The answers become each slice's hazards, rollback and safeguards
   (risk-gate skill), and a critical one needs the human's authorization before it builds.
7. **UI impact** — does anything a user sees or clicks change? Classify it
   none / minor / major (ui-prototype skill). Anything but none: run that skill now —
   contract, prototype, the human's `tbv approve` — before you stop. Layout,
   hierarchy, states and copy are settled there, not by a builder.
8. **Where it must run** — only when tbv/project.md has no `gate.ci` line yet: does
   the project have CI that must be green before a slice lands (other operating
   systems, devices, a cloud)? Assume none of them. Yes → ask for a command that exits
   0 only when every required job passed at a commit, with `{sha}` where the commit
   goes, and record `- gate.ci: <command>`; no → record `- gate.ci: none`. Commit it.
9. **Human-judgment sweep** — before stopping, check for anything a builder would have
   to ask about: UX wording/layout calls, money, deleting user data, schema choices.
   Every slice this spec produces runs autonomously, so the answer has to be here.

## Stopping rule
Stop when a new question would not change the slice plan, item 7's contract (if any)
is approved, item 8 is recorded, and item 9 finds nothing.
Typically 5-10 questions. Grilling is mandatory for all work, but scale it: a one-slice
bugfix gets one confirming question (expected behavior + what must not change).

## Starting from an onboarding brief
After /init-codebase, its numbered `[ASK USER]` questions come first: what the docs
claim against what the code shows, env vars read but undocumented, paths docs name
that don't exist. Settle each one before the feature questions. An answer with a
load-bearing why becomes an ADR; a dead path or variable becomes a cleanup candidate in
tbv/flags/pending-review.md, never a silent fix.

## Side effects as you go
- New domain term agreed? Add it to the Domain Language table in tbv/project.md.
- A decision with a load-bearing rationale? Offer to record it as an ADR in
  tbv/decisions/ so future sessions don't re-litigate it — Context, Options with
  their trade-offs, Decision, Consequences.
- An architectural boundary the human wants held ("domain never imports infra", "no
  cycles in billing")? Offer it as a rule in tbv/architecture.json, citing the ADR
  (codebase-map skill has the format); the Director commits it on main and the gate's
  `arch` step enforces it on every slice.

## Output
A grilled spec (in conversation, ≤ 30 lines): actor-outcome statement, decided
behaviors including unhappy paths, the out-of-scope "no" list, one-way doors with the
decision taken on each, and `UI: none` or `UI: <minor|major> — <contract path> (approved)`. Then dispatch the planner agent with it.
