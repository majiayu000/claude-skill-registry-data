---
name: linkedin-profile
description: Audits and rewrites the user's LinkedIn profile from the Professional Bible and positioning, so recruiters searching LinkedIn find them for the right roles. Covers a scorecard, headline, About, experience entries, skills, Featured, banner, recommendations, Open to Work settings, and job-board profiles (Naukri, Indeed). Use when the user says "fix my LinkedIn", "review my profile", or after positioning is done.
license: MIT
---

# LinkedIn Profile: be found by recruiters

Recruiters search LinkedIn by title, skills, and location. A profile that matches the
user's positioning brings inbound messages; a stale one costs them roles they never see.

Inputs: the Bible, the Search Brief, `workspace/positioning.md`, and the current profile
(the user pastes it, or attaches the LinkedIn PDF: profile > More > Save to PDF).
Output: `workspace/linkedin-profile.md` with every change ready to paste.

Resolve paths from the repo root (the folder with `AGENTS.md` and `RULES.md`).
Everything written must be true to the Bible. The user makes every change on LinkedIn
themselves; never sign in or edit the profile for them.

## Steps

### 1. Scorecard
Rate each element (good / weak / missing) with a one-line reason: photo, banner,
headline, About, experience entries (duplicates, gaps, missing numbers), skills (top 3
pinned and relevant?), Featured, recommendations, custom URL, location, Open to Work.
Then a **priority order**: the 3 to 5 changes with the biggest effect first.

### 2. Headline (up to 220 characters)
Target title(s) from the positioning, 2 or 3 proof areas, one differentiator. Use the
words recruiters search for. Example shape:
`{Target role} | {Skill area}, {Skill area}, {Skill area} | {Differentiator}`.
Give 2 options.

### 3. About (1,500 to 2,000 characters)
A hook line, what the user does and for whom, 3 to 4 quantified proof points from the
Bible's metrics ledger, the kind of role they want next (only if the search is not
confidential), skills keywords in a final line, and a contact line. Short paragraphs.
First person.

### 4. Experience
For each role: the official title, one context line about the company, and 3 to 5
bullets with numbers, from the Bible. Fix structural problems:
- Merge duplicate positions for the same job (a common mess after promotions or imports).
- One entry per employer per period; promotions as separate positions under one company.
- Confidential clients unnamed, same as on the CV.
Keep a backup of every replaced text at the bottom of the output file.

### 5. Skills
Up to 50, ordered: the top 3 pinned skills match the main target role family. Remove
skills on the Bible's "Never claim" list.

### 6. Featured, banner, URL
- Featured: 2 or 3 items that prove the positioning (a project write-up, a portfolio,
  a post or article).
- Banner (1584 x 396 px): one line of positioning text in the right two thirds (the photo
  covers the bottom left).
- Custom URL: `linkedin.com/in/firstname-lastname`.

### 7. Recommendations
Name 2 or 3 people from the Bible's roles (a manager, a peer who co-led a project, a
client contact where allowed) and draft a short, specific request for each, mentioning
the project they could speak to.

### 8. Visibility settings (the user changes these)
- **Open to Work:** "Recruiters only" if the search is confidential, otherwise all
  members. Job titles from the positioning, locations and work modes from the brief.
- Job alerts for the target titles, posted in the past 24 hours.
- **Other boards:** update the Naukri / Indeed / Foundit profile headline, key skills,
  and resume with the master (portal) CV variant; on Naukri, refreshing the profile
  regularly keeps it visible in recruiter searches.

## Output
`workspace/linkedin-profile.md`: scorecard, priority order, then each section's new text
ready to paste, then backups of the old text. Tell the user which 3 changes to make
today.
