---
name: magnet-readme
description: Writes the contributor-facing half of an open source README - a "For contributors" section with live stats (contributors, merged PRs, forks), why build here, a first PR in 15 minutes with copy-paste commands, a table of good first changes pointing at real files, bigger ideas for experienced people, a contributors wall, star history, and badges including the Contributor Magnet score. Use when asked to make a README attract contributors, add a contributing section, a contributors wall or star history, or when a repo has users but no contributors.
license: MIT
metadata:
  author: Priyanshu Doshi
  repo: https://github.com/Priyanshu-byte-coder/contributor-magnet
---

# Magnet README

The README sells the project to two audiences. Most READMEs only talk to users; this adds the part that turns a visitor into a contributor.

## Run it

1. **Read the whole README and the project.** Note the stack, what's visually interesting, what the project does that's fun or unusual, and whether a demo mode exists. Get real numbers: `gh api repos/{owner}/{repo} --jq '{stars:.stargazers_count, forks:.forks_count}'`, contributor count (`gh api "repos/{owner}/{repo}/contributors?per_page=1&anon=1" -i | grep -i '^link'`, the last page number), merged PR count (`gh api "search/issues?q=repo:OWNER/NAME+is:pr+is:merged&per_page=1" --jq .total_count`, with the real owner and name).
2. **Pick the blocks** from [references/readme-blocks.md](references/readme-blocks.md) that fit. A small library needs "How to contribute", the good-first-changes table and the contributors wall. A product with traffic can carry the full section.
3. **Write it in the README's existing voice and structure.** Add a "For contributors" section (or improve the existing one) after the user-facing part. Add a contributors link near the top if the README has a navigation row.
4. **Every claim must be true today.** Stats rounded down ("280+"), the review time the maintainer keeps, files in the table that exist, commands that run. Re-check commands from a clean clone if possible.
5. **Show the diff** and keep the rest of the README untouched.

## Principles

- **Make the first step tiny and concrete.** "Pick something small: the CLI's error messages live in `src/messages.ts`" beats "contributions welcome!".
- **Sell the work, not the gratitude.** What will they learn, what's fun, who reviews, where it ships. For example: real users, a modern stack, fun problems (game mechanics, SVG badges, animation), people who review.
- **Show people.** The contributors wall is the reward most contributors get, and it signals that others already did this.
- **Point to living lists**, not static ones: link the `good first issue` query (`no:assignee`), not a hand-maintained list that goes stale.
- **No fake urgency or vanity.** No "🔥 HOT" badges, no star counts that aren't real, no "join 10,000 developers" before it's true.
