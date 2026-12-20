---
name: insider-buys
description: Scans SEC Form 4 filings for open-market insider purchases (code P) over the latest filing days and ranks the biggest dollar buys and the companies where several insiders bought.
---

# Insider buys

## What it pulls

SEC Form 4 filings from [EDGAR](https://www.sec.gov/edgar): the daily index (`https://www.sec.gov/Archives/edgar/daily-index/`) lists the day's Form 4 filings, each filing is opened and the non-derivative transactions with code **P** (open-market purchase, acquired) are kept. Free, no key.

## Run

```bash
pip install -r bots/requirements.txt
export SEC_USER_AGENT="Your Name you@example.com"
python bots/insider-buys/bot.py
python bots/insider-buys/bot.py --days 5 --max-filings 3000 --min-dollars 100000
```

A cold run opens up to 700 filings in about 80 seconds. Filings are cached under `bots/.cache/`, so a daily run only downloads what is new. For a wider window run once with a high `--max-filings`, then daily. Writes `bots/out/insider-buys_<date>.csv`.

## Read the report

- **Biggest buys**: one line per purchase, sorted by dollars (shares times price). `role` is the officer title, Director or 10% owner of the first reporting person.
- **Cluster buys**: companies where two or more different insiders bought inside the window, with the total dollars.
- A holder that is a fund or company (a 10% owner) shows up here too, they are not officers.
- Only the filings that were opened are counted, the header says how many.

## Schedule

Daily, 04:00 UTC (after EDGAR has the previous day on file).

## How the desk uses it

`head-of-desk` adds a cluster buy to the idea list and sends it to the normal risk gate, it is a reason to look, not a reason to buy.
