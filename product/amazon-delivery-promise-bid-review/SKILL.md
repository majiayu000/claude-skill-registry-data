---
name: amazon-delivery-promise-bid-review
description: "Review whether Amazon delivery speed should change Sponsored Products bids. Compares the delivery promise shoppers see for the advertised ASIN with the promise of the other organic top 10 results on the same search, per keyword and delivery ZIP code, then decides whether to hold, test a bid up, pull a bid back, or fix regional inventory first. Use when an operator asks to bid harder where delivery is fast, to pull back because delivery got slow, why conversion fell after a stockout or a switch to merchant fulfilment, or whether ads can show only to shoppers with 2-day delivery. Produces approval-gated delivery_test_up, delivery_pullback, prioritize, inventory_investigate, hold, and investigate rows with sample thresholds, step caps, protected roles, and 3, 7, and 14-day monitoring. Works with any source of promise checks (rank tracker, search results API, browser, or CSV) plus a keyword or targeting report; returns NEEDS_DATA when ZIP coverage, competitor promises, or check history is too thin."
---

# Amazon Delivery Promise Bid Review

Shared defaults for sample thresholds, data windows, step caps, and gates: [Evidence thresholds](references/evidence-thresholds.md). User-provided thresholds override them. Where this file and the shared defaults differ, the shared defaults win, with one exception: the two delivery test steps keep their own smaller caps (15% down, 10% up) and their own sample gates, for every role.

## Purpose

Amazon shows each shopper a delivery promise that depends on where they are, where the stock is, and the time of day. A slow promise costs conversions; a fast one wins them. Sponsored Products has no delivery-speed targeting and no shopper-location targeting, so the promise cannot be targeted directly. It can be measured, and bids can react to it.

This skill measures the promise against the competitors on the same search and turns the result into one decision per ASIN and keyword. A question about a lever outside Sponsored Products (for example excluding a region) gets its own `investigate` row.

```text
our_days          = promised delivery date - check date        (latest date of a range)
field_median_days = median promise of the other organic top 10 results
gap_days          = field_median_days - our_days               (positive = we deliver sooner)
```

Two ideas carry the whole skill:

- **Judge against the field, not a fixed number of days.** Four days is slow for phone cases and fast for furniture.
- **Conversion data already contains the delivery effect, unless the promise changed recently.** A stable promise is priced into revenue per click, so bids stay with `amazon-revenue-per-click-bid-check`. A promise that changed inside the data window makes that revenue per click stale, and only then does this skill propose a delivery-specific bid step.

This skill never changes an account. Every row is a proposal that needs explicit human approval, live preflight, readback, and monitoring before any tool executes it.

## What Amazon Does And Does Not Offer

- Sponsored Products bids, budgets, and placement adjustments apply to every shopper nationally. There is no setting for delivery speed, ZIP code, state, or region. Never propose one, and never describe a workaround as if it were one.
- A regional gap is an inventory problem first. The ads lever for regions sits outside Sponsored Products (for example Amazon DSP location controls); this skill only raises it as an `investigate` row.
- Checked in December 2026 against Amazon's own [Sponsored Products best practices guide](https://advertising.amazon.com/library/guides/sponsored-products-best-practices): it lists keyword, product, category, and negative targeting plus placement bid adjustments, and no location or delivery-speed option. Amazon's self-service display ads for businesses that do not sell in the Amazon store do accept locations (postal codes, cities, states); that is a different product and does not advertise a listing.
- Platform features change. If the operator says Amazon has added a delivery or location control, ask for the help page or a screenshot before using it.

## Required Inputs

Gather, derive, or mark unavailable. Sources and field mapping: [Data sources](references/data-sources.md).

- Marketplace, account/profile, currency, ad type (Sponsored Products only), and the exact ad window. Default to the last 30 complete days ending at T-3.
- Delivery-promise checks, one row per ASIN, keyword, ZIP code, and check time: our promised delivery date, and the promised dates of the other organic top 10 results. At least 3 ZIP codes in 3 different regions, and checks on at least 2 different days in the 7 days up to the most recent check.
- Earlier checks from inside the ad window, to tell a stable promise from one that changed. Without them the change is `unknown`.
- Keyword or targeting report: keyword or target ID, campaign, ad group, advertised ASIN, current bid, clicks, spend, orders, sales.
- Target ACoS. Margin before ads or break-even ACoS per ASIN.
- Optional: campaign role (scale, discovery, brand defense, rank push, launch) with any stop-loss; days out of budget; days of supply and lead time per ASIN; fulfilment type per ASIN; stock by region or fulfilment center; an event date the operator cares about.

## Core Rules

Full formulas, thresholds, and edge cases: [Delivery promise rules](references/delivery-promise-rules.md).

