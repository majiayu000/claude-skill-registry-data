---
name: social-ads
description: Run paid social ads through Markifact. Use for launching one creative on several social networks, competitor research in the Meta, TikTok and LinkedIn ad libraries, budget shifts between networks, audiences, and reports that compare Meta Ads, TikTok Ads, LinkedIn Ads, Snapchat Ads, Pinterest Ads, Reddit Ads and X Ads.
---

# Social Ads

Use the Markifact tools for every paid social task. Follow the find, inspect, run flow from the `getting-started` skill: find the operation with `find_operations`, read its inputs with `get_operation_inputs`, then run it. Never guess an operation ID, field name or metric name.

## Platforms

| Platform | Prefix | Middle level |
|---|---|---|
| Meta Ads (Facebook and Instagram) | `meta_ads_` | ad set |
| TikTok Ads | `tiktok_ads_` | ad group |
| LinkedIn Ads | `linkedin_ads_` | campaign (`adset` in operation names; their `campaign` is LinkedIn's campaign group) |
| Snapchat Ads | `snapchat_ads_` | ad squad |
| Pinterest Ads | `pinterest_ads_` | ad group |
| Reddit Ads | `reddit_ads_` | ad group |
| X Ads | `x_ads_` | ad group |

Name the platform in every `find_operations` query, such as `TikTok Ads create video ad`. If the user did not say which networks they use, call `list_connections` and work with the ones they have connected. Pick accounts with the platform's `_select_accounts` operation, such as `meta_ads_select_accounts`, match the user's account name by substring, and state amounts in the account's currency. Use each network's own word for its levels with the user.

## Competitor research

- Ad libraries: `meta_ads_library` (Facebook and Instagram), `tiktok_ads_library`, `linkedin_ads_library`. Search by advertiser or keyword, then summarise formats, hooks, offers and how long ads have run (long-running ads usually work).
- Audience size before launch: `meta_ads_get_audience_estimate`, `linkedin_ads_get_audience_count`, `reddit_ads_forecast_audience`.

## Launching on several networks

1. Upload images and videos once with `upload_media` and reuse the returned media URL on every network.
2. Read the ad operation's inputs on each network before reusing copy: formats, aspect ratios and text limits differ. Ad operations: `meta_ads_create_single_image_ad`, `meta_ads_create_single_video_ad`, `meta_ads_create_carousel_ad`, `tiktok_ads_create_video_ad`, `tiktok_ads_create_image_ad`, `linkedin_ads_create_image_ad`, `linkedin_ads_create_video_ad`, `snapchat_ads_create_video_ad`, `pinterest_ads_create_ad`, `reddit_ads_create_ad`, `x_ads_create_image_ad`, `x_ads_create_video_ad`.
3. Show the user one table of what will be created on each network (account, campaign, ad set or ad group, budget, creative, copy) and confirm it together before running any.
4. New campaigns start paused unless the user asks otherwise. Say so when you create them.

## Reports

- Each network has a report operation and a field list, such as `meta_ads_get_report` with `meta_ads_list_report_fields` or `tiktok_ads_get_report` with `tiktok_ads_list_report_fields`. Check field names in the field list first; they differ between networks.
- For a cross-network view, run one report per network over the same date range, then put the results in one table with a row per network and a total: spend, impressions, clicks, CTR, CPM, conversions and cost per conversion.
- Each network counts conversions with its own pixel and attribution window. Say so, and never add amounts in different currencies without telling the user.
- Creative view: rank ads by cost per result on each network, and flag ads whose frequency rises while CTR falls.

## Moving budget

- Base a budget shift on cost per result over at least 7 days, and on the same conversion event on each network.
- Budget operations: `meta_ads_update_campaign_budget`, `meta_ads_update_adset_budget`, `tiktok_ads_update_campaign_budget`, `tiktok_ads_update_ad_group_budget`, `linkedin_ads_update_campaign_budget`, `linkedin_ads_update_adset_budget`, `snapchat_ads_update_campaign_budget`, `snapchat_ads_update_ad_squad_budget`, `pinterest_ads_update_campaign_budget`, `pinterest_ads_update_ad_group_budget`, `reddit_ads_update_ad_group_budget`, `x_ads_update_campaign_budget`, `x_ads_update_ad_group_budget`. Check whether the budget sits on the campaign or the level below before changing it.
- Pausing and resuming use the network's `update_..._status` operations, such as `meta_ads_update_ad_status`.

## Changes

- Every change runs through `run_write_operation`. Before it, tell the user the network, the account, the entity, the current value and the new value, and wait for their confirmation. When one request covers several networks, list every change first, grouped by network, and confirm them together.
- After a change, read the entity back to confirm the new state.
