---
name: pay-application-check
description: Check a construction payment application, progress claim or pay app (AIA G702/G703-style schedule of values, interim valuation or subcontractor application) — the arithmetic, percent complete against previous, retention, previously certified amounts, stored materials, change orders and over-billing — and list what to query before certifying or submitting. Use when someone asks to review, check, audit or reconcile a pay application, payment claim, application for payment, requisition or interim valuation.
license: CC BY 4.0
section: Contracts and commercial
tags: payment, commercial, review
updated: 2026-12-07
source: original (construction-agent-skills)
---

# Pay application check

A payment application has landed — your subcontractor's, or your own before it goes to the client — and
it needs checking before anyone signs it. Most errors are arithmetic, carried-forward figures and billing
ahead of the work.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can.

- **The application** — The schedule of values or line items for this period: scheduled value, previous
  completed, this period, stored materials. A CSV or a pasted spreadsheet is best.
- **The previous certificate** — What was certified last time, line by line if possible.
- **Retention** — The rate, any reduction after a milestone, and whether stored materials are retained.
- **Change orders** — Approved change orders, and their values.
- **Progress evidence** — Site reports, photos, quantities, or the user's own view of percent complete.
- **Who is checking** — The user is the payer (certifying) or the payee (submitting)? It changes what to look for.

## Instructions

1. If the lines are in a file, run `python3 scripts/check_pay_app.py payapp.csv --retention 5` from this
   skill's folder ([layout](templates/pay-app.csv)). It recomputes completed-to-date, percent complete,
   balance to finish and retention; flags lines over 100 percent, lines where "previous" does not match the
   last certificate, negative movements and arithmetic differences; and prints the totals.
2. Then review what a script cannot see:
   - front-loading: early activities (mobilisation, preliminaries, design) billed ahead of their real value;
   - percent complete against the user's progress evidence, line by line where there is evidence;
   - stored materials: is there evidence they are on site or insured off site, and does the contract
     allow paying for them?
   - change orders billed before approval, or approved change orders not billed;
   - retention applied to the correct base, and any reduction allowed by the contract.
3. Give findings as a table: line, issue, amount at stake, evidence needed. Total the amount in question.
4. If the user is the payer, draft the short note to the payee asking for the evidence. If the user is the
   payee, list what to fix before submitting.

## What good output looks like

- The arithmetic is recomputed, not trusted.
- Every query has an amount, so the user knows which ones matter.
- It separates arithmetic errors (fix) from judgement calls on progress (evidence needed).

## Follow-ups

- "Draft the payment notice or certificate wording for the amount we can certify."
- "Which lines look front-loaded compared with the programme?"
- "Build a tracker of this application against the last three."

## Files in this skill

- [scripts/check_pay_app.py](scripts/check_pay_app.py) — recomputes a schedule of values; standard library only.
- [templates/pay-app.csv](templates/pay-app.csv) — the CSV layout, with deliberate errors for a test run.
- [examples/fit-out-application-6.md](examples/fit-out-application-6.md) — a worked example.

## Guardrails

Payment is governed by the contract and, in many places, by statute, with strict notice periods. The
certifier is responsible for the certificate. Check the contract's payment clauses and dates, and do
not paste commercially sensitive payment data into consumer tier tools.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
