---
name: merge-to-main
description: Use when the monitoring engineer has said your work may go into main.
---

# merge-to-main

There are no pull requests. Work goes straight into `main` once the engineer says go.

1. Commit everything on your branch; the working tree must be clean.
2. `git fetch origin` then `git rebase origin/main`. Fix conflicts inside your own paths only;
   a conflict anywhere else means stop and ask the lead.
3. Run `pnpm check` (and your package's integration tests if it has them). All green, or stop.
   When render, encode or analyze changed, also run `pnpm golden:run --set smoke` on a Mac.
4. `git push origin HEAD:main`.
5. If the push is rejected because `main` moved, go back to step 2. Never force-push.
6. Report the commit hash on `main`. The lead updates `docs/progress.md`.
7. If CI on `main` goes red after your push, fixing it comes before anything else.
