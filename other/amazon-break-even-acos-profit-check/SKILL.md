---
name: amazon-break-even-acos-profit-check
description: "Work out break-even ACoS and true profit after ads per SKU for an Amazon seller, from the settlement report (Flat File V2 or a payments export), ad spend per SKU, and the seller's unit costs (COGS, inbound shipping). Separates Amazon fees, refunds, promotions, and taxes from product sales, computes contribution before ads, break-even ACoS, TACoS, and profit after ads, then says which SKUs make money, which lose money because of ads, and which lose money before ads. Use when an operator asks what their break-even ACoS is, whether their target ACoS is profitable, which products lose money on ads, or what they actually earn after ad spend. Produces planning rows only (keep, review_target_acos, route_bid_check, fix_unit_economics, launch_hold, investigate, NEEDS_DATA) and never changes an account; bid and budget changes go to the bid, budget, and waste skills with the computed break-even."
---

# Amazon Break-Even ACoS Profit Check

Shared defaults for sample thresholds, data windows, step caps, and gates: [Evidence thresholds](references/evidence-thresholds.md). User-provided thresholds override them. Where this file and the shared defaults differ, the shared defaults win.

## Purpose

Most ACoS targets are guesses. This skill replaces the guess with each SKU's real numbers:

```text
product_sales           = principal - promotions              (taxes excluded)
contribution_before_ads = product_sales - Amazon fees - net refund cost - units x (COGS + inbound)
break_even_acos         = contribution_before_ads / product_sales
profit_after_ads        = contribution_before_ads - ad spend for the SKU
tacos                   = ad spend / product_sales
```

If a board sells for $24.99 and the seller works out price minus fees and COGS, they get a 41% break-even. If one in six boards comes back and cannot be resold, the real break-even is 27%. A 30% ACoS target then loses money on every ad sale.

The skill answers three questions per SKU:

1. What is the break-even ACoS, from settled money, not list price?
2. What is left after all ad spend?
3. Is the loss, if any, caused by ads or by the product's unit economics?

It never changes an account. It does not size bids or budgets either. It hands the break-even ACoS to `amazon-revenue-per-click-bid-check`, `amazon-budget-reallocation-planner`, and `amazon-wasted-spend-triage`, which have their own sample gates, step caps, and approval rules.

## Required Inputs

Gather, derive, or mark unavailable:

- **Settlement data** for the window: the Flat File V2 settlement report (`GET_V2_SETTLEMENT_REPORT_DATA_FLAT_FILE_V2`, Seller Central Payments > All Statements), or a Date Range transaction report with the same detail. One row per amount, with transaction type, amount type, amount description, amount, posted date, SKU, and quantity. Amazon removed the old flat file and XML settlement reports on 11 November 2026; V2 is the current one.
- **Ad spend per SKU or ASIN** for the same dates: Sponsored Products advertised product report (spend, clicks, orders, sales). Sponsored Brands and Sponsored Display spend with a per-ASIN split if the account has it (SB purchased product report), otherwise campaign totals.
- **Unit costs per SKU from the seller**: landed COGS, inbound shipping or prep per unit, and any other variable cost per unit they want counted. Never estimate these.
- Target ACoS, if there is one.
- SKU to ASIN map, if the settlement and ad reports use different keys.
- Optional: roles (launch with stop-loss, brand defense), price, coupon and deal history, whether returned units can be resold, VAT rate for VAT marketplaces, storage fee report by SKU.

The skill still works with partial data. It lowers confidence and says what it cannot conclude.

## Core Rules

Full mapping of settlement lines, formulas, and edge cases: [Profit rules](references/profit-rules.md).

- **Only the seller's costs.** COGS and inbound costs come from the seller. A SKU without them is `NEEDS_DATA`. Report contribution before COGS as an upper bound on break-even, labelled as such, and nothing more.
- **Settled money, not list price.** Use principal and promotions as posted, Amazon fees as charged, and refunds as posted. Break-even from list price minus a fee estimate is only a fallback when there is no settlement data, and it is labelled `estimated`.
- **Taxes are not sales.** Exclude `Tax`, `ShippingTax`, and marketplace facilitator tax rows; in the US they net to zero. In VAT marketplaces principal includes VAT: ask for the VAT rate, take VAT out of product sales and contribution, and say that ad-attributed sales usually include VAT, so compare like with like.
- **Refunds count.** Net refund cost per SKU is refunded principal and promotion plus the commission Amazon returns minus its refund administration fee. COGS of a returned unit is lost unless the seller says returns are resold. Refunds posted in the window can belong to earlier orders; say so, and below 20 units in the window use the seller's expected return rate if given.
- **Ad charges in the settlement are not SKU costs.** `Cost of Advertising` and other ad invoice lines are billing timing for the account. Take ad spend from the ads reports per SKU. Counting both double-counts ads.
- **Account-level lines stay below the line.** Storage, subscription, inbound placement, long-term storage, reimbursements, and other lines without a SKU or not tied to a unit sold are listed separately with their totals. Allocate them to SKUs only if the seller asks, and say how.
- **Do not spread unsplit ad spend.** Sponsored Brands or Display spend without a per-ASIN split stays `unallocated`. Show what each affected SKU's profit after ads would be if it carried all of it. If that flips the verdict, the SKU's confidence drops and the next pull is the split report.
- **Ads verdict needs a sample.** Calling a SKU's ads above break-even needs 30 clicks and 3 orders on its ads in the window (shared thresholds). Below that, report the numbers and say "low sample".
- **Losing before ads is not an ads problem.** If contribution before ads is zero or negative, every sale loses money and every ad sale loses more. The row is `fix_unit_economics` (price, coupon, COGS, fees, size tier). Ad cuts go to the budget and waste skills; this skill does not pause anything.
- **Launches use their stop-loss.** A launch SKU that loses money after ads but runs inside its launch stop-loss is `launch_hold`, with the date it leaves launch and the mature break-even it will then be judged against.
- **Target ACoS above break-even is a finding.** When the target is higher than a mature SKU's break-even, say the target loses money on that SKU and show the break-even. The owner sets the new target; a lower target for profit is `break_even_acos - desired margin after ads`.
- **No forecasts.** Do not predict profit after a bid, price, or return-rate change. Show the current numbers and what each lever is worth today (for example, what refunds cost in the window).

