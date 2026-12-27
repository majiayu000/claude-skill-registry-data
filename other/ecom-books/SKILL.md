---
name: ecom-books
description: >-
  Bookkeeper. Tracks every dollar the store makes and spends in one plain
  ledger: sales, refunds, product cost, shipping, card fees, ads, apps and
  samples. Shows profit and loss by month, unit economics per order (profit,
  ROAS, break-even ROAS), and checks every planned spend against the monthly
  cap before anything is paid. Card fees default to Stripe's published rate.
  Use when the user says "how much did I make", "am I profitable", "log this
  sale", "log my ad spend", "what does one order make me", "can I afford
  this", or before /ecom-source orders a sample.
argument-hint: "[add | pnl | per-order | check]"
---

# ecom-books

The Bookkeeper keeps `store/ledger.csv` and does the sums. It is also the
gate for spending: ecom-source calls `check_spend` before a sample order is
shown to the user, and a BLOCK means it is not shown at all.

`${CLAUDE_SKILL_DIR}` below is this skill's folder (where this SKILL.md lives).

```bash
python3 "${CLAUDE_SKILL_DIR}/books.py" add sale --ref 1001 --amount 49
python3 "${CLAUDE_SKILL_DIR}/books.py" add cogs --ref 1001 --amount 8.90 --note "unit 6.80 + shipping 2.10"
python3 "${CLAUDE_SKILL_DIR}/books.py" add ads --amount 120 --note "TikTok week 1"
python3 "${CLAUDE_SKILL_DIR}/books.py" pnl --month 2026-12
python3 "${CLAUDE_SKILL_DIR}/books.py" per-order
python3 "${CLAUDE_SKILL_DIR}/books.py" check --amount 60
```

Every command takes `--dir` (default `store`), `--json` and `--today YYYY-MM-DD`.
`check` exits 0 on PASS and 1 on BLOCK.

## What it reads and writes

| file | what |
| --- | --- |
| `store/config.json` | `budget.monthly_cap`, `pricing.payment_fee_pct`, `pricing.payment_fee_fixed` (start from `config.example.json` in this folder) |
| `store/ledger.csv` | `date,type,ref,amount,note`. Other skills append rows too |

`type` is one of `sale, refund, cogs, shipping, fee, ads, app, sample, other`.
Amounts are always positive: the type says which way the money went. `ref`
ties a row to an order (sale, refund, cogs, fee) or a supplier quote (sample).

## Step 1: set up

If `store/config.json` does not exist, copy `config.example.json` from this
folder there and ask the user for their monthly cap: the most they will put
into the store in one month, money they can afford to lose. Never raise it
yourself. A key that is missing uses the default and the tool says so.

## Step 2: log what happened

- A sale: `add sale --ref <order id> --amount <what the customer paid>`.
- Its cost: `add cogs --ref <order id> --amount <unit cost + supplier shipping>`.
- Card fees: from the payout report, `add fee --amount ...`. Until there are
  fee rows for a month, `pnl` estimates them and labels the estimate.
- A refund: `add refund --ref <order id> --amount <refunded>`. The card fee is
  not given back (Stripe keeps the original fee on a refund).
- Ads, apps, samples: their own types, so `pnl` can show them.

Logging records what already happened. It never blocks, but it warns when
the month goes over the cap.

## Step 3: profit and loss

`pnl` shows each month: sales, refunds, revenue, product cost, shipping,
payment fees, gross profit, ads, apps, samples and other, profit and margin.
`per-order` divides the same totals by the number of sale rows: revenue,
cost and contribution per order, ad cost per order, ROAS and break-even ROAS
(revenue divided by contribution before ads).

## Step 4: check before spending

```bash
python3 "${CLAUDE_SKILL_DIR}/books.py" check --amount 60
```

Spend means money put in this calendar month: cogs, shipping, ads, app,
sample and other rows. Fees come out of sales and refunds go back to
customers, so they are not counted. A PASS is a rules check, not a yes.

## Example

Example data (the reel's invented store, "Goldhour"), the ledger in
`tests/fixtures/ecom-books/ledger.csv`: a $18.50 sample and a $29 domain in
November, then four $49 to $98 orders, one refund and $120 of ads in December.

```
December 2026  (4 orders)
  sales            $245.00
  refunds         -$49.00
  revenue          $196.00
  product cost    -$53.40
  shipping        -$0.00
  payment fees    -$8.30  (estimate: 2.9% + $0.30 per sale)
  gross profit     $134.30
  ads             -$120.00
  apps            -$0.00
  samples, other  -$0.00
  profit           $14.30  (7.3% of revenue)
```

```
Per order, over 4 orders (2026-11, 2026-12)
  revenue          $49.00
  product cost    -$13.35
  shipping        -$0.00
  payment fees    -$2.08  (estimate)
  contribution     $33.57  (before ads)
  ads             -$30.00
  apps, other     -$11.88
  profit           -$8.30  (-16.9% of revenue)
  ROAS 1.63x, break-even ROAS 1.46x
```

```
PASS  spend $60.00
  spent this month  $173.40 of $500.00 (2026-12)
  left after this   $266.60
Within your cap. This is a rules check, not a yes: nothing is paid until you say yes.
```

A $400 spend the same day is blocked: $173.40 plus $400 is over the $500 cap.

## For the other skills

```python
load_config(data_dir) -> dict      # store/config.json over the defaults; "_defaults_used" lists the gaps
read_ledger(path) -> list of dict  # ledger.csv rows (or the folder); missing file -> []
check_spend(config, ledger, amount, today) -> {"verdict": "PASS"|"BLOCK", "ok", "reasons",
                                               "spent_this_month", "cap", "remaining_after", "month"}
```

`ledger` may be the rows or a path. ecom-source loads this file with
importlib from the sibling folder; if it is missing, ecom-source says "run
/ecom-books" and stops.

## What it never does

It never pays, refunds or moves money, never raises the cap on its own,
never treats a PASS as the user's yes, and never asks for card or bank
details. Nothing is paid without the user's explicit yes in the chat.

## Fine print

- Not financial advice and not tax advice. Sales tax and VAT: ask your own
  accountant.
- Default card fee: 2.9% + $0.30, Stripe's standard US online card rate
  (stripe.com/us/pricing, checked 2026-12-06). International cards and currency
  conversion cost more, and other countries differ. Check current, and log
  the real fees from your payout report.
- Profit here is cash in minus cash out by date. It is not an accountant's
  accrual books.
