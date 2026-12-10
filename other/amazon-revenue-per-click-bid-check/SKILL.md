---
name: amazon-revenue-per-click-bid-check
description: "Check Amazon Ads keyword and product-target bids against what each click earns. Computes revenue per click (sales / clicks), the affordable CPC at target ACoS (revenue per click x target ACoS), and the break-even CPC, then flags targets paying more per click than they earn and proven targets bid well below what they can afford. Use when an operator asks whether bids are too high or too low, wants bids set from revenue per click (RPC bidding), or asks why ACoS is high on specific keywords. Produces approval-gated bid_decrease, bid_increase, hold, and investigate rows with step caps, sample thresholds, protected roles, and 3, 7, and 14-day monitoring. Works from targeting or keyword reports with clicks, spend, orders, sales, and current bid; lowers confidence when margin, price history, bidding strategy, or placement data is missing."
---

# Amazon Revenue Per Click Bid Check

Shared defaults for sample thresholds, data windows, step caps, and gates: [Evidence thresholds](references/evidence-thresholds.md). User-provided thresholds override them. Where this file and the shared defaults differ, the shared defaults win.

## Purpose

Find bids that do not match what a click is worth.

```text
revenue_per_click (RPC) = attributed sales / clicks
affordable_cpc          = RPC x target ACoS
break_even_cpc          = RPC x break-even ACoS
```

If a keyword brings $2.40 in sales per click and the target ACoS is 25%, the account can afford $0.60 per click. Paying $1.30 per click loses money on average, however good the placement looks. If a proven keyword pays $0.70 and can afford $0.90, it may be leaving profitable traffic on the table.

This is a check, not an autopilot. Revenue per click is noisy on small samples, distorted by price changes and sales events, and paid CPC is not the same as the bid. The skill checks each of those before proposing a change.

It never changes an account. Every row is a proposal that needs explicit human approval, live preflight, readback, and monitoring before any tool executes it.

## Required Inputs

Gather, derive, or mark unavailable:

- Marketplace, account/profile, currency, ad type, and the exact window. Default to the last 30 complete days; exclude the most recent 2-3 days for attribution lag. Exclude or split out major sales events (Prime Day, Black Friday to Cyber Monday) and deal or coupon periods.
- Targeting or keyword report: target ID, campaign ID, ad group ID, keyword or target expression, match type, state, current bid, impressions, clicks, spend, orders, sales.
- Target ACoS. Margin before ads or break-even ACoS per ASIN.
- Optional: campaign role (scale, discovery, brand defense, rank defense, launch, conquest) with any ACoS tolerance or launch stop-loss.
- Optional: campaign bidding strategy (fixed, dynamic down only, dynamic up and down) and placement adjustments.
- Optional: campaign budget pressure (utilization, days out of budget).
- Optional: price and deal history per ASIN for the window; inventory days of supply per ASIN.

## Core Rules

Full formulas, thresholds, and edge cases: [Bid rules](references/rpc-bid-rules.md).

- **Sample first.** No bid change below 30 clicks and 3 orders in the window. Bid increases need at least 10 orders. Below that, the row is `hold` with the reason "low sample". Never set a bid from a single order.
- **Zero orders is not RPC = 0.** A target with enough clicks and no orders is a wasted-spend question, not a bid formula. Route it to `amazon-wasted-spend-triage` with an `investigate` row; do not propose a $0 bid.
- **Compare paid CPC, change the bid.** The decision uses average paid CPC against affordable CPC. The proposed bid scales the current bid by `affordable_cpc / avg_cpc`, because paid CPC usually differs from the bid. This aims average ACoS at the target. Setting the bid itself to affordable CPC is the conservative variant: paid CPC usually lands below the bid, so ACoS lands under target with less volume. Use it when the operator asks for it, and say which variant was used.
- **RPC moves with the bid.** A bid change shifts placement mix, and conversion rate with it. Treat every proposed bid as one step toward the target, recheck RPC at 7 and 14 days, and never jump straight to the uncapped bid.
- **Bands.** Decrease when average CPC is more than 110% of affordable CPC. Consider an increase when it is below 85%. Between the two, hold.
- **Step caps scale with evidence.** No bid moves more than 30% down or 20% up in one step. A decrease on fewer than 10 orders is capped at 15%, because revenue per click from a handful of orders can be off by half. Show the uncapped bid next to the capped one, and say when more steps will be needed after the 7-day check.
- **Price changes break RPC.** If price, coupon, or deal changed inside the window, do not act on blended RPC. Use only the days after the change when they meet the sample threshold and cover at least 14 days; otherwise the row is `NEEDS_DATA`. Recompute break-even ACoS at the new price.
- **Protected roles use their own targets.** Launch targets are judged against the launch stop-loss ACoS, not target ACoS. Brand defense and rank defense targets are `hold` unless the user asks for a change and gives a reason.
- **Bid-ups need room to spend.** No bid increase in a campaign that is out of budget most days; route it to `amazon-budget-reallocation-planner` instead, because a higher bid there raises CPC without buying more clicks. No bid increase into an ASIN with low or unknown inventory.
- **Paid CPC above the bid.** When average CPC is above the bid, dynamic up-and-down bidding or placement adjustments are adding to it. Add an `investigate` row for the bidding strategy and placements; a base-bid change alone may not fix it.

