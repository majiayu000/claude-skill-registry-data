---
name: linkedin-experience-section-builder
description: Rewrites LinkedIn Experience entries for any role with impact bullets, XYZ and ARCTIC formulas, story format, accomplishment mining, sparse role expansion and job description vocabulary, flagging every missing metric.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn Experience Section Builder

A meta skill with 7 prompts. Each prompt rewrites the Experience section in a distinct style and returns a full before and after.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 7 in order.
2. Run one: "Run Prompt 2".
3. Prompt 1 runs first when metrics are thin, because its answers feed every rewrite.

## Inputs

1. Every role: employer, title, dates, location, current description or bullets.
2. Target role, industry and seniority.
3. 3 to 5 target job descriptions or a keyword list.
4. Known results, numbers, team sizes, budgets, users, markets.

## Shared rules

1. Preserve employer, exact title, dates and every real metric.
2. Never claim team leadership, architecture ownership, AI products or business results without evidence.
3. Missing numbers become [METRIC NEEDED: suggested metric type]. Never guess a number.
4. Banned openers: responsible for, worked on, helped with, assisted, participated in, various. Banned clichés: spearheaded, championed, leveraged synergies, drove alignment, owned the vision.
5. Use the exact vocabulary of the target job descriptions when it truthfully describes the work. If the postings say "agentic workflows", do not write "AI assistants".
6. Lead each role with its most impressive bullet, not the oldest.
7. Show before and after side by side.

---

## Prompt 1: Accomplishment mining

Goal: find the achievement hidden inside each duty.

Steps:
1. For each raw bullet, decide: duty only, or accomplishment hiding inside.
2. Ask one precise question per bullet that would pull out the number or result (for example: "How many requests per day did this system handle before and after?").
3. Group the questions by role in one message.

### Output 1: Mining sheet

```
| Role | Raw line | Hidden accomplishment | Question to ask you |
```

---

## Prompt 2: Impact bullets (verb, scope, outcome, impact)

Structure per bullet: strong verb + specific scope or scale + measurable outcome + business impact.
Rules: 3 bullets per role maximum, each with at least one number or a [METRIC NEEDED] flag.

### Output 2: Rewrite per role

```
ROLE: Title, Employer, Dates
Before: ...
After:
1. ...
2. ...
3. ...
Metric gaps: ...
```

---

## Prompt 3: XYZ formula

Structure: "Accomplished X, measured by Y, by doing Z". Up to 5 bullets per role, ordered by relevance to the target role.

### Output 3: XYZ rewrite per role

---

## Prompt 4: Business problem frame

Structure per role:
1. One opening line on the business problem the user owned.
2. Three to five bullets with measurable outcomes.
3. One closing line on what changed because of the work.
Replace weak verbs with ownership language. Under 200 words per role. Cover the last 3 to 5 roles.

### Output 4: Problem framed entries

---

## Prompt 5: Story format (context, challenge, action, result)

Rules: 50 to 60 characters per line, a line break after every sentence, no duty lists, reads like a short post. Open with a hook about what the user did, not the title. 8 to 12 lines per role. Rewrite the top 2 roles.

### Output 5: Story entries

---

## Prompt 6: ARCTIC deep rewrite

For each bullet cover: Action (strong verb), Result (quantified), Context (problem or challenge), Timeframe, Impact (business, customer or team value), Creative (how the user innovated). Keep each bullet to one or two lines after applying the frame.

### Output 6: ARCTIC bullets per role

---

## Prompt 7: Sparse role expansion

Goal: turn a thin role into a professional entry.

Steps:
1. Take the user's plain language memory of the role (3 to 5 sentences).
2. Expand into scope, key responsibilities and 2 to 3 implied achievements in the vocabulary of the industry.
3. Mark every implied achievement as [CONFIRM] until the user agrees it is true.

### Output 7: Expanded entry with confirmation list

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
