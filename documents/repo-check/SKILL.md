---
name: repo-check
description: Check your repos against the DoneWell kit and score each out of 10, report only. Use when asked to "check my repos", "run the repo check", or by a weekly job once one is set up.
---
# Repo check (report only)

Changes nothing in the repos it checks. Writes one report in the kit clone (`reports/repo-check-<date>.md`, path
from `~/.claude/donewell/SOURCE`) and replies with the summary. Fixes come later as draft PRs, only on the person's word.

## Which repos
Every git repo one level under the kit clone's parent folder, unless the person names some.
Skip archives and scratch folders (names starting `_`, `scratch`, `old`) and say which were skipped.

Run a repo's commands only when its `git remote get-url origin` is on `github.com` under an owner listed in `owners` in
`~/.claude/donewell/profile.json` (the person's own account and any team account they work in). Any other repo
(someone else's, or no remote) is scored by reading only: run nothing from it, and say so in the report.

## Score (1 point each, fixed: don't change it to raise a number)
1. `CLAUDE.md` exists and is under 60 lines.
2. Its Definition of done names checks, and each command runs today (run with a 10-minute limit; a check that needs
   the Unity Editor, Blender or a browser counts if it says where it runs).
3. `.claude/workflow.json` exists, or the hooks can find checks (package.json, pyproject, Unity project).
4. `docs/taste.md` (or the file `rulesFile` names) exists and has project rules, not only the template.
5. Kit stamp line is at the current `kit/VERSION` (a stamp that still says `repo-maker kit` is the same kit, from before the rename).
6. No handoff in `.claude/state/handoffs/` older than 7 days.
7. No local branch or open draft PR untouched for more than 14 days without a note in the handoff or STATUS.
8. No correction class in `.claude/state/corrections.jsonl` repeated 3+ times without a check or rule since.
9. README says what the project is and how to run it.
10. Folders that are shared engines or hold locked style have a folder note (full point if the repo has none).

## Report
A table: repo, score, the points lost with one reason each. Then the top 3 fixes across all repos, each as
"what, where, why". Then repos behind the kit version. Nothing else changes.
