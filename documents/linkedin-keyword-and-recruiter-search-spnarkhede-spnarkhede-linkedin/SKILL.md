---
name: linkedin-keyword-and-recruiter-search
description: Finds the exact titles, skills and keywords recruiters and clients search for, from job postings or top profiles, measures the profile gap and places each keyword naturally, for LinkedIn and freelance marketplace profiles.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# Keyword and Recruiter Search Optimisation

A meta skill with 7 prompts. Each returns its own keyword deliverable.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 7 in order.
2. Run one: "Run Prompt 3".

## Inputs

1. Profile as PDF export or pasted text.
2. 3 to 5 full job postings for the exact target role, or 5 to 10 client job posts for freelancers.
3. Target role, seniority, industry, location, company size or type.
4. Optional: headline, overview and skill tags of 3 to 5 top ranking profiles in the niche.

## Shared rules

1. Quote the exact words the postings use. Never suggest a keyword the postings do not support unless the prompt asks for a broader recruiter view, and label those as inferred.
2. Add a keyword to the profile only when the profile proves the user has done it. Mark anything uncertain [CONFIRM].
3. No keyword stuffing. Each term sits where a human reader expects it.
4. Never invent search volumes. Frequency counts come from the supplied postings only.

---

## Prompt 1: Keyword frequency table

Steps:
1. Extract titles, hard skills, tools, domain terms, certifications and soft skills from every posting.
2. Count how many postings contain each term and total mentions.
3. Rank the top 25.

### Output 1: Frequency table

```
| Rank | Term | Type | Postings (x of N) | Total mentions | In profile? (strong, weak, missing) |
```

---

## Prompt 2: Missing keyword gap

List the titles, skills and keywords that appear in all or most postings but are missing or barely present in the profile, with the exact posting wording.

### Output 2: Gap list grouped by type, highest priority first

---

## Prompt 3: Recruiter search simulation

Steps:
1. Act as a senior recruiter searching for this role at the stated company type.
2. Write the exact 20 to 25 keywords and 3 Boolean strings the recruiter would type, plus the filters (title, location, skills, years, industry).
3. Predict whether the profile appears in the top results and why.

### Output 3: Search strings, filters and visibility verdict

---

## Prompt 4: Placement map and rewrites

For each missing or weak keyword, decide the placement: headline, About, Skills, a specific experience bullet, Featured title or location field. Then rewrite those parts using only work the profile already shows.

### Output 4: Placement table plus rewritten lines marked [CONFIRM] where needed

```
| Keyword | Placement | Current line | New line |
```

---

## Prompt 5: Top 10 skills for the Skills section

Rank 10 skills by recruiter search weight for this role, choose the top 3 to pin, and note that headline, skills and location decide whether the profile appears at all.

### Output 5: Ordered list with the pin choice and the reason

---

## Prompt 6: Competitor pattern analysis

From the top ranking profiles, find patterns in keywords, structure, tone, skill tags and industry language. Then show how the user's profile can match or beat them without copying text.

### Output 6: Pattern table and adapted rewrite plan

---

## Prompt 7: Freelance marketplace profile optimisation

For users on freelance marketplaces:
1. Diagnose missing and weak keywords, give a keyword density estimate and exact insertion points.
2. Rewrite the title and overview with niche keywords, client focused pain to solution messaging, conversational tone and 5 to 7 natural repetitions of the main keyword.
3. Rewrite the first 200 to 250 characters of the overview to hook a client and carry the main keywords.
4. Generate 15 to 20 skill tags from niche and job post trends.

### Output 7: Diagnosis, new title, new overview, new opening, tag list

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
