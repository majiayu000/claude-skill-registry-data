---
name: amazon-placement-optimization-review
description: "Review Amazon Sponsored Products performance by placement (Top of Search, Rest of Search, Product Pages, and the off-Amazon creator and publisher placements) and recommend placement bid adjustment changes and the off-Amazon serving setting only when the data supports them. Use when an operator asks whether placement modifiers are right, why one placement has high ACoS, whether to raise Top of Search for rank, or whether to limit off-Amazon spend after the August 2026 change that opted campaigns into off-Amazon placements by default. Produces approval-gated modifier_increase, modifier_decrease, off_amazon_setting, hold, and investigate rows with per-placement revenue per click, affordable CPC, sample thresholds, step caps, bidding-strategy interaction, and 3, 7, and 14-day monitoring. Works from the placement report plus current modifiers, bidding strategy, and off-Amazon setting per campaign; returns NEEDS_DATA when the off-Amazon row or setting is missing."
---

# Amazon Placement Optimization Review

Shared defaults for sample thresholds, data windows, step caps, and gates: [Evidence thresholds](references/evidence-thresholds.md). User-provided thresholds override them. Where this file and the shared defaults differ, the shared defaults win.

## Purpose

Find placements that are paying more per click than the click earns, and proven placements that are under-weighted, then propose a modifier change or an off-Amazon setting change for each one that has enough evidence.

```text
rpc_p            = attributed sales / clicks            (per campaign and placement)
affordable_cpc_p = rpc_p x target ACoS
cpc_to_affordable_p = avg_cpc_p / affordable_cpc_p
```

Placement modifiers are set per campaign, so the unit of decision is one campaign and one placement. A modifier changes the bid for every keyword and target in the campaign on that placement.

This skill never changes an account. Every row is a proposal that needs explicit human approval, live preflight, readback, and monitoring before any tool executes it.

## Placements And What Controls Them

Full label mapping and platform notes: [Placement rules](references/placement-rules.md).

| Placement | Lever in this skill | Notes |
|---|---|---|
| Top of Search | Placement bid adjustment (0% to 900%) | Dynamic up-and-down bidding can add more on top. |
| Rest of Search | Placement bid adjustment (0% to 900%) | Some exports label it "Other on-Amazon". |
| Product Pages | Placement bid adjustment (0% to 900%) | Some exports label it "Detail Page on-Amazon". |
| Off Amazon (creator content, publisher sites and apps) | Campaign setting "Increase reach" (default) or "Limit off-Amazon spend" | Placement bid adjustments do not apply. The base bid and the bidding strategy do. |

Since 10 August 2026 Sponsored Products campaigns serve off Amazon by default, at their existing bids and budgets, with "Increase reach" selected. "Limit off-Amazon spend" lowers off-Amazon delivery; it is not an off switch.

## Required Inputs

Gather, derive, or mark unavailable:

- Marketplace, account/profile, currency, ad type (Sponsored Products only), and the exact window. Default to the last 30 complete days ending at T-3. Exclude Prime Day, Black Friday to Cyber Monday, and big deal periods.
- Placement report by campaign: campaign ID and name, placement, impressions, clicks, spend, orders, sales.
- Current placement bid adjustments per campaign (Top of Search, Rest of Search, Product Pages).
- Bidding strategy per campaign (fixed, dynamic down only, dynamic up and down).
- Off-Amazon serving setting per campaign ("Increase reach" or "Limit off-Amazon spend").
- Target ACoS. Margin before ads or break-even ACoS per ASIN.
- Optional: campaign role (scale, discovery, brand defense, rank push, launch) with any ACoS tolerance, stop-loss, and the reason for a rank push.
- Optional: days out of budget per campaign; inventory days of supply and lead time per advertised ASIN.

## Core Rules

Full formulas, thresholds, and edge cases: [Placement rules](references/placement-rules.md).

