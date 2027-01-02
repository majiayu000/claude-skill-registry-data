---
name: section-education
description: 'Writes LinkedIn Education entries with full degree names, focus areas, thesis and activities. Use when the user wants education entries added, completed or improved. Not for certifications or languages (use section-extras).'
license: MIT
metadata:
  author: Shubham Narkhede
  version: "1.0.0"
  homepage: https://www.shubhamnarkhede.com
  github: https://www.github.com/spnarkhede
---

# LinkedIn Education

Recruiters filter by school and degree, and some search for full degree names. Most entries show only a short form like "MSc". The work is complete, searchable entries that add proof beyond the grade.

## Step 1: Collect inputs

For each institution:

1. Full institution name
2. Exact degree title and field, as on the certificate
3. Start and end year
4. Focus areas, thesis title and result
5. Activities: clubs, student jobs, leadership roles, competitions
6. Grade, only if the user wants it shown

## Step 2: Write each entry

| Field | Rule |
| --- | --- |
| School | Full official name, linked to its LinkedIn page |
| Degree | Spelled out: "Master of Science" not "MSc" |
| Field of study | As on the certificate |
| Dates | Years only |
| Description | Focus, thesis in one line, 1 to 3 activities |

List the most recent institution first. Include study abroad, online degrees and bootcamps that matter for the target role.

## Step 3: Grades and dates

- Show a grade only if it helps. For German employers, a converted grade (for example 1.7) may read better than a foreign scale. Ask the user.
- If dates reveal a gap the user prefers not to explain, they may leave the graduation year out. Mention this as an option, never as advice to hide facts.

## The refusals

- No degree, honour or grade the user did not earn.
- No change to the official degree title. Suggest adding the common short form in the description instead.

## Output

Each entry as ready to paste text, most recent first, with any fields the user still needs to confirm.

---

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License, see LICENSE.
