---
name: linkedin-ads-optimization-and-management
description: Finds wasted spend, winners to scale, delivery problems, pacing gaps and targeting issues in any LinkedIn Ads account, and stages campaign launches and edits through confirmed previews only.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn Ads Optimisation and Management

A meta skill with 8 prompts. Analysis is read only. Every change is staged, previewed and applied only after a yes.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 8 in order. No change is applied during a run all.
2. Run one: "Run Prompt 1".

## Inputs

1. Connected ads tool with read and, for changes, write access.
2. Account, objective, target CPA or ROAS, monthly budget and currency, time zone.

## Shared rules

1. All rules of the reporting skill apply (hierarchy mapping, dates, currencies, ratios, sample sizes).
2. Change workflow: resolve the exact entity id, build parameters from the tool's schema, show the concrete change ("Pause campaign 'Q3 Leads' (id ...)?"), apply only after an explicit yes, read back the entity and report the real result.
3. A proposal is not a completed change. If a step fails, stop dependent steps and explain.
4. Budgets are absolute amounts in the account's major currency unit (100.00 means one hundred). To raise by a percentage, read the current budget and compute the new amount. A total budget needs an end date. A group total cap limits its campaigns; never add parent and child budgets.
5. Never pause the only converting campaign without explaining the consequence.
6. Never invent targeting values or ids. Missing facet values come from the user or the ads manager UI.
7. If the tool cannot do a step, give the exact manual step in the ads manager.

---

## Prompt 1: Wasted spend

Last 30 full days. Among active campaigns with measurable goals flag: zero conversions with spend above 2x target CPA (or account CPA), ROAS under 60 percent of account ROAS with at least 10 percent of spend, CPA above 1.7x account CPA when value is missing. With no CPA at all, flag over 10 percent of spend for investigation only. Exclude awareness and brand protection goals. Label the sum "flagged spend", and the 30 day run rate as an estimate.

### Output 1: Findings table (entity, spend, objective, conversions, CPA or ROAS, sample, reason) and optional staged pauses

---

## Prompt 2: Winners to scale

Last 14 full days split into two 7 day periods. Candidates meet target in both periods with at least 10 conversions each. Compare daily spend with the daily cap for headroom. Recommend a first step of 10 to 20 percent within the total budget and a 7 day check. Never promise proportional returns.

### Output 2: Candidate ranking and staged budget proposals

---

## Prompt 3: Delivery and campaign health

Last 8 full days daily. Compare yesterday with the prior 7 day daily average. Flag explicit zero impressions after prior delivery, spend down over 50 percent, conversions down over 30 percent with spend flat or up. Check status and flight dates before alerting. Give one diagnostic step per issue as a hypothesis.

### Output 3: Alert list or "no anomalies in the available daily data"

---

## Prompt 4: Monthly budget pacing

Month to date spend including paused entities. Per active entity: projection = month to date + last 7 day daily average x remaining eligible flight days. Respect start and end dates and time zone. On track = 95 to 105 percent of target. Label new campaign forecasts provisional.

### Output 4: Pacing summary and per entity table, with staged adjustments if asked

---

## Prompt 5: B2B audience targeting review

Read targeting per campaign: include and exclude clauses, geography, job and company facets, audience expansion, objective. Compare with the intended audience. Flag contradictions, missing geography or unintended expansion only when the fields show them. For a change, build the complete targeting object preserving unrelated clauses, show before and after, stage it.

### Output 5: Targeting inventory, issues, staged edit

---

## Prompt 6: Launch a campaign

Collect objective, currency, budget type and amount, dates and time zone, geography, audience, destination and creatives. Stage the group (draft), then the campaign (draft) with the real parent id, then ads. One object at a time with preview and yes. Activation is a separate confirmed change.

### Output 6: Created ids, draft states, remaining setup

---

## Prompt 7: Sponsor an existing post

Resolve the destination campaign, get the exact post URL or id, explain that this sponsors an existing post and does not create one, stage the creative as paused or draft, report the returned status. Never promise approval.

### Output 7: Linked post, campaign, status

---

## Prompt 8: Flight control, renames and other edits

Map groups to campaigns with caps and schedules, present a before and after table, stage date, cap, pause, enable, rename, schedule or targeting changes. A completed campaign may need a schedule extension before resuming. Optional: custom formula fields and scheduled data exports, confirming source, destination and schedule first, never asking for secrets in chat.

### Output 8: Before and after table and applied changes

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