- **Per placement sample first.** No modifier change on a placement below 30 clicks and 3 orders. A modifier increase needs 10 orders in that placement. Below that, mark the placement `insufficient data` and hold. Never pool placements or campaigns to cross a threshold.
- **Size the effective bid, not the percentage.** The modifier multiplies the base bid by `1 + modifier`. Scale that multiplier by `affordable_cpc_p / avg_cpc_p`, apply the step cap to the multiplier, then convert back to a modifier. A move from 150% to 100% is a 20% cut in the effective bid, not a 50-point tweak.
- **Bands.** Decrease when placement CPC is above 110% of placement affordable CPC; increase candidate below 85%; hold between.
- **Step caps.** Effective bid on a placement moves at most 30% down (15% with fewer than 10 orders) or 20% up per step. Protected campaigns: 20% either way, only with a stated reason and owner confirmation. Floor 0%, ceiling 900%.
- **Bidding strategy interacts.** Dynamic up and down can raise the bid further after the modifier (Amazon's help describes up to 100% on Top of Search and 50% elsewhere). Show the possible maximum bid per placement (`base x (1 + modifier) x strategy uplift`). When a placement is above its band (`cpc_to_affordable_p` > 1.10, against the same affordable CPC the row uses, so the stop-loss for launch and rank push) under up and down, add an `investigate` row for the strategy next to any modifier row, because the strategy is adding to the cost the modifier sets. Dynamic down only and fixed bids leave the modifier as the main lever.
- **Do not chase rank on a weak placement.** Never raise a Top of Search modifier when Top of Search converts worse than the campaign's other placements or is above its band, even for a rank push. Rank-push campaigns are judged against their stop-loss ACoS, with a stated keyword and reason; without them the row is `NEEDS_DATA`.
- **A 0% modifier cannot go lower.** When Rest of Search or Product Pages is over the band and its modifier is already 0%, the fix is a lower base bid plus a higher modifier on the placements that earn it. That touches keyword bids, so add an `investigate` row routed to `amazon-revenue-per-click-bid-check`; do not propose base-bid changes here. The same applies when a modifier decrease's uncapped value is below 0%: propose the capped decrease and add the routed `investigate` row in the same output.
- **Off Amazon is its own decision.** Modifiers do not reach it, so cutting Top of Search does not cut off-Amazon spend. Recommend "Limit off-Amazon spend" only when the Off Amazon row has 30 clicks and is above the band with 3 or more orders, or passes both zero-order gates. Keep "Increase reach" when the row is efficient. Hold when the sample is small.
- **Missing off-Amazon data is `NEEDS_DATA`.** If the window includes days from 10 August 2026, the campaign is set to "Increase reach" or the setting is unknown, and the export has no Off Amazon row, do not assume zero. Ask for the placement report from the console or the Ads API with placement classification. Creator-level results are not in the placement report, so do not recommend creator exclusions from it.
- **Increases need room.** No modifier increase in a campaign out of budget on more than half the days (route to `amazon-budget-reallocation-planner`) or for an ASIN below the inventory gate.
- **Protected roles.** Brand defense: hold. Launch: judge against the launch stop-loss. Rank push: see above.
- **Decreases first.** When one campaign has both a modifier decrease and a modifier increase that qualify, propose the decrease now and the increase after the 7-day check. An off-Amazon setting change does not delay an on-Amazon modifier change in the same campaign, because the placement report measures them on separate rows.

## Write-Readiness Statuses

Every row uses exactly one status:

- `PLANNING_ONLY`: hold, monitor, or investigate row with no live write.
- `NEEDS_DATA`: missing modifier, bidding strategy, off-Amazon setting or row, role reason, or margin that could change the decision.
- `BLOCKED`: the change is unsafe: below the sample threshold for the direction, protected without a reason, budget-capped or low-inventory increase, or ad types blended.
- `APPROVAL_REQUIRED`: specific enough to review; still needs explicit human approval and live preflight.
- `APPROVAL_READY`: every field below is present and live preflight matched the current modifier, strategy, and setting. Still not "execute now".

No row is `APPROVAL_READY` without account, marketplace, campaign ID, placement, current and proposed modifier or setting, bidding strategy, clicks, orders, sales, RPC, average CPC, affordable CPC, role, approval text, preflight, readback, and 3, 7, and 14-day monitoring with a rollback rule.

## Action Row Schema

```text
row_id | action_type | write_readiness | role | protected | reason
account | marketplace | ad_type | campaign_id | campaign_name | placement | advertised_asins
current_modifier | uncapped_modifier | proposed_modifier | effective_bid_change_pct | step_capped
current_off_amazon_setting | proposed_off_amazon_setting
bidding_strategy | max_bid_multiplier_now | max_bid_multiplier_after
clicks | spend | orders | sales | cvr | acos | rpc | avg_cpc | affordable_cpc | break_even_cpc | cpc_to_affordable
budget_capped | inventory_gate_result | expected_cpc_after | risk | confidence
approval_text | preflight_checks | readback_checks | monitoring_3d | monitoring_7d | monitoring_14d | rollback
```

Action types: `modifier_increase`, `modifier_decrease`, `off_amazon_setting`, `hold`, `investigate`. Use `missing` for unavailable values and `n/a` where a field does not apply. Do not invent modifiers, settings, or bulksheet values.

## Workflow

1. Establish coverage: window, T-3 end, events, Sponsored Products only, placement labels mapped, current modifiers, strategies, off-Amazon settings, roles, target ACoS, margins, budget pressure, inventory.
2. Compute per campaign and placement: CVR, average CPC, RPC, ACoS, affordable CPC, break-even CPC, CPC vs affordable, and the possible maximum bid multiplier.
3. Apply gates in order: label mapped, sample threshold, protected role, band, 0% floor, bidding strategy, budget and inventory (increases only), decreases first.
4. Off Amazon: row present or `NEEDS_DATA`, sample, band or zero-order gates, current setting.
5. Size each change: uncapped multiplier, step cap, proposed modifier, expected placement CPC after.
6. Set readiness, approval text, preflight, readback, and monitoring per row.

## Output Format

1. **Data Coverage And Thresholds**: window, exclusions, label mapping, sources, missing data, target ACoS, thresholds, bands, caps, confidence.
2. **Placement Table**: Campaign | Placement | Modifier | Clicks | Orders | CVR | Avg CPC | RPC | Affordable CPC | CPC vs affordable | Decision. Mark `insufficient data` where the sample is short.
3. **Proposed Modifier Changes**: current, uncapped, proposed modifier, effective bid change, possible maximum bid before and after, full action rows.
4. **Off-Amazon Review**: per campaign: setting, Off Amazon row or `NEEDS_DATA`, decision, and how to apply it.
5. **Held, Blocked, And Routed**: low sample, protected, 0% floor routed to the bid check, budget-capped, inventory-gated, with what would unblock each.
6. **Monitoring Plan**: 3, 7, and 14-day checks with rollback rules.
7. **Missing Data / Next Pulls**.

## Missing Data Handling

- No current modifiers: every modifier row is `NEEDS_DATA`. Do not assume 0%.
- No bidding strategy: lower confidence; no increase on Top of Search, because up and down may already double it.
- No off-Amazon setting and no Off Amazon row: `NEEDS_DATA` for the off-Amazon decision on every campaign whose window includes days from 10 August 2026.
- Unknown placement label: list it unmapped and leave it out of decisions.
- No margin: use target ACoS, report break-even CPC as `missing`.
- No target ACoS: ask. Do not assume one.
- No roles: anything branded, own-ASIN, launch, or rank-like is `NEEDS_DATA` instead of a change.

## Live Execution

This skill proposes placement and setting changes only. If it runs next to an Amazon Ads API, Live Ads MCP, or bulk-upload tool with write access, connection is not permission. Before any write:

- The user approves exact row IDs in a separate message. "Apply all" is not approval.
- Live preflight confirms each campaign's current modifiers, bidding strategy, and off-Amazon setting still match the row. A mismatch blocks the row.
- For bulksheets, read the accepted values of the off-Amazon column from a fresh download; never guess them.
- If readback cannot confirm the change, report `readback_pending` or `readback_failed`, not success.
- The next step on a step-capped row waits for its 7-day check.
