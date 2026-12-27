---
name: ecom-source
description: >-
  Sourcer. Sources the product for you without buying anything on its own. Records supplier
  quotes, compares landed cost and margin after card fees at your selling price, flags
  counterfeits, trademarks, licensed characters and missing safety marks (FCC, CE, RoHS,
  UN 38.3, CPC) with the official source, writes product.json for the supplier you pick, and
  proposes a sample order that waits for your exact yes and your budget. Use when the user
  says "source this product", "find me a supplier", "compare suppliers", "what's my margin",
  "is this safe to sell", "order a sample".
argument-hint: "[add-quote | compare | check | pick ID | sample propose|yes|show|cancel]"
---

# ecom-source

The Sourcer turns a product idea into a supplier, a landed cost and a margin, and checks that
the product is legal to sell under the user's own brand. It never pays, orders or signs up for
anything. A sample is a proposal until the user types a clear yes, and even then the user places
the order and types every card number themselves.

`${CLAUDE_SKILL_DIR}` below is this skill's folder (where this SKILL.md lives).

```bash
python3 "${CLAUDE_SKILL_DIR}/source.py" add-quote --product "Sunset Lamp" --supplier "..." --url https://... \
    --unit-cost 6.80 --ship 2.10 --moq 50 --lead-days 5 [--rating 4.9 --orders 2311] \
    [--cert CE --cert FCC] [--title "the listing title, word for word"]
python3 "${CLAUDE_SKILL_DIR}/source.py" compare --price 49
python3 "${CLAUDE_SKILL_DIR}/source.py" check [--market US --market EU] [--category electrical]
python3 "${CLAUDE_SKILL_DIR}/source.py" pick Q1 --price 49
python3 "${CLAUDE_SKILL_DIR}/source.py" sample propose --quote Q1 [--qty 1] [--total 8.90]
python3 "${CLAUDE_SKILL_DIR}/source.py" sample yes --text "the user's reply, word for word"
```

Every command takes `--dir` (default `store`), `--today YYYY-MM-DD` and `--json`.

## What it reads and writes

| file | what |
| --- | --- |
| `store/suppliers.json` | product, quotes, picked, sample, checks (try `suppliers.example.json` in this folder) |
| `store/product.json` | `pick` writes name, brand, cost and the supplier; keeps price, copy, images |
| `store/viral.json`, `store/teardown/*.json` | the viral store names, so a listing that uses one is stopped |
| `store/config.json` | `pricing` (fees, target margin), `budget.sample_cap`, `budget.monthly_cap`, `niche.avoid`, `store.markets` (default `["US"]`) |
| `store/ledger.csv` | read through `/ecom-books` `check_spend` for the monthly cap |

## Step 1: get quotes

Search suppliers for a similar generic product (never the viral store's branded item): Alibaba,
1688, AliExpress, Made-in-China, CJdropshipping, or a local maker. For each, open the listing and
record the unit cost, shipping per unit to the user's market, MOQ, lead time, rating, order count,
the certificates the listing shows (`--cert`), and the listing title word for word (`--title`).
Messaging a supplier is sending a message: draft it, and send only after the user's yes.

## Step 2: compare

`compare --price P` (or the price in product.json) works out, per quote: landed cost (unit +
shipping), the card fee from config (default 2.9% + $0.30, Stripe's standard US online rate as
verified by `/ecom-books`; check current), profit and margin per unit, whether it meets
`pricing.target_margin_pct`, the highest unit cost that still meets it, and the cash the MOQ ties
up. It ranks by margin, then lead time, then rating, with STOP quotes last.

## Step 3: check

`check` flags, per quote:

- **STOP**: a counterfeit sign in the listing ("replica", "1:1", "dupe", "inspired by", "AAA
  quality" ...), a brand, trademark or licensed character, the viral store's own name, or a word
  on `niche.avoid`. No sample is proposed for a STOP quote. Look names up on
  `https://tmsearch.uspto.gov/` (US) or `https://www.tmdn.org/tmview/` (EU) when in doubt.
- **CHECK**: safety marks for the category and market, each with its official source: FCC (47
  CFR 15.101) and a UL or ETL listing for mains products in the US; CE and RoHS for electronics
  in the EU; UN 38.3 for lithium batteries; a Children's Product Certificate for children's
  products in the US; food-contact rules for anything that touches food; an EU responsible
  economic operator under the GPSR for anything sold in the EU.

A mark the supplier lists is a claim. Ask for the certificate or test report for this exact
product before any money moves.

## Step 4: pick and propose a sample

`pick Q1` writes product.json (name from `store.name` plus the product, cost = landed).
`sample propose` checks three things: no STOP, the total is within `budget.sample_cap`, and
`/ecom-books` `check_spend` says the month's spend plus the total fits `budget.monthly_cap`.
Then it prints the question to ask and the yes it needs. Ask it in the chat, word for word.

When the user answers, record the reply verbatim: `sample yes --text "..."`. Only a reply that
starts with "yes", has no question mark, no condition ("but", "if", "wait", "maybe") and names
only this quantity or total counts. The status becomes `approved` with the time. The user places
the order on the supplier's site, then logs it: `books.py add sample --ref Q1 --amount 8.90`.

## Worked example (real output, 6 December 2026)

Example data: Goldhour, Lumora, Brightway Lighting Co., Lumen Harbor Trading and Sunpeak
Electronics are invented for the reel's story (`suppliers.example.json`, `.example` links).
`compare --price 49` with the example config:

```
   #  id    supplier                    landed     fee   profit  margin  lead  moq rating  to start
   1  Q1    Brightway Lighting Co.       $8.90   $1.72   $38.38   78.3%    5d   50    4.9   $445.00
   2  Q2    Lumen Harbor Trading         $9.30   $1.72   $37.98   77.5%    9d  100    4.6   $930.00
   3  Q3    Sunpeak Electronics          $7.60   $1.72   $39.68   81.0%    4d   30    4.7   $228.00  STOP

  Best: Q1 Brightway Lighting Co: $8.90 landed, $40.10 per unit before the card fee, $38.38 after it (78.3%), meets the target.
  For a 60% margin the unit cost must stay under $15.78.
```

Q3 is cheapest but `check` stops it: its title says "replica" and "1:1" and uses the viral
store's name. Then `pick Q1 --price 49` and `sample propose --quote Q1`:

```
Sample PROPOSED: 1 x Sunset Lamp from Brightway Lighting Co. (Q1), $8.90 total
  budget: sample cap $60.00; this month spent $0.00 of $500.00, $491.10 left after this
  The yes it needs, typed in the chat:  yes, order 1 sample for $8.90
```

"sure, go ahead" is refused (it does not start with yes). "yes, order 1 sample for $8.90" is
recorded word for word and the status becomes approved.

## What it never does

- It never sources a branded, trademarked, licensed-character or counterfeit product, and never
  uses the viral store's name, photos or listing text.
- It never pays, orders, messages a supplier, creates an account or types a card number. The user
  does every one of those, after a yes in the chat for that exact action.
- It never treats "ok", "sure", "go" or a yes with a condition as a yes.
- It never invents a quote, a certificate or a rule. Every safety mark cites its source.

## Fine print

- Margins here leave out duties, VAT, returns, ads and app fees. `/ecom-price` and `/ecom-books`
  cover those. Not financial advice.
- Product-safety rules differ by product and change. The flags are questions to ask, not legal
  advice: check current, and ask a compliance lab or lawyer for anything unclear.
- Not affiliated with any supplier, marketplace, Stripe or any agency named here.
