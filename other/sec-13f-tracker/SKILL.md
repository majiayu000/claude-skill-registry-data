---
name: sec-13f-tracker
description: Reads the latest two 13F-HR filings of Citadel Advisors, Bridgewater, Renaissance, Two Sigma, D. E. Shaw, Millennium, AQR, Point72, Jane Street, Elliott and Man Group straight from SEC EDGAR and reports new positions, adds, cuts, exits and what most funds did.
---

# SEC 13F tracker

## What it pulls

Quarterly 13F-HR holdings reports of 11 funds, from [SEC EDGAR](https://www.sec.gov/edgar) (submissions API `https://data.sec.gov/submissions/`, information tables under `https://www.sec.gov/Archives/edgar/data/`). Free, no key. The CIK of every fund is checked against the name EDGAR has on file each run.

Funds: Citadel Advisors, Bridgewater Associates, Renaissance Technologies, Two Sigma Investments, D. E. Shaw, Millennium Management, AQR Capital Management, Point72 Asset Management, Jane Street Group, Elliott Investment Management, Man Group.

## Run

```bash
pip install -r bots/requirements.txt
export SEC_USER_AGENT="Your Name you@example.com"      # Windows: set SEC_USER_AGENT=...
python bots/sec-13f-tracker/bot.py
python bots/sec-13f-tracker/bot.py --funds "Citadel Advisors,Point72" --detail "Citadel Advisors,Point72" --top 15
```

Writes `bots/out/sec-13f-tracker_<date>.csv`. SEC asks for a contact in the User-Agent, set `SEC_USER_AGENT`. The bot stays under 10 requests per second.

## Read the report

- **Top by value**: the biggest long stock positions and how many shares changed since last quarter.
- **New positions / Full exits**: CUSIP in this quarter and not the last, or the reverse. A renamed share class can show up as one exit plus one new line.
- **Biggest adds / cuts**: share change times the quarter-end price, in dollars (`est_traded`). `shares_chg` is the percent change in shares.
- **Consensus**: how many of the funds added (or cut) the same stock by more than $1M. `funds` is the count, `first_funds` names a few.
- Values are in dollars. Filings before 2023-01-03 reported thousands, the bot multiplies them by 1000. Options rows (puts and calls) and bond principal rows are left out.
- A 13F only shows long US-listed positions, 45 days after quarter end. It is not the fund's whole book.

## Schedule

Weekly, Monday 14:00 UTC. Daily at 14:00 UTC in the days around 14 February, 15 May, 14 August and 14 November, the 13F deadlines.

## How the desk uses it

`head-of-desk` reads the consensus table as one input to the watchlist, never as a trade signal on its own.