## Write-Readiness Statuses

Every row uses exactly one status:

- `PLANNING_ONLY`: hold, monitor, or investigate row with no live write.
- `NEEDS_DATA`: missing current bid, margin, price history, role, or a clean post-change window that could change the decision.
- `BLOCKED`: the change is unsafe: below the sample threshold for the direction, protected role without a reason, campaign out of budget for a bid-up, inventory below the gate, or ad types blended.
- `APPROVAL_REQUIRED`: specific enough to review; still needs explicit human approval and live preflight.
- `APPROVAL_READY`: every field below is present and live preflight matched the current bid and state. Still not "execute now".

No row is `APPROVAL_READY` without account, marketplace, ad type, campaign ID, ad group ID, target ID, target text, match type, current bid, proposed bid, uncapped bid, clicks, orders, sales, RPC, average CPC, affordable CPC, break-even CPC, role, approval text, preflight checks, readback checks, and 3, 7, and 14-day monitoring with a rollback rule.

## Action Row Schema

```text
row_id | action_type | write_readiness | role | protected | reason
account | marketplace | ad_type | campaign_id | ad_group_id | target_id | target_text | match_type | advertised_asin
current_bid | uncapped_bid | proposed_bid | delta_pct | step_capped
clicks | spend | orders | sales | acos | rpc | avg_cpc | affordable_cpc | break_even_cpc | cpc_to_affordable
bidding_strategy | placement_note | budget_capped | inventory_gate_result | price_change_in_window
expected_cpc_after | risk | confidence
approval_text | preflight_checks | readback_checks | monitoring_3d | monitoring_7d | monitoring_14d | rollback
```

Action types: `bid_decrease`, `bid_increase`, `hold`, `investigate`. Use `missing` for unavailable values. Do not invent bids, margins, or prices.

## Workflow

1. Establish coverage: window, attribution-lag exclusion, sales events, ad types, reports present, target ACoS, margins, roles, bidding strategies, budget pressure, price history. Separate Sponsored Products, Sponsored Brands, and Sponsored Display.
2. Compute per target: average CPC, RPC, ACoS, conversion rate, affordable CPC, break-even CPC, and average CPC as a share of affordable CPC.
3. Apply gates in this order: sample threshold, zero orders, price change, protected role, band, budget pressure and inventory (bid-ups only), paid CPC above bid.
4. Size each change: uncapped bid, step cap, proposed bid, expected CPC after the change.
5. Set readiness, approval text, preflight, readback, and 3, 7, and 14-day monitoring per row.

## Output Format

1. **Data Coverage And Thresholds**: window, exclusions, sources, missing data, target ACoS, break-even ACoS per ASIN, sample thresholds, bands, step caps, confidence.
2. **Bid Check Table**: Target | Match | Role | Clicks | Orders | RPC | Avg CPC | Affordable CPC | Break-even CPC | CPC vs affordable | Decision.
3. **Proposed Bid Changes**: current bid, uncapped bid, proposed bid, expected CPC after, and the full action rows.
4. **Held And Routed Targets**: low sample, zero orders (routed to wasted-spend triage), price changes, protected roles, budget-capped campaigns, with what would unblock each.
5. **Investigate**: bidding strategy and placement findings where paid CPC is above the bid.
6. **Monitoring Plan**: 3, 7, and 14-day checks with rollback rules.
7. **Missing Data / Next Pulls**: what would raise confidence, in priority order.

## Missing Data Handling

- No margin or break-even ACoS: use target ACoS for affordable CPC, report break-even CPC as `missing`, and say profitability cannot be concluded.
- No target ACoS: ask. Do not assume one.
- No current bid: the row is `NEEDS_DATA`. Do not size a change from average CPC alone.
- No price or deal history: say RPC assumes a stable price and lower confidence; flag any ASIN whose average order value moved more than 10% between the first and second half of the window.
- No bidding strategy or placement data: lower confidence on every target whose average CPC is above its bid.
- No roles: scan for branded terms, own ASINs, and launch dates; anything that might be protected is `NEEDS_DATA` instead of a bid change.
- No budget pressure data: bid increases are `NEEDS_DATA`.

## Live Execution

This skill proposes bid changes only. If it runs next to an Amazon Ads API, MCP server, or bulk-upload tool with write access, connection is not permission. Before any write:

- The user approves exact row IDs in a separate message. "Apply all" is not approval.
- Live preflight confirms each target's state and current bid still match the row. A mismatch blocks the row and produces a refreshed row for re-approval.
- If readback cannot confirm a change, report `readback_pending` or `readback_failed`, not success.
- Monitoring starts with the 3, 7, and 14-day checks from each row. The next step on a step-capped row waits for the 7-day check.
