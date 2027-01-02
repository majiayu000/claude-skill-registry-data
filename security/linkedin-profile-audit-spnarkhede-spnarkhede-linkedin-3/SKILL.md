---
name: linkedin-profile-audit
description: 'Audits a full LinkedIn profile against a 14 section checklist and returns a scored report with the top 5 fixes ranked by impact. Use when the user asks for a profile review, audit or score. Not for rewriting one section (use a section skill, for example section-about).'
license: MIT
metadata:
  author: Shubham Narkhede
  version: "1.0.0"
  homepage: https://www.shubhamnarkhede.com
  github: https://www.github.com/spnarkhede
---

# LinkedIn Profile Audit

People ask "is my profile good?" and get a list of 40 tips. This skill scores each section, then ranks the five fixes that would change recruiter results most.

## Step 1: Collect inputs

1. Profile text or a PDF export (More, Save to PDF), or a public profile URL if a browsing tool is available
2. Target role and region
3. One or two job postings, if the user has them

## Step 2: Score each section

Score 0 to 2: 0 missing, 1 present but weak, 2 strong.

| # | Section | Strong means |
| --- | --- | --- |
| 1 | Photo | Recent, face fills most of frame, plain background |
| 2 | Banner | Custom, value line clear of the photo |
| 3 | Headline | Target title in first 60 characters, keywords, no "open to work" text |
| 4 | Custom URL and contact | Personal URL, professional email, website labelled |
| 5 | About | Hook before character 300, first person, numbers, call to action |
| 6 | Featured | 3 to 5 current items that prove the headline |
| 7 | Experience | Current role, action verbs, results with numbers, consistent format |
| 8 | Education | Full degree names, activities |
| 9 | Skills | 30+ relevant skills, top 3 cover target roles |
| 10 | Recommendations | 3+ specific, from different angles |
| 11 | Additional sections | Languages with levels, certifications with dates |
| 12 | Activity | Posts or comments in the last 30 days |
| 13 | Settings | Public profile, Open to Work set as intended, 50+ connections |
| 14 | Keywords | Core posting keywords appear in 3 places |

Total out of 28. Convert to a percentage.

## Step 3: Rank the fixes

Pick the 5 fixes with the most impact on being found and contacted. Headline, current title, Skills and About usually come first. Give each fix as exact text where possible.

## The refusals

- No guesses presented as facts when profile data is missing; mark the section "not provided".
- No invented content in suggested fixes; use [X] for unknown numbers.

## Output

The score table, the total, the top 5 fixes with exact replacement text, and one line on the next section to work on.

---

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License, see LICENSE.
