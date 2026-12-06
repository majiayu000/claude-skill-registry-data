---
name: auto-prep
description: The unattended run, scheduled 1 to 3 times a day or started with "auto prep". Finds new jobs, evaluates the best few, builds CVs and email drafts or application kits for the 4.0+ roles, and writes one report of what is waiting for the user. Never sends, never submits, never asks questions mid-run. Use for scheduled or headless runs.
license: MIT
---

# Auto Prep: applications ready when you sit down

Read `RULES.md` first. The user is not at the computer while this runs. Do not ask
anything: decide, do the work, and write anything that needs their decision into the
report. **Never send an email, never submit a form, never sign in.**

Resolve every path from the repo root (the folder containing `AGENTS.md` and
`RULES.md`), not from the current directory.

## Preconditions
`workspace/professional-bible.md`, `search-brief.md`, `positioning.md`,
`search-config.json`, and `answer-bank.md` must exist and be verified. If any is
missing, write that into the report and stop.

## Steps

1. **Find.** If `workspace/jobs/shortlist.md` has a `Run:` line less than 2 hours old,
   skip this. Otherwise run `python scripts/finder/hunt.py --hours 24` (`--hours 72` if
   the last run was more than a day ago). On the first run of the day, also do a short
   "deep hunt" if web search is available: search the career pages of the companies in
   `search.manual_check` and the Search Brief's dream list for roles posted in the last
   week, and add on-target ones to `workspace/jobs/pipeline.md`.
2. **Pick at most 10** pending lines from `workspace/jobs/pipeline.md` (the finder has
   already expired lines older than `shortlist.expire_days`). Order: lines marked
   `priority`, then newest posting date, then highest finder score. Skip lines marked
   `[!]`. Leave the rest for the next run.
3. **Evaluate** each with `job-evaluate` (liveness, triage, full evaluation, report,
   tracker row with status `Evaluated`). Mark the pipeline line `- [x]`.
4. **For each 4.0+ role:** build the CV with `cv-tailor`. Below 4.0: no CV; list it with
   the reason. Hard mismatches are listed, not built.
5. **Prepare the application** (`apply-assist`):
   - The posting gives an email address: write both email variants and make the `.eml`
     draft with `scripts/email_draft.py` **without** `--open`, so drafts do not pile up
     on screen.
   - Portal application: write the application kit (and, optionally, a kit `.eml`
     addressed to the user).
   - Only addresses that appear in the posting. Never guessed ones.
6. **Write the report** `workspace/apply-report-latest.md`, and a dated copy in
   `workspace/apply-reports/{YYYY-MM-DD-HHmm}.md`:
   - Run time, and what the finder brought in (fetched, new, queued)
   - A table of everything prepared: company, role, score, CV keyword match, posted
     date, apply by (email address or portal link), draft or kit path, suggested send
     time (see `apply-assist`)
   - Roles skipped, with one-line reasons
   - **Needs you:** every decision left for the user
7. Finish by printing the report path and a five-line summary.

When the user is back and says "open drafts", open each `.eml` from the report for them
to review and send, one at a time.

## Scheduling it (headless commands)

Run from the repo folder, after the finder (or let step 1 run it):

| Tool | Command |
|---|---|
| Claude Code | `claude -p "auto prep"` |
| Codex | `codex exec "Run the auto-prep skill in skills/auto-prep/SKILL.md"` |
| Antigravity CLI | `agy -p "auto prep"` |
| Gemini CLI (legacy) | `gemini -p "auto prep"` |

Put the command in Windows Task Scheduler, cron, or launchd (`docs/scheduling.md`), or
use your tool's own scheduled-tasks feature. Headless runs may need permission to run
`python` and write to `workspace/`; grant only that.

---
*Credit: the unattended prepare-but-never-send loop builds on the author's own scheduled
workflow and on career-ops' pipeline and batch modes (MIT License). See CREDITS.md.*
