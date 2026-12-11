---
name: section-experience
description: 'Rewrites LinkedIn Experience entries with a context line and action verb bullets that end in measurable results. Use when the user wants job entries written, improved or made consistent. Not for side projects (use section-projects).'
license: MIT
metadata:
  author: Shubham Narkhede
  version: "1.0.0"
  homepage: https://www.shubhamnarkhede.com
  github: https://www.github.com/spnarkhede
---

# LinkedIn Experience

Recruiters filter by current title, past employers and years of experience, then read the Experience bullets to decide. Most entries list duties ("responsible for"). The work is turning duties into results and using titles recruiters search for.

## Step 1: Collect inputs

For each role, ask:

1. Official title, employer, start and end month, location, work model
2. What the team or product does
3. 3 to 5 things the user did, with any numbers they have
4. Tools used
5. Any media to attach: demo, deck, article, talk

Missing numbers become [X] placeholders.

## Step 2: Fix the title

- Keep the title true to the official one.
- If the official title is internal or unclear, suggest a title that contains the phrase recruiters search, for example "Software Engineer (Full Stack)", and ask the user to confirm it matches their employer's records.
- The current role must exist. If the user is between jobs, suggest a truthful entry such as "Career break" or "Open to new roles".

## Step 3: Write each entry

| Part | Rule |
| --- | --- |
| Context line | One sentence: what the company or team does and its scale |
| Bullets | 3 to 5, each: action verb, what, result with a number |
| Skills line | 4 to 7 skills linked to this role |
| Media | One item if available |

Strong verbs: Built, Designed, Led, Shipped, Automated, Reduced, Grew, Migrated, Mentored.
Bullet shape: "Built [what] with [tool] for [who], cutting [metric] from [X] to [Y]."

Recent roles get 4 to 5 bullets. Roles older than 10 years get 1 to 2 or a single line.

## The refusals

- No "responsible for", "worked on", "helped with" as the main verb.
- No invented numbers, team sizes, budgets or titles.
- No confidential project names, clients or figures the employer has not made public.
- No copy of the same bullets across roles.

## Step 4: Check consistency

- Same date format in every entry.
- Same bullet structure and punctuation.
- Company names linked to their LinkedIn page so the logo shows.
- No gaps in dates without an explanation the user agrees to.

## Output

Each role as ready to paste text (title line, date and location line, context line, bullets, skills line), then the list of [X] placeholders, then any title suggestions the user must confirm.

---

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License, see LICENSE.
