---
name: ship
description: This skill should be used when work in this repository is ready to leave the branch - "open a PR", "ship it", "is this done", "merge it", "write the PR description", "add screenshots to the PR". It covers review, independent play, screenshots, the privacy re-read, the title that becomes the release note, and merging.
---

# Ship a change

A merged `feat` or `fix` reaches kids' boards by itself, first as a beta and days later as a stable release. Nobody
looks at it again on the way, so the checks happen here.

1. **Review.** One code review of the finished change by an agent that did not write it: the `reviewer` agent for saves,
   screen flow, time, radio, layout or a large change, `/code-review` for the rest. Fix each real finding or say why
   not. `/simplify` is optional, before the review. Green CI is not a review.
2. **Play.** If a player can notice the change, use the `playtest` skill on the final build. A later edit to that flow
   means playing it again. Changes to docs or code that no player can notice skip this.
3. **Check.** `make check`; the commit hook runs it for the app you touched. The full suite and the firmware build run on the PR, so read their
   result there. If CI catches what a hook should have (formatting, lint, `make check`, function size), fix the hook.
4. **Shoot the screens** that are new or changed, with the `tour` skill:
   ```bash
   python3 tools/gallery.py --cols 3 apps/porthole/docs/<feature>/pr.png a.bmp b.bmp c.bmp   # --pixel for pixel art
   ```
   Commit the picture and embed it by commit, since a relative path does not render in a PR:
   `![what it shows](https://raw.githubusercontent.com/dreamiurg/porthole/<sha>/apps/porthole/docs/<feature>/pr.png)`.
   Shoot again after changing the screen.
5. **Write the PR** from the template. The title becomes the commit and the release note, so use words a player would
   ("Commit titles" in the root `AGENTS.md`). `Before:` and `After:` describe what a player meets. Add Kid news with the
   `kid-news` skill.
6. **Re-read it all as a stranger**: title, body, diff, screenshots. The repository is public (root rule 8). Check the
   text with `python3 tools/privacy_check.py text < body.md`. It does not catch everything.
   Call a playtester by role ("a child of 8"), never by a name: GitHub knows private words that this check does not.
7. **Merge** by squash once Required Checks is green. Never tag by hand.

Say what was not checked on a real board. The simulator cannot show frame rate, tilt or touch feel.
