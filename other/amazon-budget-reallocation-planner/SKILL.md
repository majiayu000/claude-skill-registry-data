---
name: amazon-budget-reallocation-planner
description: "Plan Amazon Ads daily budget moves from isolated waste, unused budget, over-tolerance strategic spend, or inventory-blocked growth into proven, budget-capped winners, inside a stated total budget constraint. Use when an operator asks where to move budget, which campaigns to cut to fund winners, how to rebalance budgets without adding spend, or how to fund campaigns that run out of budget. Produces a from-to reallocation table with current and proposed budgets, protected campaigns that were not cut, inventory gates, and approval-gated rows with 3, 7, and 14-day monitoring. Works from campaign-level exports with budget, spend, and out-of-budget data; optional wasted-spend triage output, inventory days of supply, and campaign roles; lowers confidence when those are missing."
---

# Amazon Budget Reallocation Planner

Shared defaults for sample thresholds, data windows, step caps, and gates: [Evidence thresholds](references/evidence-thresholds.md). User-provided thresholds override them. Where this file and the shared defaults differ, the shared defaults win.

## Purpose

Move daily budget from where it is wasted or cannot be used well into campaigns that are proven, efficient, and held back by budget. Keep the total inside the operator's constraint, and do not break brand defense, rank defense, launch velocity, or inventory limits on the way.

Budget is a blunt lever. A cut on a campaign that never spends its budget frees nothing real. An increase on a campaign that is not out of budget buys nothing. An increase on an ASIN that is about to stock out buys a stockout. This skill checks each of those before proposing a move.

It never changes an account. Every row is a proposal that needs explicit human approval, live preflight, readback, and monitoring before any tool executes it.

## Required Inputs

Gather, derive, or mark unavailable:

- Marketplace, account/profile, currency, timezone, ad type, and the exact window. Default to the last 30 complete days; exclude the most recent 2-3 days for attribution lag.
- Campaign report: campaign ID and name, ad type, state, advertised ASINs, daily budget, spend, sales, orders, clicks, and average and peak daily spend.
- Budget pressure: budget utilization, days out of budget, and average out-of-budget hours per day, from the console's budget insights or the operator's tooling. If missing, use utilization as a proxy and lower confidence.
- Total budget constraint: keep the sum of daily budgets flat, or a stated maximum increase. Ask whether the cap applies to budgets, to expected spend, or both. Default to both.
- Optional: campaign roles (scale, discovery, brand defense, rank defense, launch, conquest) with any ACoS tolerance or stop-loss; margin or break-even ACoS; target ACoS.
- Optional: `amazon-wasted-spend-triage` output (true-waste dollars per campaign and pending cut rows).
- Optional: inventory per ASIN (units available, average daily units across all channels, days of supply, inbound units and ETA, replenishment lead time), Featured Offer / Buy Box, and listing status.

## Campaign Roles In A Reallocation

Classify every campaign into exactly one role. Full rules, thresholds, and formulas: [Reallocation rules](references/reallocation-rules.md).

| Role | Meaning | Default treatment |
|---|---|---|
| `protected` | Brand defense, own-ASIN defense, rank defense, or launch. | Not cut. Listed separately with the reason. A cut needs explicit justification, a risk note, and owner confirmation. |
| `donor` | Unused budget, isolated waste confirmed by triage, strategic spend above its tolerance, or growth blocked by inventory or retail readiness. | `budget_decrease` within the step cap. States whether it frees real spend or only budget. |
| `recipient` | Proven winner: budget-capped, efficient, enough orders, inventory and retail gates pass. | `budget_increase` within the step cap and the headroom estimate. |
| `gated recipient` | Would be a recipient, but inventory is low or unknown, the Featured Offer is lost, or the listing is blocked. | `BLOCKED` or `NEEDS_DATA` increase. Funds wait in reserve. |
| `hold` | None of the above, or too little data. | No change. |

## Core Rules

- **Constraint first.** The sum of proposed budgets must stay within the constraint. Show the balance: current total, decreases, increases, reserve, new total. Leftover freed budget goes to a reserve, not to weaker campaigns.
- **Real spend versus paper budget.** A decrease on an under-used campaign frees budget but not spend. Report `real_spend_change_est` per row, and check the spend constraint against real spend.
- **Step caps.** No campaign moves more than 30% in one step, except a paper-budget trim that stays above peak daily spend. Increases are also capped by the estimated unmet demand from out-of-budget hours.
- **Inventory gate.** No increase into an ASIN with low or unknown inventory. Days of supply after the change must stay at or above the gate (default `max(45, lead time + 14)` days). Unknown inventory is `NEEDS_DATA`; low inventory is `BLOCKED`.
- **Protected campaigns.** Never cut brand defense, own-ASIN defense, rank defense, or launch campaigns to fund something else unless the user gives a reason. Then the row carries `protected: yes`, the reason, a risk note, and owner confirmation.
- **Waste first.** Where wasted-spend triage found waste in a donor, the budget cut is paired with those triage rows, not a replacement for them. Do not fund a recipient that has its own unresolved waste rows.
- **Sequence.** Decreases execute and read back before increases, so the total never exceeds the constraint mid-change.

