---
name: linkedin-analytics-and-performance
description: Analyses LinkedIn content analytics exports or recent posts for any account, builds a dashboard, finds top post patterns, audience fit, growth velocity and timing, and turns them into data backed content recommendations.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn Analytics and Performance

A meta skill with 6 prompts. Each returns its own analysis.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 6 in order.
2. Run one: "Run Prompt 3".

## Inputs

1. LinkedIn analytics export (sheets such as Discovery, Engagement, Top posts, Followers, Demographics), or
2. The last 10 to 15 posts with reactions, comments, reposts and impressions if visible, or
3. A clean sheet of post data the user prepared.

## Shared rules

1. Clean messy headers, merge duplicate post tables into one row per post.
2. Compute with code when available. Use real numbers only. Missing data is "unavailable".
3. Benchmarks only from a cited source. Otherwise compare the account with its own history.
4. Distinguish public counts from private analytics.

---

## Prompt 1: Data extraction and cleaning

Parse every sheet, list date ranges, row counts, and any gaps or anomalies.

### Output 1: Data summary table

---

## Prompt 2: Interactive dashboard

Build one dashboard (dark background, readable number formats such as 67K):
1. Headline cards: total impressions, members reached, new followers, average daily impressions and engagements, engagement rate, posts tracked, total followers.
2. Engagement trend: daily impressions and engagements on two axes, top 3 spike days marked.
3. Follower growth: daily new followers, 7 day moving average, cumulative gain.
4. Post scatter: impressions vs engagements in four quadrants (stars, viral but shallow, niche gold, underperformers), hover shows date and link.
5. Day of week heatmap.
6. Audience bars: job titles, industries, seniority, company size, locations.

### Output 2: Dashboard file

---

## Prompt 3: Performance summary and top post patterns

1. Trajectory: growing, flat or declining, from the trend lines.
2. Engagement rate.
3. Top 10 by impressions and top 10 by engagements: patterns in day, timing, theme, format, hook.
4. High reach low engagement posts and high engagement low reach posts, with what each signals.

### Output 3: Written analysis with numbers

---

## Prompt 4: Audience content fit

Name the core audience from demographics, the topics and formats it is likely to value, segments to lean into and segments to move away from.

### Output 4: Audience brief

---

## Prompt 5: Growth velocity and timing

Average daily follower growth, projections at 30, 60 and 90 days at the current pace, acceleration or slowdown, best days for impressions and for engagement, a recommended schedule.

### Output 5: Velocity and schedule table

---

## Prompt 6: Five data backed content recommendations

For each: angle or topic, the data that supports it, the audience segment, the expected effect based on the account's own patterns. Add 3 content directions from the recent post review and one test to run next.

### Output 6: Recommendation cards

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
