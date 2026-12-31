---
name: cost-to-complete-forecast
description: Build or review a construction cost report forecast — budget, committed, spent, cost to complete, estimate at completion (EAC), variance and margin by cost code or package, with risks and opportunities — and explain the movement since last month in plain words. Use when a project manager, quantity surveyor or commercial manager needs a monthly cost report, cost value reconciliation (CVR), forecast final cost, estimate at completion, or asks why the margin moved or whether the job will make money.
license: CC BY 4.0
section: Contracts and commercial
tags: cost-report, forecast, commercial
updated: 2026-12-07
source: original (construction-agent-skills)
---

# Cost-to-complete forecast

It is month end and you need the cost-to-complete forecast, the estimate at completion and the margin,
with the movement since last month explained. The job cost system has the spend; the forecast and the
explanation are up to you.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can. Never fill a forecast with your own estimate of cost.

- **The cost lines** — By cost code or package: budget, committed (orders and subcontracts), spent to date,
  and the user's view of cost to complete. An export is best.
- **Revenue** — Contract sum, approved changes, pending changes, and the value certified to date.
- **Last month's report** — Last month's forecast by line, to explain the movement.
- **Risks and opportunities** — Known items with a value and a likelihood.
- **Progress** — Percent complete by package, or the programme position.

## Instructions

1. For each line compute: estimate at completion = spent + cost to complete; variance = budget − EAC;
   and flag lines where committed is above EAC (an order has been placed for more than the forecast),
   where spent is above committed (uncommitted spend), or where cost to complete is zero on a line that is
   not finished.
2. Where the user has not given cost to complete, show it as missing. If they ask for a method, offer:
   remaining budget (assumes the rest goes to plan), performance-based (spend ÷ percent complete — say
   that it extrapolates the past), or the user's own bottom-up figure. Label which method was used.
3. Total the forecast cost, the forecast revenue (contract sum + approved changes, with pending changes
   shown separately), and the forecast margin. Show margin with and without pending changes.
4. Explain the movement since last month: the three lines that moved most, and why, in plain words.
5. List risks and opportunities separately with their values, and do not put them in the forecast unless
   the user says so.
6. Use the job-cost analysis script from the
   [job cost analysis skill](../job-cost-analysis-in-python/SKILL.md) if the user has a large export.

## What good output looks like

- The arithmetic is shown and can be traced back to the export.
- The forecast says which method produced each cost-to-complete figure.
- The movement is explained by line, so the director can ask the right person.

## Follow-ups

- "Write the one-paragraph summary for the directors' report."
- "Which three lines need a bottom-up re-forecast before next month?"
- "Show the margin trend over the last six months."

## Worked example

[examples/school-month-9-forecast.md](examples/school-month-9-forecast.md) — a month 9 forecast with a
margin fade.

## Guardrails

A forecast is a management judgement, and the people accountable for the job own it. Keep cost and margin
data out of consumer tier tools, and reconcile the figures to the accounts before they are reported.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
