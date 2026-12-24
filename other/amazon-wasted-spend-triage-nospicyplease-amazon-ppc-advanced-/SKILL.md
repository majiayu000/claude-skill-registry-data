---
name: amazon-wasted-spend-triage
description: "Find Amazon Ads spend that buys nothing and propose what to cut: bid-downs, negative keywords, or pauses. Use when spend or ACoS is too high or the user asks what to negate. Keeps brand, own-ASIN, launch, and low-sample spend out of the waste figure. Works from search term and targeting reports."
---

# Amazon Wasted Spend Triage

Shared defaults for sample thresholds, data windows, step caps, and gates: [Evidence thresholds](references/evidence-thresholds.md). User-provided thresholds override them. Where this file and the shared defaults differ, the shared defaults win.

Where to download each input, and what to tell the user when one is missing: [Where to get inputs](references/where-to-get-inputs.md).

## Purpose

Find the spend that is actually wasted, and only that spend. Most "waste" lists mix four things that look the same in a report but need different treatment: spend that buys nothing, spend that is deliberately unprofitable for a reason (conquesting, category defense), spend that protects the brand or own ASINs, spend that supports a launch, and spend that is simply too new or too small to judge.

This skill separates them, puts a dollar figure on true waste, and proposes the narrowest safe action for each entity. It never changes an account. Every action row is a proposal that needs explicit human approval, live preflight, readback, and monitoring before any tool executes it.

## Required Inputs

Gather, derive, or mark unavailable:

- Marketplace, account/profile, currency, timezone, ad type, and the exact analysis window. Default to the last 30-60 complete days; exclude or flag the most recent 2-3 days because attribution is still settling.
- Search term report: campaign, ad group, targeting/keyword, match type, search term, impressions, clicks, spend, orders, sales.
- Targeting report: keyword or product-target ID, text/expression, match type, state, current bid, clicks, spend, orders, sales.
- Campaign structure: campaign and ad group IDs/names, targeting type, state, budget, advertised ASINs, and strategic role if known.
- Optional economics: product price, margin before ad spend or break-even ACoS, target ACoS or target CPA.
- Optional protection lists: branded terms (including misspellings), own ASINs, launch-tagged campaigns or ASINs with launch dates and objectives, declared conquest or defense campaigns.
- Optional context: current negatives, inventory, Featured Offer / Buy Box, recent bid/budget/listing changes, purchased-product report, total sales.

## Spend Buckets

Classify every entity that carries meaningful spend into exactly one bucket. Check protection first, then sample size, then performance. Full decision order and thresholds: [Triage rules](references/triage-rules.md).

| Bucket | Meaning | Default treatment |
|---|---|---|
| `brand defense` | Branded term, own-brand target, or own-ASIN product target. | Protected. Investigate incrementality; never negate or pause without a protected flag. |
| `launch support` | Entity tied to a launch-tagged campaign or an ASIN inside its launch window. | Protected. Judge against the launch objective and stop-loss, not mature ACoS. |
| `strategic` | Declared conquest, category defense, or deliberate discovery with a stated ACoS tolerance. | Judge against the stated tolerance. Bid-down before any negative or pause. |
| `low-sample noise` | Below the click or spend threshold. | Monitor. Never call it waste. |
| `true waste` | Passed the sample threshold and is irrelevant, or has zero orders past the spend gate, or is above break-even ACoS with enough orders. | Bid-down, negative, or pause, with the narrowest scope that works. |

Entities that pass the threshold and stay at or below break-even ACoS are listed once as `not waste` and get no action row. Above target but below break-even is an efficiency question, not waste.

## Sample Threshold

Never classify an entity as `true waste` until it passes both gates. Use the user's thresholds when given; otherwise:

- Click gate: `clicks >= max(20, ceil(3 / baseline_CVR))`, where baseline CVR is the advertised ASIN's conversion rate across all campaigns of the same ad type, else the account's. Clearly irrelevant terms (a different product the brand does not sell) may use `max(20, ceil(2 / baseline_CVR))`; branded, competitor, own-ASIN, and unclear terms may not.
- Spend gate for zero-order entities: `spend >= 1.5 x target_CPA`, where `target_CPA = price x target_ACoS`.
- Above-break-even entities with orders also need `orders >= 3` or the click gate, so one expensive order does not trigger a cut.

State the thresholds used, and how each was derived, at the top of the output. If baseline CVR, price, or target ACoS is missing, use the click floor of 20 and a spend gate the user confirms, and lower confidence.

## Protected Entities

An entity is protected when it matches a branded term, an own ASIN, a launch-tagged campaign or ASIN, or a declared defense or conquest role. Details on matching rules: [Protection and blast radius](references/protection-and-blast-radius.md).

- Never recommend a negative or a pause on a protected entity without `protected: yes`, the protection reason, and a note that the brand, launch, or campaign owner must confirm.
- Prefer `investigate` or `bid_down` over `negative` or `pause` for protected entities.
- When protection lists are missing, say so, scan for likely brand tokens and ASIN-shaped terms, and mark anything that might be protected as `NEEDS_DATA` instead of cutting it.

## Negatives And Blast Radius