## Write-Readiness Statuses

Every row uses exactly one status:

- `PLANNING_ONLY`: hold, monitor, or investigate row with no live write.
- `NEEDS_DATA`: missing current budget, utilization, inventory, role, or economics that could change the decision.
- `BLOCKED`: the move is unsafe: inventory below the gate, protected campaign without justification, constraint breached, or ad types blended.
- `APPROVAL_REQUIRED`: specific enough to review; still needs explicit human approval and live preflight.
- `APPROVAL_READY`: every field below is present and live preflight matched current state. Still not "execute now".

No row is `APPROVAL_READY` without account, marketplace, ad type, campaign ID, current budget, proposed budget, delta, role, protected flag, inventory gate result for increases, funding source, constraint check, approval text, preflight checks, readback checks, and 3, 7, and 14-day monitoring with a rollback rule.

## Action Row Schema

```text
row_id | action_type | write_readiness | sequence | role | protected | protection_reason
account | marketplace | ad_type | campaign_id | campaign_name | advertised_asins
current_budget | proposed_budget | delta | delta_pct | avg_daily_spend | utilization | days_out_of_budget | out_of_budget_hours
acos | target_acos | break_even_acos | orders | real_spend_change_est
inventory_dos_after | inventory_gate_result | funding_source | reason | risk | confidence
approval_text | preflight_checks | readback_checks | monitoring_3d | monitoring_7d | monitoring_14d | rollback
```

Action types: `budget_decrease`, `budget_increase`, `hold`, `monitor`, `investigate`. Use `missing` for unavailable values. Do not invent budgets, inventory, or margins.

## Workflow

1. Establish coverage: window, ad types, constraint, reports present, roles, economics, inventory. Separate Sponsored Products, Sponsored Brands, and Sponsored Display; never move budget across blended rows.
2. Compute utilization, headroom, efficiency, and inventory days of supply per campaign and ASIN.
3. Tag protected campaigns first, then classify donors, recipients, gated recipients, and holds.
4. Size each decrease and its real-spend effect. Size each increase by step cap, headroom, and inventory gate.
5. Balance the plan against the constraint. Put leftover into reserve and name the gated recipient it is waiting for.
6. Set readiness, sequence, approval text, preflight, readback, and 3, 7, and 14-day monitoring per row.

## Output Format

1. **Data Coverage, Constraint, And Gates**: window, sources, missing data, the constraint and how it is read, thresholds and gates used, confidence.
2. **Budget Balance**: current total, decreases, increases, reserve, new total; real spend freed versus real spend added.
3. **Campaign Classification**: Campaign | ASIN | Budget | Utilization | Out-of-budget | ACoS | Orders | Role | Protected | Why.
4. **Reallocation Table**: from and to, with campaign, current budget, proposed budget, delta, real spend change, and reason; then the full action rows.
5. **Protected Campaigns**: each protected campaign, why it was not cut, and what it would take to change that.
6. **Gated Recipients And Reserve**: blocked or `NEEDS_DATA` increases, what unblocks them, and how much reserve waits for them.
7. **Execution Sequence**: decreases, readback, then increases.
8. **Monitoring Plan**: 3, 7, and 14-day checks with rollback rules.
9. **Missing Data / Next Pulls**: what would raise confidence, in priority order.

## Missing Data Handling

- No out-of-budget hours or days: use utilization >= 95% as a capped proxy, use the step cap without a headroom estimate, and lower confidence.
- No current budget: the row is `NEEDS_DATA`. Do not size a change as a percent of an unknown budget.
- No inventory for an ASIN: increases into it are `NEEDS_DATA`.
- No margin or break-even ACoS: judge recipients against target ACoS and say profitability cannot be concluded; do not call a donor unprofitable.
- No campaign roles: scan names and targeting for brand, own-ASIN, launch, and defense signals; anything that might be protected is `NEEDS_DATA` instead of a donor.
- No wasted-spend triage: do not invent a waste figure; name `amazon-wasted-spend-triage` as the next step for donors above break-even.
- No constraint stated: ask, and plan to a flat total until answered.

## Live Execution

This skill proposes budget changes only. If it runs next to an Amazon Ads API, MCP server, or bulk-upload tool with write access, connection is not permission. Before any write:

- The user approves exact row IDs in a separate message. "Apply all" is not approval.
- Live preflight confirms each campaign's state and current budget still match the row, and recomputes the constraint. A mismatch blocks the row and produces a refreshed row for re-approval.
- Approved decreases execute first and are read back; approved increases follow only after the decreases are confirmed.
- If readback cannot confirm a change, report `readback_pending` or `readback_failed`, not success, and hold the increases that depend on it.
- Monitoring starts with the 3, 7, and 14-day checks from each row.
