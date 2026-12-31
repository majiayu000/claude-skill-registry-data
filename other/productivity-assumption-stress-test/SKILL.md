---
name: productivity-assumption-stress-test
description: Stress-test the labour productivity and production-rate assumptions behind an estimate or programme, show the labour cost at 85, 100 and 115 percent productivity, and name the early indicators to measure on site. Use when someone asks how sensitive an estimate is to productivity, "what if our crews are slower?", wants a labour sensitivity analysis, production-rate risk, man-hour or crew-size check, or worries the margin depends on assumed rates.
license: CC BY 4.0
section: Estimating and takeoff
tags: productivity, labour, risk
updated: 2026-12-07
source: construction-prompts/prompts/02-estimating-and-takeoff/04-productivity-assumption-stress-test.md
---

# Productivity assumption stress test

An estimate depends on production rates you have assumed rather than measured, and you want to know how
much of the margin is riding on them.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can. Never supply a production rate as if it were known.

- **Trade scope** — Which trade or work package?
- **The assumptions** — The quantities, the production rates and the labour rates in the estimate.
- **Basis** — Where did the rates come from (your history, a published guide, a subcontractor, a guess)?
- **Your history** — What did you actually achieve on similar work?
- **Crew plan** — Crew size and make-up, and how many crews.
- **Conditions** — Anything about this job that differs from the jobs the rates came from (height, access,
  weather, occupied areas, overtime, a new crew).

## Instructions

1. Convert every assumption to the same form: quantity ÷ rate = hours, then hours × labour rate = cost.
   Show the arithmetic.
2. Identify which assumption does the most damage if it is wrong by 15 percent, and which are most likely
   to be wrong on this job, given the conditions.
3. Build the sensitivity table: labour hours and cost at 85, 100 and 115 percent of the assumed
   productivity, all else equal, for each assumption and for the total. Note that 85 percent productivity
   means hours ÷ 0.85, not hours × 1.15.
4. For each risky assumption, name the early indicator that would tell the user within four weeks
   (for example, installed metres per crew-day in the first two weeks).
5. Finish with the two assumptions worth measuring on site rather than arguing about.

## What good output looks like

- Identifies which assumption drives the outcome rather than treating all as equally risky.
- Proposes measurable early indicators, which is what turns a risk into a managed one.
- Shows the arithmetic so you can check it, and does not pretend to know your rates.

## Follow-ups

- "Build me the weekly tracking sheet for the two indicators you chose."
- "What crew change would recover the 85 percent case, and what would it cost?"
- "Rewrite the sensitivity table as something I can show a client without exposing our margin."

## Worked example

[examples/curtain-wall-install.md](examples/curtain-wall-install.md) — unitised curtain wall installation.

## Guardrails

Labour rate and margin information should stay out of consumer tier tools. The sensitivity is only
as good as the range you supply, and it must be rebuilt with your own measured rates once the job
has four weeks of data.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
