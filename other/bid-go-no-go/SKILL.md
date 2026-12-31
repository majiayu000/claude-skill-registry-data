---
name: bid-go-no-go
description: Decide whether a contractor should bid a job, and produce a scored go / no-go recommendation with the reasons, the questions to answer first and what would flip the decision. Use when an invitation to bid, ITT, RFP or tender arrives and someone asks "should we bid this?", "is this job worth chasing?", wants a bid/no-bid or go/no-go assessment, bid qualification, or a decision on whether to spend estimating time. Not for pricing the work itself.
license: CC BY 4.0
section: Preconstruction
tags: bidding, risk, preconstruction
updated: 2026-12-07
source: construction-prompts/prompts/01-preconstruction/01-bid-go-no-go.md
---

# Bid qualification: go or no-go

An invitation to bid lands and you need a defensible recommendation before you spend a week estimating
it. This skill scores the opportunity against the factors that actually decide whether a job makes money,
names the two that decide it, and says what would change the answer.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can. Never invent project facts, dates, revenue, rates or clause references to fill a
gap: mark them `[confirm]` and say how much the gap matters.

- **The job** — What is it, roughly how big, for which client, and when is the bid due?
- **The company** — What kind of contractor are you, roughly what annual revenue, and how many months of
  backlog do you have?
- **Cost of bidding** — About how many estimating hours will it take, and how much bonding capacity would
  it use?
- **Fit** — Have you built this type of job before, and how did those go?
- **Capacity** — Will your people and crews be free when it would start?
- **Terms** — What contract form, payment terms, retention and liquidated damages are proposed?
- **Known risks** — Anything about the site, programme, cash flow or the client's behaviour that worries
  you?
- **Competition** — Who else is likely to bid, and is the client known to buy on price alone?

## Instructions

1. Collect the inputs. If the user pasted an ITT or a bid summary, read it first and ask only for what
   is still missing.
2. Score each factor in [the scorecard](templates/scorecard.md) as strong, neutral or weak, with a
   one-line reason taken from what the user told you. Use [the factor guide](references/factors.md) for
   what each rating means. Mark any factor you cannot rate as `[confirm]` rather than guessing.
3. Check the must-pass factors first (bonding, capacity, cash, contract terms the company will not
   accept). If one fails, the recommendation is no-go whatever the rest says, unless the user tells you
   it can be fixed before the bid.
4. If the user gives numeric scores and weights, run `python3 scripts/score.py scorecard.csv` from this
   skill's folder to get the weighted total. Report the arithmetic; do not quote the score as if it were
   the decision.
5. Write the answer in this order:
   - the recommendation (go, go with conditions, or no-go) in two sentences, with the two factors that
     decide it;
   - the scorecard table: factor, rating, one-line reason;
   - the three questions to answer before committing, each with the person who should answer it;
   - the strongest argument for the opposite decision;
   - what would have to change for the recommendation to flip.
6. Be direct. If the answer depends on something, say what it depends on.

## What good output looks like

- Names the two decisive factors rather than listing ten considerations of equal weight.
- States explicitly what would change the answer, which is what makes it testable.
- Separates commercial risk from the things you cannot know yet, and says which is which.

## Follow-ups

- "Assume we bid and win. What are the three most likely reasons this job loses money?"
- "Rewrite this as the note I would send the client if we decline, keeping the relationship warm."
- "Turn the three questions into a checklist with the person who should answer each one."

## Files in this skill

- [templates/scorecard.md](templates/scorecard.md) — the scorecard, and a CSV layout for the script.
- [references/factors.md](references/factors.md) — what strong, neutral and weak mean for each factor.
- [scripts/score.py](scripts/score.py) — weighted score with must-pass factors; standard library only.
- [examples/regional-school-extension.md](examples/regional-school-extension.md) — a worked example.

## Guardrails

Do not paste client pricing strategy, competitor bids, or another contractor's confidential
information. Treat the recommendation as an input to a decision the owners make, not the decision
itself — and check the bonding and cash assumptions against your real numbers before acting.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