## SKU Verdicts

Every SKU gets exactly one:

- `profitable`: profit after ads above zero and ad ACoS at or below break-even.
- `ads_above_break_even`: profit after ads above zero, but ads lose money on the sales they are credited with; organic sales carry the SKU.
- `losing_after_ads`: contribution before ads positive, profit after ads negative.
- `losing_before_ads`: contribution before ads zero or negative.
- `launch_hold`: launch role, inside its stop-loss.
- `NEEDS_DATA`: costs missing, ad data not joinable, or the verdict depends on missing data.

## Row Statuses

This skill writes nothing, so rows use only:

- `PLANNING_ONLY`: a finding or routing row with enough data.
- `NEEDS_DATA`: costs, split reports, or settlement detail missing that could change the verdict.

## Planning Row Schema

```text
row_id | sku | asin | verdict | action_type | status | reason
units | refund_units | product_sales | amazon_fees | net_refund_cost | cogs_total | other_unit_costs
contribution_before_ads | contribution_per_unit | break_even_acos | naive_break_even_acos
ad_spend | ad_sales | ad_clicks | ad_orders | ad_acos | tacos | profit_after_ads | margin_after_ads
target_acos | unallocated_ad_spend_if_all_here | confidence | route_to | what_unblocks
```

Action types: `keep`, `review_target_acos`, `route_bid_check`, `fix_unit_economics`, `launch_hold`, `investigate`, `get_costs`. Use `missing` for unavailable values and `n/a` where a field does not apply.

## Workflow

1. Establish coverage: window (whole settlement periods where possible, ending at T-3 for ad sales), marketplace, currency, files present, costs present per SKU, roles, target ACoS.
2. Parse the settlement: classify every line (product sales, tax, Amazon fee, refund, account-level, ad charge, unknown). List unknown amount descriptions instead of guessing them.
3. Per SKU: units, refunds, product sales, fees, net refund cost, COGS, contribution before ads, break-even ACoS, and the naive list-price break-even for comparison.
4. Join ad spend per SKU from the ads reports; keep unsplit spend as unallocated and test its effect.
5. Set one verdict per SKU, apply the sample and launch gates, compare target ACoS to break-even.
6. Build planning rows and the account roll-up.

## Output Format

1. **Data Coverage And Assumptions**: window, settlement IDs, sources, missing costs and reports, tax and return treatment, thresholds, confidence.
2. **Settlement Reconciliation**: product sales, tax (net), fees, refunds, account-level lines, ad charges excluded, against the settlement totals.
3. **Break-Even Table**: SKU | Units | Product sales | Fees | Refund cost | COGS + inbound | Contribution | Per unit | Break-even ACoS | Naive break-even.
4. **Profit After Ads Table**: SKU | Ad spend | Ad sales | Ad ACoS | Clicks / orders | TACoS | Profit after ads | Margin after ads | Verdict.
5. **Unallocated And Below-The-Line Costs**: unsplit ad spend with its what-if per SKU; storage, subscription, reimbursements; account profit after ads and listed costs.
6. **Planning Rows**: one or more per SKU, with where each goes next.
7. **Missing Data / Next Pulls**: in priority order.

## Missing Data Handling

- No COGS for a SKU: `NEEDS_DATA`; show contribution before COGS as the upper bound on break-even.
- No settlement data: compute an `estimated` break-even from price, the seller's fee figures (or Amazon's fee preview), and costs; say refunds and promotions are not included; confidence `low`.
- No ad report per SKU: profit after ads per SKU is `missing`; give contribution and break-even only.
- No SKU to ASIN map and keys differ: ask; do not match by title.
- Settlement window and ads window differ: trim to the overlap by posted date and say how many days remain.
- No target ACoS: report break-even and skip the target comparison.

## Live Execution

This skill only reads reports and produces planning rows. If it runs next to an Amazon Ads API, Live Ads MCP, SP-API, or bulk-upload tool with write access, connection is not permission. It does not change bids, budgets, prices, coupons, or campaign states. Any change that follows from its findings goes through the skill that owns it, with explicit approval of exact row IDs, live preflight, readback, and 3, 7, and 14-day monitoring.
