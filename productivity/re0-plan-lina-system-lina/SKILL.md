---
name: re0-plan
description: "Open an iteration's casebook before re0-loop's first turn, seeded with real content the moment the folder exists, never an empty directory. User-invoked, and it assumes the whole set is present. Run when opening a new build cycle in this repo."
disable-model-invocation: true
---
Open `.re0/iteration/active/<version>-<workname>/` and write into it in the same motion, before a single line of `re0-loop`'s cycle runs.

## Goal & Workflow
Repo-specific casebook opener (intentionally non-portable; assumes `re0-loop`, `re0-memo`, `re0-release` are installed) seeding real content at creation so any resumed session keeps context.
1. **Classify weight:** `lightweight` (fix/hardening, no real design surface) vs `full` (warrants design debate).
2. **Create & seed in one step** under `.re0/iteration/active/<version>-<workname>/` (or `planned/` if queued):
   - *lightweight:* write 1-paragraph `RETRO.local.md` (task + why lightweight; `re0-memo` extends it later) and stop.
   - *full:* write `DESIGN.local.md` (thesis, scope, quality gates matching `re0-loop`'s FRAME, including AGENTS.md/README reflection gate if shippable surface changes), confirm via the **readback** skill, and for contestable direction tell the person to run `/macrothink`.
3. *(full)* Write `WORKFLOW.local.md` (cycle-specific numbered steps following `re0-loop` order) and `EVIDENCE.local.md` (gates from `DESIGN.local.md` with required proof, no invented gates).
4. Add cycle link to root `TODO.local.md`; keep refs flat as `REF-<topic>.local.md` (use `refs/` only after >2 files).
5. For `active/`, call the **re0-loop** skill (never call `re0-work` at setup); `planned/` stops here.

## Rules & Verification
- Never leave an empty folder at creation; no padding on lightweight; `<version>` follows `re0-release`'s kind rule (patch for fix, minor for new user-reachable capability; leave unresolved forks provisional); enforce AGENTS.md/README reflection gate (`re0-readme` audit) on shippable changes; never delete cycle artifacts (`negatives-as-corpus`).
- Confirm: folder seeded at creation; `full` has `DESIGN`/`WORKFLOW`/`EVIDENCE` aligned or `lightweight` has 1-paragraph `RETRO`; flat refs; report which path ran and why.
