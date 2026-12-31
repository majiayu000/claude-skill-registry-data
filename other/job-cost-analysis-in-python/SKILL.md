---
name: job-cost-analysis-in-python
description: Write and run a Python (pandas) script that analyses a construction job cost export — budget versus actual, cost to date, committed cost, variance and trends by job, phase and cost code — validating the columns, reporting every excluded row and showing the arithmetic an accountant can check. Use when someone has a job cost report, WIP, cost detail or general ledger export from Sage, Viewpoint Vista, Procore, Foundation, CMiC, Quickbooks or a spreadsheet and wants analysis, a variance report or an automated monthly cost review.
license: CC BY 4.0
section: Automation and analysis
tags: job-cost, python, analysis, automation
updated: 2026-12-07
source: construction-prompts/prompts/11-automation-and-analysis/02-job-cost-analysis-in-python.md
---

# Job cost analysis in Python or pandas

Your accounting system will give you a job cost export but not the analysis you want, and the work is
repetitive enough to script rather than rebuild in a spreadsheet every month.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can. If you can open the file, inspect its columns and a few rows first.

- **The export** — The file, or its column names with what each one means.
- **What you want to know** — The questions (which jobs are over budget, which cost codes are trending
  badly, labour hours against estimate).
- **Metrics and levels** — Variance, percent spent, cost per unit, at job, phase or cost code level.
- **Warning conditions** — What should be flagged (for example, spent above 90% of budget with less
  than 80% complete).
- **Cost code list** — The valid codes, if available, to catch miscoding.

## Instructions

1. Inspect the file if you can: columns, data types, row count, a sample. Confirm the meaning of each
   column with the user rather than guessing (a "cost" column can be actual, committed or both).
2. Write a script that:
   1. loads the file and checks the expected columns, failing with a clear message if the export format
      has changed;
   2. cleans the obvious problems and reports what it changed: job number formats, cost code padding,
      duplicate rows, blank coding, numbers stored as text;
   3. computes the metrics at the levels asked;
   4. flags the rows or jobs that meet the warning conditions;
   5. writes a summary CSV and prints a short plain-text report.
3. Never silently drop rows. Print how many rows were excluded and why, and make the totals reconcile:
   total in = total analysed + total excluded.
4. Use only the standard library plus pandas, and show the arithmetic in comments.
5. Run it on the file if you can, and show the reconciliation line and the report.
6. List the assumptions a finance person should confirm: posting lag, accruals, how committed cost is
   recorded, and whether retention is in the figures.

## What good output looks like

- Counts and reports every excluded row, so the analysis can be reconciled to the ledger.
- Shows the arithmetic in comments, which is how a controller verifies it without reading code.
- States its assumptions about cost coding and posting lag, because those decide whether the numbers
  mean what they appear to.

## Follow-ups

- "Add a month-over-month trend per job and cost code, and flag anything changing by more than 10 percent."
- "Add a check for hours coded to a cost code that does not exist in our code list."
- "Turn the summary into a one-page report I can paste into a Monday meeting pack."

## Worked example

[examples/monthly-variance-report.md](examples/monthly-variance-report.md) — a monthly variance script for
a cost-detail export.

## Guardrails

Keep real job cost data inside your own systems: do not paste exports containing rates, margins or
payroll detail into consumer tier tools. The script is a tool, not an accounting record, and
anything it reports must reconcile to the ledger before anyone acts on it.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
