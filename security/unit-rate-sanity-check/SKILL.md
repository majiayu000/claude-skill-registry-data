---
name: unit-rate-sanity-check
description: Review an estimate or bill of quantities for internal consistency — quantity and rate mismatches, arithmetic errors, unit mix-ups, duplicated or missing items, outlier rates against similar lines — and say which figures to check before submission. Use when someone asks to sanity-check, review, audit or second-check an estimate, a priced BOQ, a cost plan or bid line items, or asks "does this estimate look right?". Does not provide market prices.
license: CC BY 4.0
section: Estimating and takeoff
tags: estimating, pricing, review
updated: 2026-12-07
source: construction-prompts/prompts/02-estimating-and-takeoff/01-unit-rate-sanity-check.md
---

# Unit rate sanity check

An estimate is nearly finished and you want a second pair of eyes on whether the rates and quantities
hang together — before the bid goes in, not after. The script catches the mechanical errors; the review
catches the scope and judgement problems.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can. Never supply a market rate or "typical" price as a fact.

- **The line items** — Code, description, quantity, unit, rate and total for each line. A CSV or a pasted
  spreadsheet is best.
- **The job** — What type of project, and where?
- **The basis** — What drawings or revision was it measured from, and what is excluded?
- **Labour** — What labour rates were used, and are they all-in or bare?
- **Price date** — When were prices taken, and what allowance is there for escalation?

## Instructions

1. If the line items are in a file or can be saved as one, run
   `python3 scripts/check_rates.py estimate.csv` from this skill's folder. It needs the columns
   `code, description, quantity, unit, rate` and optionally `total`; [the template](templates/estimate.csv)
   shows the layout. It reports arithmetic errors, blank or zero lines, mixed units for similar work,
   duplicated descriptions, outlier rates among lines that share a unit and a cost-code division, and
   the lump-sum share of the total.
2. Read the script output, then review what a script cannot see:
   - lines where the quantity and the rate do not make sense together for this scope;
   - codes or items that look missing for this project type (use
     [the common-omissions list](references/common-omissions.md));
   - lines where similar work is priced on inconsistent bases.
3. Present findings as a table: line, what looks wrong, why, what to check. Rank by how much money
   the finding could move.
4. Finish with the three figures the user should check against their own data before submitting.
5. Do not say whether a rate is market-correct for the region. Say "check against your own data" instead.

## What good output looks like

- Catches missing scope and unit mismatches rather than inventing market prices.
- Flags its own uncertainty explicitly instead of sounding authoritative about your region.
- Produces a checklist you can run through in 20 minutes, with the owner named for each check.

## Follow-ups

- "Rank those findings by how much money they could move in either direction."
- "Draft the questions I should ask the estimator who prepared this."
- "Which of these would a competitor be most likely to catch, and use against us?"

## Files in this skill

- [scripts/check_rates.py](scripts/check_rates.py) — mechanical checks on an estimate CSV; standard library only.
- [templates/estimate.csv](templates/estimate.csv) — the CSV layout, with deliberate errors for a test run.
- [references/common-omissions.md](references/common-omissions.md) — scope that is often left out, by trade.
- [examples/warehouse-slab-and-frame.md](examples/warehouse-slab-and-frame.md) — a worked example.

## Guardrails

Never treat the model as a pricing service: it does not know current market rates, and it will
produce a confident number if asked. Keep bid pricing out of consumer tier tools, and verify every
quantity and rate against your own data before submission.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