- **Coverage first.** A position needs 3 or more ZIP codes in 3 regions, 5 or more competitor promises read per check, and 2 or more latest check days that agree. Below that the row is `NEEDS_DATA`. The most recent check must also be no more than 3 days older than the review date (the day the ad report was pulled, not the day the skill runs on saved files); when it is older, report the position and mark every bid step `NEEDS_DATA` until a fresh check. One ZIP code or one screenshot is an anecdote.
- **Per ZIP status.** `faster` when `gap_days` is 2 or more, `slower` when it is -2 or less, `level` between.
- **Position per ASIN and keyword.** `regional_gap` when our slowest ZIP is 3 or more days behind our own median and is not `faster` than the field; else `advantage` when at least two thirds of ZIP codes are `faster` and none is `slower`; `disadvantage` when at least two thirds are `slower`; otherwise `level`.
- **Change.** `improved` or `worsened` when our median days moved by 2 or more between the earlier checks and the latest checks (the 7 days ending on the most recent check, split at a shift inside them), with the change date inside the ad window; `stable` when it did not; `unknown` without earlier checks. A move of 2 or more in the field while our promise held counts the same way; say that the field moved. A move seen on the most recent check day only is not a change yet: `hold` and re-check.
- **Stable promise: no delivery-specific bid change.** `advantage` and `stable` is a `prioritize` row routed to `amazon-revenue-per-click-bid-check`. `disadvantage` and `stable` is a `hold` that blocks increases; the cost of the slow promise is already in the revenue per click.
- **Recent change with fewer than 14 settled days after it (change day and window end both counted): one small test step.** `worsened` into `disadvantage`: `delivery_pullback`, bid down at most 15%, with 30 clicks and 3 orders. `improved` into `advantage`: `delivery_test_up`, bid up at most 10%, with 10 orders, paid CPC not above 110% of affordable CPC, the campaign not budget-capped, and the ASIN above the inventory gate.
- **Recent change with 14 or more settled days after it.** Route to `amazon-revenue-per-click-bid-check` on post-change days only. No delivery-specific step.
- **Regional gap: inventory first.** `inventory_investigate` with the slow ZIP codes, days behind, and what to check (stock by region, inbound shipments, fulfilment type). No bid change for the gap, and no bid increase while it is open. When the operator confirms the cause cannot be changed, the gap is `standing`: the row becomes a `hold` and bids go to `amazon-revenue-per-click-bid-check`. Never assume a gap is standing.
- **Event date.** When the operator gives a date and our promise in most ZIP codes lands after it, treat the position as `disadvantage` and `worsened` for the keywords the operator names as event-driven. Never guess which keywords are gift or event searches.
- **Protected roles.** Brand defense, rank defense, and launch: `hold`, unless the owner states a reason and confirms. A changed promise is not a stated reason by itself, and neither is a general instruction such as "act if the numbers look wrong": show the position, the change, and the step that would apply, and ask. The test step sizes above still apply.
- **No conversion forecast.** Do not state how much conversion or sales will change. Do not say delivery speed caused a past change unless the change date, the promise history, and the before and after conversion all line up; otherwise call it a hypothesis.
- **One step, then measure.** A second step on the same keyword waits for the 7-day check. When the promise returns to its earlier state, the rollback is the earlier bid.

## Write-Readiness Statuses

Every row uses exactly one status:

- `PLANNING_ONLY`: prioritize, hold, inventory, or investigate row with no live write. This includes a `hold` because a test step gate failed, a protected keyword without owner confirmation, and an open regional gap; name the failing gate and what would unblock it.
- `NEEDS_DATA`: ZIP coverage, competitor promises, check history, current bid, clicks, orders, target ACoS, role, or inventory is missing and could change the decision.
- `BLOCKED`: the operator asked for a specific bid change and a gate refuses it: below the sample threshold for the direction, protected without a reason, budget-capped or low-inventory increase, an open regional gap, or ad types blended.
- `APPROVAL_REQUIRED`: specific enough to review; still needs explicit human approval and live preflight.
- `APPROVAL_READY`: every field below is present and live preflight matched the current bid and a fresh promise check. Still not "execute now".

No row is `APPROVAL_READY` without account, marketplace, campaign ID, ad group ID, keyword or target ID, ASIN, current and proposed bid, position, change, change date, ZIP codes checked, our days, field median days, clicks, orders, sales, RPC, average CPC, affordable CPC, role, approval text, preflight, readback, and 3, 7, and 14-day monitoring with a rollback rule.

## Action Row Schema

