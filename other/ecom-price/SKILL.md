---
name: ecom-price
description: >-
  Pricer. Works out what one sale really leaves you after the product, the
  supplier's shipping and the Stripe fee, then the break-even ROAS, the most
  you can pay for a customer, whether a "buy 2 get 1" bundle still makes
  money, a charm price for your target margin, and whether a "compare at"
  (was) price is honest under the FTC's former-price guide. Writes price and
  bundle into store/product.json. Use when the user says "what should I
  charge", "what's my margin", "what ROAS do I need", "max CPA", "does the
  bundle make money", "can I show $89 crossed out", or "price this".
argument-hint: "[margin | suggest | bundle --buy 2 --get 1 | tiers | compare | all --write]"
---

# ecom-price

The Pricer turns your landed cost into a price that still makes money after
fees and ads. It does arithmetic on your own numbers. It never guesses a cost,
and it refuses a "was" price you never charged.

`${CLAUDE_SKILL_DIR}` below is this skill's folder (where this SKILL.md lives).

```bash
python3 "${CLAUDE_SKILL_DIR}/price.py" margin [--price 49] [--cost 6.80] [--ship 2.10]
python3 "${CLAUDE_SKILL_DIR}/price.py" suggest [--target-margin 60]
python3 "${CLAUDE_SKILL_DIR}/price.py" bundle --buy 2 --get 1
python3 "${CLAUDE_SKILL_DIR}/price.py" tiers
python3 "${CLAUDE_SKILL_DIR}/price.py" compare [--compare-at 89]
python3 "${CLAUDE_SKILL_DIR}/price.py" all --write
```

Every command takes `--dir` (default `store`), `--json` and `--today YYYY-MM-DD`.
A flag wins over the file.

## What it reads and writes

| file | what |
| --- | --- |
| `store/product.json` | reads `price`, `cost`, `ship_per_unit`, `compare_at`, `bundle`, `price_history` (from /ecom-source and you) |
| `store/config.json` | `pricing.payment_fee_pct` (2.9), `pricing.payment_fee_fixed` (0.30), `pricing.target_margin_pct` (60), `pricing.charm`, `niche.price_band`, `store.currency` |
| `store/product.json` | `all --write` writes `price`, `bundle` (buy, get, price, label, units) and `compare_at_check` |

Two keys it defaults when config.json leaves them out:
`pricing.compare_at_min_days` (30) and `pricing.compare_at_window_days` (90).

## The math

- **Fee**: `payment_fee_pct`% of the charge plus `payment_fee_fixed`, once per
  order, rounded to the cent. The default 2.9% + $0.30 is Stripe's standard US
  rate for domestic cards; international cards add 1.5% and currency
  conversion 1%. Payment Links cost nothing extra on standard pricing.
  Source: https://stripe.com/pricing (checked 2026-12-06, check current; the
  page shows your own country's rate).
- **Profit** = price - (cost + shipping) - fee. Before ads, apps and refunds.
- **Break-even ROAS** = price / profit. Below it, every ad loses money.
- **Max CPA** = profit. **Target CPA** = profit - target margin x price.
- **Suggest**: the lowest price with margin at or above the target,
  `(landed + fixed) / (1 - target - fee%)`, rounded up to a charm price that
  ends in 9, then checked against `niche.price_band`.
- **Bundle**: buy B, get G free charges B x price, ships B + G units and pays
  one fee. Flags a bundle that loses money or makes less per order than one unit.

## Compare-at (fake "was" prices)

A former price is only honest if you really offered the product at that
price, openly and in good faith, for a reasonably substantial period
(FTC Guides Against Deceptive Pricing, 16 CFR 233.1,
https://www.law.cornell.edu/cfr/text/16/233.1). The FTC sets no number of
days. This tool's own conservative rule: at least 30 days at that price or
more in `price_history`, the last of them within 90 days of today. A
competitor's price, a "retail value" or a supplier's suggested price does not
count. FAIL means do not show it, and /ecom-build will not render it.

`price_history` rows look like `{"price": 89, "from": "2026-09-01", "to": "2026-11-15"}`;
leave `to` out for the price you charge now.

## Steps

1. Check `store/product.json` has `cost` and `ship_per_unit` from
   /ecom-source. If not, ask the user for the supplier quote. Never guess.
2. Run `all`. Explain profit per order, break-even ROAS and max CPA in one
   short paragraph each.
3. If margin is under the target, run `suggest` and show the floor price.
4. Show `tiers` so the user sees the bundle against one, two and three units.
5. If a compare-at is set and fails, say why and that it will be hidden.
6. When the user picks the price, run `all --write`.

## Example

Example data from the reel's invented story: the Goldhour Sunset Lamp, $49,
supplier cost $6.80 + $2.10 shipping (Brightway Lighting Co., invented), and
the $89 "was" price copied from the store it was modelled on. Real output,
`price.py all --write --today 2026-12-06`:

```
ONE UNIT
  price                                             $49.00
  product                                           -$6.80
  shipping to customer (supplier)                   -$2.10
  payment fee (2.9% + $0.30)                        -$1.72
  profit per order, before ads                      $38.38  (78.3% margin)
  break-even ROAS 1.28: every $1.00 of ads must bring $1.28 in sales or you lose money
  max CPA $38.38: the most one order can cost in ads and break even
  to keep your 60% margin: CPA under $8.98 (ROAS 5.46 or better)
BUNDLE
  Buy 2, get 1 free      3 units  charge    $98.00    $32.67/unit  fee  $3.14  profit    $68.16  ROAS 1.44
COMPARE-AT
  compare-at $89.00: FAIL, do not show it
    no record that you ever sold it at $89.00 yourself: a competitor's price, a 'retail value' or a supplier's suggested price is not your former price
    rule: 16 CFR 233.1 (former price comparisons), https://www.law.cornell.edu/cfr/text/16/233.1
FLOOR
  lowest charm price for a 60% margin: $29.00
```

So the lamp makes $38.38 an order before ads, not the $40.10 you get if you
forget the fee, and the $89 stays off the page.

## What it never does

- Never invents a cost, a fee or a competitor price.
- Never shows a compare-at price that fails the rule above.
- Never changes a price on a live store. It writes `store/product.json`; the
  user rebuilds and approves the site with /ecom-build.

## Fine print

Not financial or legal advice. Fees change and differ by country, card and
plan: your processor's statement wins. Profit here is before ads, apps,
refunds, chargebacks and tax. Some US states and other countries have their
own rules on reference prices; ask your own lawyer.
