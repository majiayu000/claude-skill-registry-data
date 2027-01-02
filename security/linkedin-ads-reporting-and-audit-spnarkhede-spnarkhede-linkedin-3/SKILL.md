---
name: linkedin-ads-reporting-and-audit
description: Reports and audits LinkedIn Ads for any advertiser through any connected ads data tool, covering account selection, campaign and ad performance, trends, demographics, period comparisons, full audits and competitor ad research.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn Ads Reporting and Audit

A meta skill with 8 prompts. Read only. Each prompt returns its own report.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 8 in order.
2. Run one: "Run Prompt 6" for a weekly report.

## Inputs

1. Access to the ad account through a connected tool, or an exported report.
2. Account name or id, date range, objective, target CPA or ROAS, currency.

## Shared rules

1. Never auto select an account. When several exist and the request is unclear, ask which one.
2. Hierarchy: campaign group, campaign, ad (creative). Some tools call a campaign an "ad set" and a campaign group a "campaign". Map ids through verified parent ids before aggregating. Never join rows across levels by name.
3. Field and metric names come from the tool's discovery call. Never guess them.
4. Dates: fixed periods use start and end dates; "last N days" uses full days ending yesterday. State the dates. Reuse the same window in follow ups unless the user changes it.
5. Keep accounts and currencies separate. Label account currency versus converted currency. Never add different currencies.
6. Ratios from summed totals: CTR = clicks / impressions x 100; CPC, CPM, CPA and ROAS from totals, never averages of ratios. Zero denominator is n/a. Zero earlier value means "new", not infinite change.
7. Reach is not additive across rows or periods.
8. Demographic breakdowns one at a time. They never identify individuals.
9. Leads, website conversions and clicks are different measures. Do not double count view through and post click.
10. Missing rows mean no returned data, not zero activity. Fewer than 7 days or 10 conversions is a small sample. Treat causes as hypotheses.
11. Never invent spend, leads, names or ids.

---

## Prompt 1: Account discovery and selection

List connected ad accounts with status and currency. Ask the user to pick one if needed.

### Output 1: Account table

---

## Prompt 2: Campaign performance snapshot

Spend, impressions, clicks, CTR, CPC, CPM, conversions, leads, cost per lead, video views and budget per campaign and campaign group for the window. Up to 5 can be selected for comparison.

### Output 2: Snapshot table sorted by spend

---

## Prompt 3: Ad level ranking

Rank ads inside a chosen campaign by the metric the user asks (for example highest CTR, lowest cost per lead), with sample size notes.

### Output 3: Ranked ad table

---

## Prompt 4: Time series trends

Daily or weekly trends of impressions, clicks, CPM, CPC, CTR and spend for up to 5 campaigns or ads. Mark notable changes.

### Output 4: Chart plus 3 observations

---

## Prompt 5: Audience demographic breakdown

One breakdown at a time: job title, job function, seniority, industry, company size, company, country. Spend, results and cost per result per segment, noting privacy thresholds that hide small groups.

### Output 5: Breakdown table

---

## Prompt 6: Weekly report

Last 7 full days versus the 7 before, same scope and conversion definition. Account and campaign totals, derived ratios, percent change, top 3 and bottom 3 campaigns against the objective including zero conversion spend, changes over 20 percent flagged with sample caveats, at most 3 next steps.

### Output 6: Summary, comparison table, evidence for the biggest changes, next steps

---

## Prompt 7: Full account audit

Last 30 full days versus the prior 30. Structure review (groups, campaigns, budgets, schedules, objectives), spend share, CPA and ROAS per entity, flags for zero conversion spend above 2x account CPA (or 10 percent of spend when no CPA), ROAS under 60 percent of account ROAS with at least 10 percent of spend, conversions down over 30 percent with spend flat or up. Awareness objectives judged on reach or click targets. Budget utilisation as a possible constraint only.

### Output 7: Totals vs prior period, evidence table, at most 3 actions

---

## Prompt 8: Competitor ad library research

Search the public ad library for an advertiser's live and past ads: copy, format, targeting shown, impression ranges by country. Summarise patterns and ideas to test, without copying creative.

### Output 8: Competitor ad summary

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
