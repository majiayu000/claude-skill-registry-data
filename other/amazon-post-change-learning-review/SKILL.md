---
name: amazon-post-change-learning-review
description: "Review Amazon Ads changes after they were made and classify each one as worked, failed, inconclusive, or needs more data, with readback, the 3, 7, and 14-day checks, and follow-up keep, revert, extend, wait, or investigate rows. Use when an operator asks whether last week's bid, budget, placement, negative, or harvest changes worked, wants the 3, 7, and 14-day monitoring that other skills promise actually scored, or wants lessons for the next review. Works from a change log (entity, change type, before and approved values, date), a current-value export for readback, and daily performance for each changed entity plus account totals; flags overlapping changes, settles orders at T-3, applies sample and noise thresholds, and lowers confidence or returns NEEDS_DATA when readback, windows, or samples are short."
---

# Amazon Post-Change Learning Review

Shared defaults for sample thresholds, data windows, step caps, and gates: [Evidence thresholds](references/evidence-thresholds.md). User-provided thresholds override them. Where this file and the shared defaults differ, the shared defaults win.

## Purpose

Every skill in this repository ends with "check after 3, 7, and 14 days". This skill does the check. For each change it answers three questions:

1. Did the change actually land? (readback)
2. Did it do what it was meant to do, beyond noise, on settled data, with nothing else changing at the same time? (verdict)
3. What now? (keep, revert, extend, wait, or investigate, and what the next review should learn)

This skill never changes an account. Reverts and next steps are proposals that need explicit human approval, live preflight, readback, and monitoring before any tool executes them.

## Required Inputs

Gather, derive, or mark unavailable:

- **Change log.** Per change: change ID, applied date, account, marketplace, ad type, campaign ID, ad group ID, entity type and ID, entity text, change type, before value, approved value. Helpful: source row ID, uncapped value, `expected_cpc_after`, and the rollback rule from the row that proposed it. Exported, written by hand, or from an execution layer's log.
- **Current values** for every changed entity, from a fresh export or live read, for readback.
- **Daily performance** for each changed entity (date, impressions, clicks, spend, orders, sales), from at least 14 days before the earliest change to today. For negatives, the blocked search term and its ad group. For placement changes, the placement rows.
- **Account daily totals** for the same ad type, to build a control.
- Target ACoS, and margin or break-even ACoS per ASIN.
- Change history for the window: every other bid, budget, placement, negative, strategy, price, coupon, deal, or listing change. If the change log is complete, say so.
- Optional: events (peak days, stock-outs), campaign negatives, bidding strategy, roles.

The skill still works with partial data. It lowers confidence and says what it cannot conclude.

## Core Rules

Full windows, formulas, criteria, and edge cases: [Review rules](references/review-rules.md).

- **Readback before results.** If the live value is still the before value, the change was not applied; if it is neither value, it drifted. Both are `needs more data` with an `investigate` row. Unchanged performance is supporting evidence, never a substitute for readback.
- **Equal windows around the change day.** Pre window = the N days before the change day, post window = the N days after. The change day is in neither.
- **What each checkpoint may decide.** 3 days: readback and delivery only. 7 days: did CPC and spend move as expected; allows the next step on a step-capped row. 14 days: the outcome verdict. Orders and sales must be settled (window ends at T-3); a 14-day read that is not settled yet is `needs more data` with the date it becomes possible.
- **Sample and noise.** No `worked` or `failed` on outcome with fewer than 30 clicks or 3 orders in either window. An increase needs 10 post-window orders to be called `worked`. A change in orders, sales, CVR, or ACoS counts only above `1 / sqrt(min orders)`; a change in clicks, spend, or CPC only above `1 / sqrt(min clicks)`. Inside that band, say "no detectable change".
- **Never call a change a success on one order or a tiny sample.** Low sample is `needs more data`, not "promising".
- **Overlap makes attribution unclear.** Changes in the same entity tree (same entity, campaign and its contents, ad group and its contents) applied within each other's windows are each `inconclusive`. Read the bundle at the parent level; if the bundle failed, propose reverting the later change only.
- **Market moves.** Use account totals minus the reviewed entities as a control. If control orders or sales per day moved more than 15%, the outcome is `inconclusive` unless the entity moved the other way beyond noise. Peak events, price, coupon, deal, or stock changes in either window also make it `inconclusive`.
- **Zero delivery fails fast.** A new keyword or harvest destination with zero impressions for 3 or more days while enabled is `failed` at the 3-day check regardless of sample. The follow-up is `investigate` the blocker (state, negatives, budget, bid), not a revert.
- **Judge each change against its own promise.** Use the rollback rule from the row that proposed the change. Without one, use the defaults per change type in the rules file, which match the other skills' monitoring tables.
- **Revert to the before value; extend from post-change data.** A revert restores the before value after preflight confirms the live value is still the approved one. An extend re-sizes from the post window with the shared step caps, not from the original row's uncapped value.
- **Lessons need evidence.** Process lessons (a skipped readback, stacked changes, a missed negative) need one clear case. Performance lessons need two or more changes of the same type with the same verdict; one is a `single observation`. No lessons from `inconclusive` or `needs more data` changes.

