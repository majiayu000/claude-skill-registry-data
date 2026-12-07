---
name: magnet-issues
description: Turns a codebase into a backlog of specific, claimable contributor issues - good first issues, help wanted and advanced tasks - each with what and why, the files to start from, acceptance criteria and a difficulty level. Scans for leads (TODOs, untested modules, missing translation keys, oversized files, missing tooling), verifies each against the code, de-duplicates against every existing issue, and files them in a paced batch after a dry run. Use when asked to create good first issues, write issues for contributors, fill the backlog before Hacktoberfest/GSSoC/a program, or when a repo has contributors but nothing for them to work on.
license: MIT
metadata:
  author: Priyanshu Doshi
  repo: https://github.com/Priyanshu-byte-coder/contributor-magnet
---

# Magnet issues

Running out of good issues is the most common reason a repo can't take more contributors. A good batch, written from real gaps in the code before a program starts, can carry the whole program. Knowing which issues not to file matters as much.

## Run it

1. **Ask how many and what kind.** The right number is about what the maintainer can review in the next 2–4 weeks, plus a buffer of 30%. During a program, more; outside one, 8–15 open beginner issues is plenty. Ask about areas to avoid (code being rewritten, anything that adds cost or crawlable pages, product decisions not yet made).
2. **Find leads:**
   ```bash
   node <this skill>/scripts/scan.mjs <repo> --out leads.json
   ```
   TODO/FIXME comments, source files no test mentions (small ones first), translation files missing keys, files over 800 lines, missing `test`/`lint` scripts or CI. Then add the leads a scan can't see: read the README and docs for gaps, open the app or run the CLI and note rough edges, read recent bug reports and discussions, check accessibility basics and error handling.
3. **Verify every lead in the code.** Open the file. Confirm the problem exists and the fix is what you think. A scan can report pages "without an `<h1>`" when the heading lives in a shared component. File only what you've confirmed.
4. **Write each issue** with the anatomy and level rubric in [references/issue-recipes.md](references/issue-recipes.md). Mix the batch: about 50% beginner, 35% intermediate, 15% advanced. Don't file 40 issues of one kind (see the test-flood lesson in the recipes).
5. **Put the batch in a JSON file** (`[{ "title", "body", "labels": [] }]`) and dry-run it:
   ```bash
   node <this skill>/scripts/file-issues.mjs issues.json            # dry run
   node <this skill>/scripts/file-issues.mjs issues.json --create   # after the user approves
   ```
   It skips titles that match any existing open or closed issue, rejects thin bodies and unknown labels, and waits 2s between creations. Show the dry-run output and get a yes before `--create`.
6. **Report** what was filed, grouped by level, with links.

## Keep the backlog healthy

- Pin one "Start here" issue or Discussion that links the beginner issues and explains `/assign`.
- When a beginner issue is merged, the merged-thanks bot points the contributor to `help wanted`. Make sure some exist.
- Close issues that no longer apply. A stale backlog wastes newcomers' first hour.
- Re-run the scan before each program and after big refactors.

## Don't

- Don't file issues you haven't verified in the code.
- Don't file mass test-only issues ("add tests for X" × 40). They attract mock-everything tests that pass review by name and protect nothing, asserting only that mocks were called.
- Don't file issues that commit the project to a feature the maintainer hasn't agreed to.
- Don't split one change into five issues to inflate program points. Contributors notice, and programs penalise it.
