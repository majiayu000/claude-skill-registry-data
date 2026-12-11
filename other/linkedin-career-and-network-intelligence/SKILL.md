---
name: linkedin-career-and-network-intelligence
description: Analyses a LinkedIn data export to report profile strength scores, network health, change between two exports, peer position, AI resilience, career direction and next steps for any professional.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn Career and Network Intelligence

A meta skill with 7 prompts built on the user's own LinkedIn data export (Settings, Data privacy, Get a copy of your data). Each prompt returns its own report.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 7 in order.
2. Run one: "Run Prompt 5".
3. If a connected tool already holds an analysed export, read from it. Otherwise read the export files the user attaches.

## Inputs

1. LinkedIn data export (full archive preferred: Profile, Positions, Skills, Connections, Reactions, Comments, Recommendations, Jobs).
2. Optional: a second, older export for comparison.
3. Target role or direction.

## Shared rules

1. Every figure describes the export and its date, not the live profile. State the export date in every output.
2. A metric the export does not contain is "unavailable", never zero.
3. Report connections only as counts, shares and dates. Never name, list or identify an individual connection, their employer, title, email or URL.
4. Peer comparisons use only percentiles or averages from data the user or a tool provides. Never invent benchmark numbers. If none exist, say so.
5. No salary or market rate figures unless the user supplies a source.
6. Recommendations come from the export content, not live market research, unless the user asks for research.

---

## Prompt 1: Profile strength scores

Goal: a scored snapshot across eight dimensions.

Dimensions, each 0 to 100 or "unscored" when evidence is too thin: Network, Engagement, Credibility, Outreach, Content, Career, Learning, Influence. Add an overall score as the mean of scored dimensions.

Scoring guide:
1. Network: size, growth rate, recency of additions.
2. Engagement: reactions and comments given.
3. Credibility: recommendations received, completeness, certifications.
4. Outreach: invitations sent, messages, response patterns if present.
5. Content: posts, articles, consistency.
6. Career: progression, tenure pattern, title growth.
7. Learning: courses, certifications, new skills.
8. Influence: followers, recommendations given, content reach if present.

### Output 1: Score sheet

```
Export date: ...
| Dimension | Score | Evidence used | Main lever to raise it |
Overall: XX (mean of N scored dimensions)
```

---

## Prompt 2: Network summary

Goal: size and activity of the connection base.

Report: total connections, share with email visible, average new connections per month, growth rate, reactions given, comments posted, recommendations given and received, account age in days.

### Output 2: Network table

A two column table (metric, value or unavailable) plus 3 observations.

---

## Prompt 3: Network change between two exports

Goal: what changed between two dated exports.

Report, with both export dates: total in each export, new connections, records no longer present, records with a changed title or company (counts only), additions in the last 90 days and 12 months before the newer export, how far back the network reaches, share of records with company and title.

### Output 3: Change report

A comparison table plus a 3 sentence interpretation. No names.

---

## Prompt 4: Peer position

Goal: where the user stands against comparable professionals.

Steps:
1. Use only supplied percentile data or a connected benchmark source.
2. Show a global percentile and a peer group percentile per dimension when the group is large enough. Otherwise say the peer group is too small.
3. Name the 2 dimensions with the largest gap to the peer median.

### Output 4: Percentile table

```
| Dimension | Global percentile | Peer percentile | Note |
```

---

## Prompt 5: AI resilience and skills plan

Goal: how exposed the user's role is to automation and what to build.

Steps:
1. Classify current skills as AI vulnerable or AI resistant, with a reason each.
2. Give an AI Resilience Score from 0 to 100 and a risk level (low, medium, high), with the reasoning.
3. List skills to build, pivot directions recorded in the data or suggested by the role, strengths to keep, and areas to improve.
4. Give near term (0 to 3 months), medium term (3 to 12 months) and long term (12 months plus) actions.

### Output 5: Resilience report

Score, risk level, two skill lists, three time horizons of actions, strengths and gaps.

---

## Prompt 6: Career trajectory and target role gaps

Goal: where the career is heading and what is missing for the target role.

Steps:
1. Requires positions and, ideally, job application data from the export. If job data is missing, say which export folder to add.
2. Name the trajectory pattern (specialist depth, generalist breadth, management track, pivot in progress).
3. Identify the likely target role from the data or the user's input.
4. List skill gaps, prioritised next steps, two or three common pathways people take into the target role, and insights from past applications (volume, role types, patterns).

### Output 6: Career direction brief

Trajectory, target role, gap table (gap, evidence, action, time), pathways, application insights.

---

## Prompt 7: Integrated 90 day plan

Goal: one plan that combines every report.

Steps:
1. Pick the 5 highest value actions across Outputs 1 to 6.
2. Assign each to a week range with a measurable checkpoint.

### Output 7: Plan

```
| Week | Action | Report it comes from | Checkpoint |
```

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
