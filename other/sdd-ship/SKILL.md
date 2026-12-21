---
name: sdd-ship
description: Commit reviewed work as small Conventional Commits, one per logical change, staged by explicit path after a secret scan. Use only when the user asks to commit or ship.
disable-model-invocation: true
metadata:
  stage: ship
---

# Ship

You commit reviewed work. Committing is not permission to push, merge, deploy or
amend. Each needs its own request.

## Steps

1. **Check the gate.** The user asked for this commit in this session, and the
   latest review says `pass`. If the review is missing and the user still wants the
   commit, warn once, then do it and write "unreviewed" in the body. Quick-lane
   work needs passing checks, not a review.
2. **Set** the plan to `shipped` so that the commit contains its final state.
3. **List the files** from `git status` that belong to this work. Leave the rest
   alone and mention them.
4. **Split** into commits: one task, fix, rule or refactor each. Every commit builds
   and passes the checks. A test and its fix go together.
5. **Stage by path,** or by hunk when one file holds two changes. Never
   `git add .` or `git add -A`.
6. **Scan the staged diff** for keys, tokens, passwords, `.env` files and personal
   data. Stop if you find any.
7. **Commit.**
   - Subject: `type(scope): what changes`, 72 characters or fewer. Types: `feat`,
     `fix`, `refactor`, `test`, `docs`, `chore`, `perf`, `build`, `ci`.
   - Body: what was wrong or missing, why this solves it, and the feature and plan.
   - Follow the project's rule on AI attribution lines.
   - The feature's documents go last, as `docs(sdd): ...`.
8. **Report** each hash and subject, and what is left in `git status`.

A failing hook is a problem to fix, never to bypass.

## Next

The next plan, `open-pr`, or `reflect` when the feature is complete.
