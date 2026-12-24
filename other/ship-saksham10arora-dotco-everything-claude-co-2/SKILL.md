---
name: ship
description: Use when the user says "/ecx:ship", "ship the vault", "commit and push my notes", "is it committed", or wants work committed and pushed where Claude Code's built-in /ship does not fit (a notes vault on its default branch, a repo without GitHub, or from Codex). For a GitHub code repo that wants a PR, review and CI watch, point them to the built-in /ship instead.
---

# /ecx:ship: commit, push, prove

Claude Code's built-in `/ship` branches, opens a pull request, reviews it and watches CI. Use that for GitHub code repos. This skill covers what it doesn't: your notes vault (committed straight to its default branch), repos with no GitHub remote, and Codex.

1. Target: no argument means the vault (`$ECX_VAULT`); an argument names a repo. If it is a GitHub code repo and the user wants a PR, tell the user to type `/ship` (Claude Code's built-in one, which only they can start) and stop.
2. `git status --short`. If clean: "nothing to ship" plus the last commit hash, then stop.
3. Branch rule: the vault commits to its default branch. Any other repo never commits to main or master: create or switch to a feature branch first.
4. Split into logical commits by topic (2 to 5 is typical; don't force splits on a tiny change). Conventional messages: `feat:`, `fix:`, `notes:`, `content:`. Stage by path, never `git add -A` over files you did not look at.
5. Push the current branch.
6. Report proof in exactly this shape:

```
Shipped: <n> commits pushed to <branch>
<hash> <message>
<hash> <message>
```

If the push fails, show the real error. Never say shipped when it isn't.
