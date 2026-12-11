---
name: section-skills
description: 'Builds the LinkedIn Skills section: top 3 pinned skills that cover every target role, 30 to 50 grouped skills in recruiter wording, and an endorsement plan. Use when the user wants skills added, cleaned or reordered. Not for recommendations (use section-recommendations).'
license: MIT
metadata:
  author: Shubham Narkhede
  version: "1.0.0"
  homepage: https://www.shubhamnarkhede.com
  github: https://www.github.com/spnarkhede
---

# LinkedIn Skills Section

Recruiter search has a Skills filter, and only the top 3 skills show without a click. Most profiles pin random skills or list outdated ones. The work is matching the skills recruiters filter for and pinning the three that cover every target role.

## Step 1: Collect inputs

1. Current skills list
2. Up to 3 target roles
3. 3 to 5 job postings
4. Tools and methods the user has used in the last 3 years

## Step 2: Build the skill map

From the postings, list every skill in 3 or more of them, in the exact wording LinkedIn offers (for example "Continuous Integration and Continuous Delivery (CI/CD)"). Compare with the user's list.

| Status | Action |
| --- | --- |
| In postings and used | Add or keep |
| In postings, not used | Do not add. List it as a learning gap |
| Used, not in postings | Keep if relevant, else lower priority |
| Outdated or irrelevant | Remove |

## Step 3: Pin the top 3

Choose three that together cover all target roles. Example for Full Stack, DevOps and GenAI targets: React, Kubernetes, Generative AI.

## Step 4: Group the rest

Aim for 30 to 50 skills, grouped for the user's own overview: languages and frameworks, platform and DevOps, data and AI, quality, ways of working. Link each skill to the role where it was used so it appears under that job.

## Step 5: Endorsements

- Ask 5 to 10 colleagues to endorse the top 3, naming the skill.
- Endorse others first for skills you have seen them use.

## The refusals

- No skill the user cannot defend in a technical interview.
- No soft skill padding (hard working, team player) in place of searchable skills.
- No more than 50 skills.

## Output

The pinned top 3 with one line on why, the grouped list to add, the list to remove, and the learning gaps.

---

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License, see LICENSE.
