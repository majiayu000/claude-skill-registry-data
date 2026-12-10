---
name: job-matcher
description: Finds real open jobs that fit a resume on companies' Greenhouse, Lever and Ashby boards, ranked with gaps per job. Use when the user is job hunting, asks which openings or companies to target, or wants live job postings matched to their experience.
---

# Job Matcher

Real openings from companies' own job boards, ranked against the user's resume, with an honest verdict on each.

## 1. Intake

Ask for anything missing:

- **Resume** as plain text. If it's a PDF or DOCX, convert it first (`pdftotext resume.pdf resume.txt`, `textutil -convert txt resume.docx` on macOS, `pandoc resume.docx -t plain -o resume.txt`, or the pdf/docx skill) and check that the text came through.
- **Target role**, including the level if they have one ("senior backend engineer").
- **Location** and whether remote works. Boards write places their own way ("San Francisco, CA", "London, UK"), often without the country, so pass a comma list of cities as well as the country (`--location "Berlin,Munich,Germany"`). If few jobs pass the filters (the output says how many), re-run without `--location` and read the locations.
- **Target companies.** Build the list with the user, as `ats:slug` entries:
  - Open each company's careers page. The job links reveal the board: `boards.greenhouse.io/<slug>` or `job-boards.greenhouse.io/<slug>` → `greenhouse:<slug>`, `jobs.lever.co/<slug>` → `lever:<slug>`, `jobs.ashbyhq.com/<slug>` → `ashby:<slug>`.
  - Companies on other systems (Workday, SmartRecruiters, iCIMS, their own site) can't be fetched. Tell the user, and give them the careers URL to check by hand.
  - Never scrape LinkedIn, Indeed, Glassdoor or other job sites. Their terms forbid it. If the user brings a posting from one of those, work from the text they paste.

Save the list to `companies.txt`, one entry per line, so the user can edit it.

## 2. Run

```bash
python3 scripts/find_jobs.py --resume resume.txt --role "backend engineer" \
  --companies companies.txt --location Berlin --remote --top 15
```

Add `--json` for structured output, `--md` for a table, or `--csv > jobs.csv` for a tracker sheet. The CSV comes with empty `status`, `applied_on` and `notes` columns. The script reads only the official public job-board APIs, sends one request at a time, and caches each board for 1 hour (`--cache DIR`). A wrong slug prints `not found (404)` and the run carries on. Exit 2 means bad input or no board answered.

How it scores: title match to the role, the share of the job's listed skills the resume covers, location/remote fit, and seniority distance. The weights are a heuristic, set in `WEIGHTS` at the top of the script. Jobs with no word in common with the role, or in the wrong location, are dropped. It can't tell required skills from nice-to-haves, and it only knows the skills in its vocabulary. The full notes are in the script's docstring and in [references/sources.md](references/sources.md).

## 3. The top 5

Before judging, open each posting (the URL) and read it. The score is only a starting point. For each job:

- **Why it fits**: 2–3 specific overlaps between the resume and the posting.
- **The gaps**: which missing skills are must-haves and which are nice-to-haves (read the posting to tell), plus any requirement the script can't see: years, degree, visa, language, clearance.
- **Verdict**: 🟢 **Apply** (meets nearly all must-haves), 🟡 **Stretch** (one or two real gaps, worth a shot with a strong note), or 🔴 **Skip** (a hard requirement is missing, or the level is wrong). Give one line of reasoning.

## 4. Tailor (offer, don't push)

For each job the user picks, offer 3–5 resume bullets that put the relevant experience first. **Use only facts already in the resume.** Reorder, reword and surface them, but never add a skill, number, employer or project that isn't there. If a gap is real, say so. Suggest how to close it (a small project, a course, a cover-letter line), rather than hiding it.

## 5. Track

Offer to save the shortlist with `--csv > jobs-YYYY-MM-DD.csv`, so the user can paste it into a sheet and fill in status as they apply. On a later run, write to a **new dated file**, never over the old one, which may hold the user's status and notes. Then compare the URLs, so new postings stand out.

## Do not

- Never invent jobs, companies, salaries or dates. Show a salary only when the API returned it. Greenhouse's list endpoint has no pay data, so say "not listed" and leave it there.
- Never scrape sites against their terms, log in anywhere, or bypass a board's limits.
- Never apply, send an email, or submit anything for the user. They apply themselves.
- Never claim a fit score predicts hiring. It's a keyword heuristic.