- Default to negative exact. Use negative phrase only for a clearly irrelevant query family.
- Every negative phrase row must list its blast radius: every other search term in the report the phrase would block, with their clicks and orders. Block the phrase when any covered term has `>= 2` orders, is branded, contains an own ASIN, or belongs to a launch-tagged entity. Offer negative exact instead.
- Block any negative, exact or phrase, when the same normalized term has `>= 2` orders in the window across campaigns. Use bid-down or monitor instead.
- State the negative's scope: ad-group level or campaign level, and why.

## Action Types

Use one action per row: `bid_down`, `negative_exact`, `negative_phrase`, `pause`, `monitor`, or `investigate`. Bid-down math, pause guards, and the waste-dollar formula are in [Triage rules](references/triage-rules.md).

## Write-Readiness Statuses

Every action row uses exactly one status:

- `PLANNING_ONLY`: monitor or investigate row, or analysis with no live write.
- `NEEDS_DATA`: missing ID, current value, economics, protection list, or blast-radius data that could change the decision.
- `BLOCKED`: the action is unsafe: protected traffic, blast radius hits converting or protected terms, recent-order guard fails, or ad types are blended.
- `APPROVAL_REQUIRED`: specific enough to review; still needs explicit human approval and live preflight before any write.
- `APPROVAL_READY`: every field below is present and live preflight has matched current state. Still not "execute now".

No row is `APPROVAL_READY` without account, marketplace, ad type, campaign ID, ad group ID, keyword/target ID or negative text and scope, current state, current value, proposed value, bucket, protected flag, sample-threshold result, blast radius (for negatives), recent-order check, approval text, preflight checks, readback checks, and 7/14-day monitoring.

## Action Row Schema

- `row_id | action_type | write_readiness | bucket | protected | protection_reason`
- `account | marketplace | ad_type | campaign_id | campaign_name | ad_group_id | ad_group_name`
- `entity_type | entity_id | entity_text | match_type | negative_scope`
- `clicks | spend | orders | sales | acos | sample_threshold_result`
- `current_state | current_value | proposed_value | waste_spend`
- `blast_radius | recent_orders_check | reason | risk | confidence`
- `approval_text | preflight_checks | readback_checks | monitoring_7d | monitoring_14d`

Use `missing` for unavailable values. Do not invent IDs, bids, or margins.

## Workflow

1. Establish coverage: window, ad types, reports present, freshness, economics, protection lists. Separate Sponsored Products, Sponsored Brands, and Sponsored Display; never apply SP logic to blended rows.
2. Derive thresholds and state them.
3. Normalize terms (case, spacing, punctuation, ASIN casing) and aggregate orders per normalized term across campaigns for the recent-order guard.
4. Tag protected entities.
5. Classify each entity into one bucket in the order: protected (brand defense, launch support, strategic), then low-sample noise, then true waste or not waste.
6. For true waste, choose the narrowest action, compute waste spend, check blast radius and recent orders, and set readiness.
7. For protected buckets, check them against their own objective or tolerance; propose investigate, bid-down, or monitor, and flag any cut as protected.
8. Build monitoring: what should happen to spend, orders, and covered terms after 7 and 14 days, and the rollback if it does not.

## Output Format

Follow [Output shape](references/output-shape.md): open with the Result and Changes to approve, keep these sections short, and end with the full action rows in one CSV block.

1. **Data Coverage And Thresholds**: window, sources, missing data, thresholds used and how they were derived, confidence.
2. **Spend Summary**: total spend and spend per bucket, with the true-waste dollar figure.
3. **Spend Classification Table**: Entity | Campaign / Ad Group | Clicks | Spend | Orders | ACoS | Bucket | Protected | Why.
4. **Action Rows**: the schema above.
5. **Blocked And Protected Cuts**: cuts that were considered and blocked, with the reason, so nobody re-adds them later.
6. **Watchlist**: low-sample entities and when to re-check them.
7. **Monitoring Plan**: 7-day and 14-day checks with rollback rules.
8. **Missing Data / Next Pulls**: what would raise confidence, in priority order.

## Missing Data Handling

- No margin or break-even ACoS: do not call above-target entities unprofitable. Classify zero-order entities only, use target ACoS as a proxy if given, and say profitability cannot be concluded.
- No target ACoS or price: no CPA spend gate; use the click gate and ask for the target.
- No branded terms or own ASINs: brand and own-ASIN protection is a best-effort scan; any likely match is `NEEDS_DATA`.
- No launch dates or tags: say launch support cannot be identified; recently created campaigns or ASINs go to `investigate`.
- No targeting report or current bids: bid-down rows are `NEEDS_DATA`.
- No current negatives list: negative rows cannot be `APPROVAL_READY` because duplicates and conflicts are unchecked.
- No purchased-product report: do not conclude that a converting term sold the wrong ASIN.

## Live Execution

This skill proposes actions only. If it runs next to an Amazon Ads API, MCP server, or bulk-upload tool with write access, connection is not permission. Before any write:

- The user approves exact row IDs in a separate message. "Apply all" is not approval.
- Live preflight confirms the entity, state, and current value still match the row. A mismatch blocks the row and produces a refreshed row for re-approval.
- Only the approved rows are executed.
- The changed entities are read back. If readback cannot confirm the change, report `readback_pending` or `readback_failed`, not success.
- Monitoring starts with the 7-day and 14-day checks from the row.
