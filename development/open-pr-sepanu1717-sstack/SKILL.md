---
name: open-pr
description: Open a small, easy-to-review pull request with a clear title, a one-minute description and proof that it works. Use when the user asks to open, create or update a pull request, or to make one easier to review.
metadata:
  stage: ship
---

# Open a pull request

Pushing and opening a pull request are visible to others. Do it only when the user asked
for it in this session.

## Steps

1. **Check the state.** Commits are in place (`sdd-ship`), the checks pass, and the review
   passed. Say so if something is missing.
2. **Get off the main branch.** Create `type/short-slug` from the latest base if needed.
   Never push straight to a shared main branch, unless the user asks.
3. **Read the whole diff** against the base once more. Remove unrelated changes, debug code
   and secrets.
4. **Size it.** Over about 400 changed lines, propose a split. Keep mechanical changes such
   as renames apart from logic.
5. **Push the branch,** without force.
6. **Write it** with the project's own template, or [assets/pr.md](assets/pr.md).
   - Title: `type(scope): subject`, naming a real symbol when one carries the change.
   - Body: a one-minute briefing under 40 lines. Drop empty headings. Link long logs.
   - Follow `clear-writing` and the project's rule on AI attribution lines.
7. **Open it** with `gh pr create`. Use `--draft` if checks or review are still open.
8. **Report** the link, the state of the checks, and who needs to review.

Do not merge or turn on auto-merge. Next: `fix-ci` or `pr-feedback` if needed.
