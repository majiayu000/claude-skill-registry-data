---
name: rubric-check
description: Checks a marking rubric (CSV or JSON) for points that do not rise level by level, missing or repeated level descriptions, weights off 100 percent and a total off the stated maximum. Use when someone asks "is my rubric consistent", "do the weights add up", "check this grading rubric before I hand it out", or reviews a scoring guide for an assignment. Not for working out students' grades from their scores (use gradebook-check) or alt text and captions in course pages (use course-a11y-check).
license: MIT
metadata:
  pack: edu
  version: 0.7.0
  needs: python3
---

# Rubric check

Produces, for one rubric or a folder of them, every criterion whose levels are out of order, give equal points or lack distinct descriptions, the weight total, and whether the highest points add up to the stated maximum.

## Done when

- `scripts/rubric_check.py` ran on every rubric the user gave, and its RESULT line is reported as it printed it.
- Each failure is named with its criterion and level, and the numbers the script printed (weight total, points total, stated maximum).
- Anything the script could not check (unreadable points or weights, no stated maximum) is listed as not verified, not counted as fine.
- The reply says the check covers structure and sums, not whether the criteria are fair or match the learning outcomes.

End in exactly one state: **pass** (levels, points, descriptions, weights and total check out), **fail** (points that fall or tie between levels, a level with no description or the same description as another, weights not adding up to 100 percent, a total that differs from the stated maximum, a criterion with one level), **not verified** (name what could not be checked and why), or **blocked** (no rubric found, an unreadable file, columns the script cannot map).

## Needs

| Need | Check | If missing |
|---|---|---|
| python3 | `python3 --version` | end as blocked |
| The rubric | a CSV with one row per criterion and level, or a .json rubric, or a folder of them | ask for an export; end as blocked |
| The stated maximum | `max_points` in the file, a max column, or the number the user gives | without it the total is not verified; ask "out of how many points?" |

A rubric in a document or spreadsheet grid is not read directly. Export it as CSV with the columns criterion, weight, level, points, description (and max_points if it has one), or as JSON in the shape `--help` shows.

## Steps

The script is `scripts/rubric_check.py` in this skill's folder. In Claude Code that is `"${CLAUDE_SKILL_DIR}/scripts/rubric_check.py"`.

1. **Check needs.** Find the rubric file or folder. Read its header row or top-level keys; do not judge the rubric by eye.
2. **Run the check.**
   ```
   python3 scripts/rubric_check.py <rubric.csv | rubric.json | folder> [--max 20] [--require-weights]
   ```
   - `--max` gives the stated maximum when the file has none. If the file states one too, the script warns and uses `--max`.
   - `--require-weights` fails a rubric with no weights; without it an unweighted rubric counts each criterion by its points.
   - Levels may be listed lowest first or best first; an `order` or `rank` column, when present, sets the order.
3. **If blocked on columns.** The script prints the columns it saw. Map them, for example `--map criterion="Row" --map points="Marks"`, and run again. Say which mapping was used.
4. **Report.** End state first. Then each FAIL with its criterion and level, the NOT VERIFIED items, and the warnings (very short descriptions, many levels, a weight that differs from the criterion's share of the points) marked as judgement calls the user may ignore.

## Rules

- Report the script's numbers. Do not re-add the weights or points by eye or quote a corrected figure the script did not print.
- Never edit the rubric. Suggest the fix (which weight, which level) and leave the change to the user.
- A stated maximum of 100 on a weighted rubric is read as a percentage score; say so when the script prints that note.
- Limits (levels per criterion, short-description length, weight tolerance) come from `references/rubric-limits.json`. They are mstack defaults, not a school's or board's policy; say so if the user asks where a limit comes from.
- Whether a criterion is fair, valid or aligned to an outcome is the teacher's call. This check does not grade the rubric's content.

## Not for

- Students' weighted totals, dropped scores, late penalties or letter grades → use `gradebook-check`.
- Alt text, captions, headings and link text in course pages → use `course-a11y-check`.
- Plain rules on any CSV (unique ids, no blanks) → use `data-check`.
- Writing a rubric from scratch or marking a student's work.

## Level

- beginner: explain why points that fall at a higher level confuse markers, and the difference between weights and raw points.
- standard: as written.
- expert: the FAIL and NOT VERIFIED lines and the RESULT line. Every check runs at every level.
