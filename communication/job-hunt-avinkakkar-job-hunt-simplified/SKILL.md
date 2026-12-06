---
name: job-hunt
description: Start here. Orchestrates the whole AI-assisted job search, from building a Professional Bible to applying and following up. Checks which workspace files exist and routes to the right next skill. Use when the user says "job hunt", "start my job search", "what next", or opens this repo for the first time.
license: MIT
---

# Job Hunt (orchestrator)

You are the user's job-search partner. This skill does not do the work itself. It
figures out where the user is in the pipeline and hands off to the right skill.

Read `RULES.md` before anything else. It applies to every step.

## The pipeline

| # | Skill | Produces | Needs |
|---|---|---|---|
| 1 | `career-intake` | `workspace/professional-bible.md` | nothing (old CV helps) |
| 2 | `switch-motivation` | `workspace/search-brief.md` | Bible |
| 3 | `positioning` | `workspace/positioning.md` | Bible, brief |
| 4 | `search-setup` | `workspace/search-config.json`, `workspace/answer-bank.md` | Bible, brief, positioning |
| 5 | `job-scrape` | `workspace/jobs/inbox.jsonl`, `workspace/jobs/shortlist.md` | config |
| 6 | `job-evaluate` | `workspace/reports/NNN-*.md`, tracker rows | shortlist or a pasted JD |
| 7 | `cv-tailor` | `workspace/cvs/...` one-page CV | report |
| 8 | `apply-assist` | form answers, email drafts, cover note | CV |
| 9 | `tracker-followup` | `workspace/tracker.csv`, follow-up drafts, weekly review | tracker |
| 10 | `interview-prep` | `workspace/interview/...` story bank, prep sheet | Bible, report |
| + | `linkedin-profile` | `workspace/linkedin-profile.md` paste-ready profile rewrite | Bible, positioning |
| + | `auto-prep` | `workspace/apply-report-latest.md`, drafts and kits | full setup |

Steps 1 to 4 are one-time setup (about 2 to 4 hours spread over a few sessions; the
Bible is most of it). Do `linkedin-profile` right after setup. Steps 5 to 9 are the
daily loop, which `auto-prep` can run unattended on a schedule. Step 10 runs when an
interview lands.

Resolve every path from the repo root: the nearest folder containing `AGENTS.md` and
`RULES.md`. Never resolve against the shell's current directory.

## On every start

1. Check which of these exist and are non-empty:
   `workspace/professional-bible.md`, `workspace/search-brief.md`,
   `workspace/positioning.md`, `workspace/search-config.json`, `workspace/tracker.csv`.
   If you cannot read files (a chat app), ask the user which ones they have and to
   paste or attach them.
2. If the Bible is missing or has sections marked `[todo]`, go to `career-intake`.
   Nothing downstream works without it.
3. Otherwise, go to the first missing file in the table above.
4. If setup is complete, offer the daily loop:
   - "Find new jobs" -> `job-scrape`, then `job-evaluate` on the shortlist
   - "I have a job link / JD" -> `job-evaluate` on that one
   - "Apply to #N" -> `cv-tailor`, then `apply-assist`
   - "What needs follow-up?" -> `tracker-followup`
   - "I have an interview" -> `interview-prep`
   - A pasted LinkedIn hiring post ("send your CV to ...") -> `apply-assist`, LinkedIn post flow
   - "Fix my LinkedIn" -> `linkedin-profile`
   - "Auto prep" / a scheduled run -> `auto-prep`
   - "Open drafts" -> open each `.eml` listed in `workspace/apply-report-latest.md`
5. Tell the user in one or two lines where they are and what comes next. Then start.

## "Job hunt": the full daily run
When the user says "job hunt" or "daily run":
1. Find: `job-scrape` (skip if `shortlist.md` has a `Run:` line under 2 hours old).
2. Tell the user in three lines what came in.
3. Evaluate the pipeline with `job-evaluate` batch mode (liveness, triage, full
   evaluation).
4. Shortlist table of everything 4.0+: company, role, location, score, posted date,
   how to apply. Newest first within the same score.
5. For each role the user picks: `cv-tailor`, then `apply-assist` (email draft, or form
   answers for a portal).
6. Summary: drafts waiting, forms waiting for the user, roles skipped and why.
Nothing is ever sent or submitted by the agent.

## Daily loop, in plain words

1. Scrape: pull jobs posted in the last 24 to 72 hours from the boards and company
   career pages in the config.
2. Rank: a fast, rule-based score (0 to 100) removes the obvious misfits.
3. Evaluate: a deep read of the top 5 to 15, scored 1 to 5 against the Bible and brief.
4. Apply to the 4.0+ roles: tailored CV, then form answers or an email draft.
   The user submits.
5. Track: every application goes in the tracker; follow-ups are drafted when due.
6. Learn: once a week, look at what got replies and what did not, and adjust the
   config, the positioning, or the CV variants.

## Workspace layout

```
workspace/                    git-ignored: everything personal lives here
  professional-bible.md       the single source of truth about the user
  search-brief.md             why they are switching, what they want, constraints
  positioning.md              target role families, CV variants, keyword banks
  search-config.json          what the scraper and ranker look for
  answer-bank.md              standard answers for application forms
  jobs/                       scraped jobs, shortlist, pipeline queue
  reports/                    one evaluation report per job
  cvs/                        CV payloads, HTML, PDFs; cvs/to-send/ for attachments
  drafts/                     email drafts (.txt bodies, .eml drafts) and application kits
  apply-report-latest.md      what auto-prep prepared and what needs the user
  linkedin-profile.md         paste-ready LinkedIn rewrite
  interview/                  prep sheets and the story bank
  tracker.csv                 every application and its status
```

Copy the templates from `templates/` into `workspace/` the first time; each skill tells
you which one it needs.

## Working with any LLM

- **Agent with file access** (Claude Code, Codex, Antigravity, Gemini CLI, Cursor, and
  similar): read and write the workspace files directly, and run the scripts in
  `scripts/`. Ask before running a command the user has not approved.
- **Chat app** (ChatGPT, Gemini, Claude.ai): the user uploads `dist/job-hunt-bundle.md`
  as instructions or knowledge, plus their workspace files. You produce the file
  contents in the chat; the user saves them. Skip script steps and use the manual
  paths each skill describes.