```text
row_id | action_type | write_readiness | role | protected | reason
account | marketplace | ad_type | campaign_id | ad_group_id | keyword_or_target_id | keyword_text | match_type | asin
promise_source | zips_checked | regions_checked | check_days | competitors_read_min
our_median_days | field_median_days | zips_faster | zips_level | zips_slower | slowest_zip | slowest_zip_days
position | gap_status | change | change_date | settled_days_after_change | event_date
current_bid | proposed_bid | bid_change_pct | step_capped
clicks | spend | orders | sales | cvr | acos | rpc | avg_cpc | affordable_cpc | break_even_cpc | cpc_to_affordable
budget_capped | inventory_gate_result | risk | confidence
approval_text | preflight_checks | readback_checks | monitoring_3d | monitoring_7d | monitoring_14d | rollback
```

Action types: `delivery_test_up`, `delivery_pullback`, `prioritize`, `inventory_investigate`, `hold`, `investigate`. A row that lacks the data for a position is an `investigate` row with status `NEEDS_DATA`. Full action rows are required for bid test steps; other rows can be one table line each. Use `missing` for unavailable values and `n/a` where a field does not apply. Do not invent promise dates, competitor promises, bids, or IDs.

## Workflow

1. Establish coverage: ad window and T-3 end, promise source, ZIP codes and regions, check days, competitors read per check, earlier checks, target ACoS, margins, roles, budget pressure, inventory.
2. Convert every promise to days. Compute `gap_days` and the status per ZIP code and check.
3. Per ASIN and keyword: position on the latest checks, change against the earlier checks, change date, settled days after the change. When the checks are in a CSV and Python is available, run `scripts/delivery_position.py --checks <file> --window-start <date> --window-end <date> --review-date <day the ad report was pulled>` for steps 2 and 3 and use its figures; it applies the formulas in the rules file and prints JSON. Without Python, apply the formulas by hand. The script does the arithmetic only; steps 4 to 6 stay with you.
4. Compute CVR, average CPC, RPC, affordable CPC, and CPC vs affordable per keyword from the ad report.
5. Apply gates in order: coverage, regional gap, protected role, change, settled days after change, sample threshold for the direction, band, budget and inventory (increases only).
6. Size each test step, set readiness, approval text, preflight, readback, and monitoring per row.

## Output Format

1. **Data Coverage And Thresholds**: ad window, promise source, ZIP codes, check days, competitors read, missing data, target ACoS, thresholds, caps, confidence.
2. **Delivery Position Table**: ASIN | Keyword | Our median days | Field median days | Faster / level / slower ZIP codes | Slowest ZIP | Position | Change | Decision.
3. **Proposed Bid Test Steps**: current and proposed bid, change, the ad evidence behind it, full action rows.
4. **Regional Gaps And Inventory**: slow ZIP codes, days behind, what to check, and what would close the row.
5. **Held, Blocked, And Routed**: stable positions routed to the bid check, protected keywords, low sample, thin coverage, with what would unblock each.
6. **Monitoring Plan**: 3, 7, and 14-day checks, the promise re-check schedule, and rollback rules.
7. **Missing Data / Next Pulls**.

## Missing Data Handling

- Fewer than 3 ZIP codes or 3 regions: `NEEDS_DATA`; list the regions to add.
- Fewer than 5 competitor promises read on a check: drop that check; if none remain, `NEEDS_DATA`.
- Our ASIN not found on the search for a ZIP code: use the promise from its product page for that ZIP code if available, and say so; otherwise leave the ZIP code out. Not found is not slow.
- No earlier checks: change is `unknown`; `prioritize`, `hold`, and `inventory_investigate` rows only.
- No ad report: positions and inventory rows only; every bid row is `NEEDS_DATA`.
- No current bid: `NEEDS_DATA` for bid rows. Do not assume the average CPC is the bid.
- No target ACoS: ask. Do not assume one.
- No inventory data: no `delivery_test_up`; the inventory gate is `NEEDS_DATA`.
- No roles: anything branded, own-ASIN, launch, or rank-like is `NEEDS_DATA` instead of a change.
- Promise text that cannot be parsed: count it, show an example, and leave it out.

## Live Execution

This skill proposes bid test steps only. If it runs next to an Amazon Ads API, Live Ads MCP, or bulk-upload tool with write access, connection is not permission. Before any write:

- The user approves exact row IDs in a separate message. "Apply all" is not approval.
- Live preflight confirms each keyword's current bid still matches the row, and a promise check from the last 24 hours still shows the row's position. A mismatch blocks the row.
- If readback cannot confirm the change, report `readback_pending` or `readback_failed`, not success.
- Collecting promise checks is a read. Use the operator's own tool, API key, or files; never ask for an API key in the conversation, and follow the terms of the source the operator chooses.
