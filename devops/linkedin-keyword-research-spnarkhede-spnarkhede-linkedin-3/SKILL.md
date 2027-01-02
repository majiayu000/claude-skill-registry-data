---
name: linkedin-keyword-research
description: 'Extracts the job titles, skills, domain terms and certifications recruiters search for from 3 to 5 job postings, and maps the gaps in a LinkedIn profile. Use when the user wants to know which keywords matter for a target role. Not for a full profile score (use linkedin-profile-audit).'
license: MIT
metadata:
  author: Shubham Narkhede
  version: "1.0.0"
  homepage: https://www.shubhamnarkhede.com
  github: https://www.github.com/spnarkhede
---

# LinkedIn Keyword Research

Recruiters search with the words in their job postings, and LinkedIn Recruiter can now turn a pasted job description into filters. A profile that uses different words does not appear. The work is finding the shared words across postings and placing them where search reads them.

## Step 1: Collect postings

Ask for 3 to 5 current postings for the same target role, plus the user's profile text (headline, About, Experience, Skills). If the user has search tools available, offer to find postings for the role and region. Collect postings in each language the user targets separately.

## Step 2: Extract and count

List every term in four groups, and count how many postings contain it:

| Group | Examples |
| --- | --- |
| Job titles | Full Stack Engineer, Softwareentwickler |
| Hard skills | React, Kubernetes, Python, SAP S/4HANA |
| Domain terms | Automotive, functional safety, MLOps |
| Certifications | AWS Certified, CKA, PMP |

Core keywords appear in 3 or more postings. Ignore soft words like motivated or team player; they are not search terms.

## Step 3: Compare with the profile

For each core keyword, check if the profile contains it, in which section, and in the exact wording.

| Keyword | Postings (n of 5) | In profile? | Where to add |
| --- | --- | --- | --- |

## Step 4: Placement plan

Each core keyword should appear in 3 places: headline or current title, About or Experience text, and Skills. Write both short and long forms once, for example "Continuous Integration (CI/CD)".

## The refusals

- No advice to add skills the user does not have. List those as learning gaps.
- No keyword stuffing in a list inside the About text.

## Output

The ranked keyword table, a score (core keywords found out of total), the placement plan, and the learning gaps.

---

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License, see LICENSE.
