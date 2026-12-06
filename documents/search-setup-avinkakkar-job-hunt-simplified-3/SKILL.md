---
name: search-setup
description: Builds the machine-readable search configuration (queries, boards, company career pages, gates, scoring weights) and the application answer bank from the Bible, Search Brief, and positioning. Calibrates the ranker on sample postings. Use after positioning, or when the user wants to change what jobs are found or how they are ranked.
license: MIT
---

# Search Setup: config, calibration, answer bank

Paths in this skill are relative to the repo root: the nearest folder containing `AGENTS.md` and `RULES.md`. Read `RULES.md` first if you have not already.

Outputs:
- `workspace/search-config.json` (schema and comments: `templates/search-config.example.json`
  and `docs/search-config.md`)
- `workspace/answer-bank.md` (template: `templates/answer-bank.template.md`)

## 1. Build the config

Start from `templates/search-config.example.json`. Fill it from the user's files:

| Config field | Comes from |
|---|---|
| `search.queries` | Search Brief role families + positioning title patterns. 8 to 25 short queries, the way a recruiter would title the job. |
| `search.locations` | Search Brief cities, written the way boards expect ("Bengaluru, India"). |
| `search.boards` | Channels the user is happy to use: `linkedin`, `indeed`, `glassdoor`, `google`, `zip_recruiter`, `naukri` (via JobSpy), and `foundit`, `iimjobs`, `hirist` (India, direct). |
| `search.foundit_locations` | Foundit city slugs (`bangalore`, `gurgaon`, `mumbai`, `delhi`, `hyderabad`, `noida`). |
| `search.ats_companies` | Dream companies whose careers pages run on Greenhouse, Lever, or Ashby (see below). |
| `gates.*` | Hard limits: experience band, salary floor, recency, cities, exclude titles. |
| `fit.title_patterns`, `fit.skills`, `fit.preferred_sectors`, `fit.demote_terms` | Positioning keyword banks. |
| `fit.salary_target` | Search Brief expected pay, annual, in `gates.currency`. |
| `profile.experience_years`, `profile.my_seniority` | Bible. Seniority ladder: 0 junior, 1 analyst/associate, 2 senior/specialist, 3 manager/lead, 4 senior manager, 5 director/head, 6 C-level. |

**Finding company career boards.** For each dream company, check its careers page link:
- `boards.greenhouse.io/{token}` or `job-boards.greenhouse.io/{token}` -> Greenhouse, token
- `jobs.lever.co/{token}` -> Lever, token
- `jobs.ashbyhq.com/{token}` -> Ashby, token
- `{tenant}.{wd}.myworkdayjobs.com/{site}` -> Workday. Add `{"company", "tenant", "wd",
  "site"}` to `search.workday.sites`. Workday sites rate-limit hard, so the finder only
  scans them in a slow rotation (`per_run` sites a run, each at most once a day, one at a
  time, a 48-hour pause on the first refusal). Leave `enabled: false` until the user
  agrees, and never more than about 30 sites.
Others (SuccessFactors, Taleo, custom sites) usually block scripts. List them under
`manual_check` so the user (or a browser agent, with their consent) checks them by hand
weekly, or in a "deep hunt".

Design notes worth keeping:
- **Gates are binary, fit is scored.** Location, seniority, salary floor, and recency
  decide in or out. They never add score, or every job in the right city looks good.
- **Exclude on the title, demote on the description.** A wrong job family is visible in
  the title. A bad-fit signal (cold-calling targets, a tech stack the user lacks) often
  hides in the description of a well-titled job.
- **Generic words do not count alone.** "Senior Analyst" should not match
  "Senior Strategy Analyst" just because two of three words match. Keep the
  `generic_title_words` list honest.
- **Missing data is neutral.** No salary shown scores 50, not 0 and not 100.

## 2. Calibrate (do not skip)

A config that has never seen real postings is a guess. Calibrate it:

1. Run a first scrape (`job-scrape`) with a wide window (`--hours 168`), or collect 20
   to 40 postings by hand.
2. Run `python scripts/finder/rank.py --explain workspace/jobs/inbox.jsonl` (or, in a
   chat app, score them yourself using `docs/search-config.md` rules).
3. Show the user the top 15 and 10 random rejects with the one-line reasons.
4. Ask: "Which of these would you apply to? Which should not be here? Which reject is
   wrong?"
5. Adjust patterns, excludes, demotes, and weights. Re-run. Stop when the top 15 are
   mostly yes and no reject is a clear yes. Two or three passes is typical.

Record each change and why in `workspace/notes/config-log.md`. Future-you will want to
know why "supply chain" is a demote term.

## 3. Build the answer bank

Application forms ask the same 30 questions. Fill `templates/answer-bank.template.md`
once, from the Bible and the Search Brief, and get the user to confirm every line:
contact details, address, date of birth (only if they agree to share it on forms),
current and expected pay exactly as they state it, notice period, total experience
(in years and months, both ways), work authorization, relocation, languages, gender
and diversity questions (the user decides; "prefer not to say" is always fine),
links, and 80 to 150 word answers to the common open questions (why this company,
why leaving, greatest strength, a project you are proud of).

Never fill a value the user has not confirmed. Unconfirmed lines stay `[ask]`.

## Hand-off
Setup is done. Tell the user how the daily loop works (two lines) and offer to run the
first `job-scrape`.
