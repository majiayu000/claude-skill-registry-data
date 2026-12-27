---
name: ecom-ship
description: >-
  Shipper. Keeps every order in one file, imports the store's order export
  (emails stored only as a hash), records tracking and delivery, flags every
  late order with the reason and the next step (chase the supplier, trace the
  parcel, offer the customer a refund), counts orders by status and carrier,
  and writes the delivery promise the site can show honestly, checked against
  real deliveries. Use when the user says "ship my orders", "import my
  orders", "which orders are late", "where are my parcels", "add tracking",
  or "what delivery time should I promise".
argument-hint: "[import | track | delivered | late | status | promise]"
---

# ecom-ship

The Shipper keeps `store/orders.csv`. It reads, records and warns. It never
contacts a customer, a supplier or a carrier: Claude does that, with the
user's yes, and ecom-support drafts what the customer reads.

`${CLAUDE_SKILL_DIR}` below is this skill's folder (where this SKILL.md lives).

```bash
python3 "${CLAUDE_SKILL_DIR}/ship.py" import orders-export.csv
python3 "${CLAUDE_SKILL_DIR}/ship.py" track 1002 --carrier "<carrier>" --tracking <number> --shipped-on 2026-11-18
python3 "${CLAUDE_SKILL_DIR}/ship.py" delivered 1001 --on 2026-11-26
python3 "${CLAUDE_SKILL_DIR}/ship.py" late
python3 "${CLAUDE_SKILL_DIR}/ship.py" status
python3 "${CLAUDE_SKILL_DIR}/ship.py" promise
```

Every command takes `--dir` (default `store`), `--json` and `--today YYYY-MM-DD`.

## What it reads and writes

| file | what |
| --- | --- |
| `store/config.json` | the `ship` section: `supplier_lead_days`, `transit_days` [fastest, slowest], `late_after_days` |
| `store/orders.csv` | `order_id,date,email_hash,items,qty,total,status,supplier_ref,tracking,carrier,shipped_on,delivered_on` |

`status` is paid, shipped, delivered, refunded or cancelled. Left empty it is
worked out from the dates.

## Step 1: get the orders in

Export the orders (from Stripe's payments list, a spreadsheet, wherever they
are) as CSV, then `import` it. Columns are found by name: order id, date,
email, items, quantity, total. If a column has another name, map it:
`--map "order_id=Order,date=Paid at"`. The email is turned into a short
SHA-256 hash and the email itself is never written. Orders already in
`orders.csv` keep their tracking and dates; only new ones are added.

## Step 2: record shipping

When the supplier sends tracking, `track <order> --carrier ... --tracking ...
--shipped-on ...`. When it arrives, `delivered <order> --on ...`.

## Step 3: late orders, every day

`late` lists three kinds, oldest first, each with its next step:

| late when | next step |
| --- | --- |
| not shipped after `supplier_lead_days` | chase the supplier for a ship date |
| in transit longer than the slowest `transit_days` | ask the carrier for a trace |
| not delivered `late_after_days` after payment | check tracking, send the customer an update |
| not shipped 30 days after payment | ask the customer to agree to the delay, or refund them |

The last row is the US FTC Mail, Internet, or Telephone Order Merchandise
Rule: with no shipping time stated you need a reasonable basis to ship within
30 days, and when you cannot ship on time you must get the customer's consent
to the delay or promptly refund
(ftc.gov/business-guidance/resources/business-guide-ftcs-mail-internet-or-telephone-order-merchandise-rule,
checked 2026-12-06). If the site states a shorter time, that time is the rule.

For a late order, ecom-support drafts the message. Nothing is sent and
nothing is refunded until the user says yes.

## Step 4: the promise on the site

`promise` writes the delivery text from the config. With 10 or more
delivered orders, it checks the slowest 10% of real deliveries against it.
If real orders take longer, it exits 1 and gives the honest numbers. Put
the honest text on the site (ecom-build) and the product page FAQ.

## Example

Example data (the reel's invented store, "Goldhour"), seven orders in
`tests/fixtures/ecom-ship/orders.csv`, the config from `ecom-books`, on 6
December 2026:

```
3 late orders of 7:
  1006  paid, 34 days
      - not shipped 34 days after payment: past the 30 days the FTC mail order rule allows when no time was stated
      next: ask the customer to agree to the delay or refund them now (ecom-support drafts it)
  1002  shipped, 22 days
      - in transit 18 days, longer than the slowest 12
      - not delivered 22 days after payment (late after 18)
      next: check the tracking with Example Post; open a trace if it has not moved
  1004  paid, 7 days
      - not shipped after 7 days; the supplier's lead time is 5
      next: chase the supplier for a ship date and tracking
Customers are only contacted after your yes (ecom-support drafts the message).
```

```
7 orders: 3 paid, not shipped; 2 shipped; 1 delivered; 1 refunded; 0 cancelled. 3 late.
By carrier: Example Post 3
Order to door: median 14 days, 9 in 10 within 14.
```

```
Ships within 5 days. Delivery takes 7 to 12 days after that, so most orders arrive 12 to 17 days after you order. You get a tracking link when it ships.
(Based on your config only: 1 delivered order so far, the check against real deliveries starts at 10.)
```

## What it never does

- Never contacts customers, suppliers or carriers, and never refunds.
- Never stores a customer's email, name or address.
- Never writes "fast shipping", a date it cannot back, or a promise shorter
  than real deliveries show.

## Fine print

- The FTC rule is US law; other countries have their own. Not legal advice.
- Carrier transit times change by season and destination. The promise is only
  as good as the numbers in the config and the deliveries recorded.
- Nothing is sent, refunded or changed without the user's explicit yes in the
  chat for that exact action.