## Verdicts

Every change gets exactly one:

- `worked`: met its success criteria on a settled 14-day window, beyond noise, with readback confirmed and no overlap.
- `failed`: met its rollback rule beyond noise on a settled window, or failed delivery at the 3-day check.
- `inconclusive`: enough data, but the result is inside the noise band, overlaps another change, or an event or market move could explain it.
- `needs more data`: readback not confirmed, window not settled, or sample below threshold.

## Write-Readiness Statuses

Every follow-up row uses exactly one status:

- `PLANNING_ONLY`: keep, wait, or investigate row with no live write.
- `NEEDS_DATA`: missing readback, current value, or change history that could change the decision.
- `BLOCKED`: the follow-up is unsafe: an extend on an inconclusive or low-sample change, a revert whose live value moved, or a write on a protected entity without a reason.
- `APPROVAL_REQUIRED`: revert or extend specific enough to review; still needs explicit human approval and live preflight.
- `APPROVAL_READY`: every field below is present and live preflight matched. Still not "execute now".

No row is `APPROVAL_READY` without account, marketplace, entity IDs, before, approved, live, and proposed values, readback status, verdict, windows and metrics, approval text, preflight, readback, and 3, 7, and 14-day monitoring with a rollback rule.

## Follow-Up Row Schema

```text
row_id | change_id | action_type | write_readiness | verdict | checkpoint | reason
account | marketplace | ad_type | campaign_id | ad_group_id | entity_type | entity_id | entity_text | change_type
before_value | approved_value | live_value | readback_status | proposed_value | uncapped_value | step_capped
pre_window | post_window | pre_clicks | post_clicks | pre_spend | post_spend | pre_orders | post_orders | pre_sales | post_sales
pre_cpc | post_cpc | pre_acos | post_acos | spend_change_pct | orders_change_pct | order_noise | click_noise | incremental_acos
control_change | overlap_with | events_in_window | confidence
approval_text | preflight_checks | readback_checks | monitoring_3d | monitoring_7d | monitoring_14d | rollback
```

Action types: `keep`, `revert`, `extend`, `wait`, `investigate`. Use `missing` for unavailable values and `n/a` where a field does not apply.

## Workflow

1. Establish coverage: today, T-3 and T-1 dates, change log completeness, current-value export date, events, target ACoS, margins.
2. Readback every change.
3. For each confirmed change, find the furthest checkpoint reached (3, 7, or 14 days) and build equal pre and post windows around the change day.
4. Find overlaps across the whole change log and build bundle reads.
5. Compute per-day metrics, change percentages, noise bands, incremental ACoS, and the control.
6. Apply the gates in order and set one verdict per change.
7. Build follow-up rows, then lessons.

## Output Format

1. **Data Coverage And Thresholds**: dates, settled and provisional days, sources, missing data, thresholds, noise rule, control, confidence.
2. **Readback**: per change: approved, live, status.
3. **Verdict Table**: Change | Entity | Type | Before > Approved | Checkpoint | Pre vs post (spend, orders, ACoS, CPC) | Noise | Overlap or event | Verdict | Confidence.
4. **Overlaps And Bundle Reads**.
5. **Follow-Up Rows**: full rows for revert and extend; short rows for keep, wait, and investigate.
6. **Lessons For The Next Review**: process lessons, then single observations, each with evidence and the skill or step it changes.
7. **Next Check Dates And Missing Data**.

## Missing Data Handling

- No current-value export: readback `missing`; read outcomes at `low` confidence; every revert and extend is `NEEDS_DATA`.
- No before value: no revert row; `NEEDS_DATA`.
- No daily data, only window totals: use them if the windows are equal, exclude the change day, and end at T-3; otherwise `needs more data`.
- No account totals: no control; lower confidence by one level and say the market could explain the result.
- Change log not known to be complete: say that unlisted changes could overlap; cap confidence at `medium`.
- No margin: break-even is `missing`. An increase can still be `worked` against target ACoS x 1.2, but not `failed` on incremental ACoS; report the figure, mark the change `inconclusive`, and make any revert row `NEEDS_DATA`.
- No target ACoS: ask. Do not assume one.

## Live Execution

This skill proposes reverts and next steps only. If it runs next to an Amazon Ads API, Live Ads MCP, or bulk-upload tool with write access, connection is not permission. Before any write:

- The user approves exact row IDs in a separate message. "Revert everything that failed" is not approval.
- Live preflight confirms the live value still equals the approved value. A mismatch blocks the row.
- If readback cannot confirm the revert or extend, report `readback_pending` or `readback_failed`, not success.
- Every revert and extend starts its own 3, 7, and 14-day monitoring, and the next review reads it as a new change.
