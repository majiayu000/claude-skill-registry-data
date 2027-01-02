---
name: search-ads
description: Run paid search through Markifact. Use for keyword planning (search volume, CPC, bid and traffic estimates, keyword ideas), competitor paid keyword and ad research, building search campaigns, managing keywords, negatives, bids and budgets, and reports that compare Google Ads, Microsoft Ads, Apple Ads and Amazon Ads.
---

# Search Ads

Use the Markifact tools for every search ads task. Follow the find, inspect, run flow from the `getting-started` skill: find the operation with `find_operations`, read its inputs with `get_operation_inputs`, then run it. Never guess an operation ID, field name or metric name.

## Platforms

| Platform | Prefix | Accounts |
|---|---|---|
| Google Ads | `gads_` | `gads_select_accounts` |
| Microsoft Ads (Bing) | `microsoft_ads_` | `microsoft_ads_select_accounts` |
| Apple Ads | `apple_ads_` | `apple_ads_select_accounts` |
| Amazon Ads | `amazon_ads_` | `amazon_ads_select_accounts` |

Name the platform in every `find_operations` query, such as `Microsoft Ads add negative keywords`. If the user did not say which platforms they use, call `list_connections` and work with the ones they have connected. Match the user's account name by substring, pass the chosen account in every later call, and state amounts in the account's currency.

## Keyword planning

| Job | Operations |
|---|---|
| Google volumes, CPC, competition and ideas | `gads_keyword_planner` (location IDs from `gads_search_geo_targets`) |
| Bing ideas, volumes and CPC | `microsoft_ads_get_keyword_ideas` |
| Bing clicks, impressions and cost at a bid | `microsoft_ads_get_keyword_traffic_estimates`, `microsoft_ads_get_keyword_bid_estimates` |
| Amazon keywords, bids and budgets | `amazon_ads_get_keyword_recommendations`, `amazon_ads_get_bid_recommendations`, `amazon_ads_get_budget_recommendations` |
| Seasonality and rising queries | `google_trends_explore` |
| Questions and long-tail ideas | `semrush_find_keyword_questions`, `semrush_find_related_keywords`, `ahrefs_find_keyword_ideas`, `dataforseo_find_keyword_ideas` |

- Set the country and language first; volumes and CPCs change a lot by market.
- Every source estimates volume its own way. Never mix two sources in one comparison, and say which source each number comes from.
- `gads_keyword_planner` takes seed keywords or a website for ideas, or a fixed list for historical metrics. With a monthly breakdown it takes at most 10 keywords per request, so run longer lists in batches.
- Semrush, Ahrefs and DataForSEO need the user's own connection and bill the user's own plan; use whichever is connected.

A keyword plan is a table with the keyword, match type, volume, CPC range, competition and proposed ad group, followed by a suggested budget: expected clicks at the planned CPC, times the days in the period.

## Competitor research

| Job | Operations |
|---|---|
| Keywords a domain bids on | `semrush_get_domain_paid_keywords` |
| Advertisers on a keyword right now | `google_search_serp` (live results include the ads) |
| A competitor's live and past Google ads | `gads_ads_transparency` |
| Keywords a competitor ranks for that the user does not | `dataforseo_get_keyword_gap`, `semrush_get_domain_organic_keywords` |

Use competitor keywords as ideas. Check each one's volume and CPC with the planning operations before proposing it.

## Building campaigns

- Group keywords into tight ad groups by theme, one landing page each.
- Start with phrase and exact match. Add the obvious negatives from the start (jobs, free, competitors' brand names unless the user bids on them).
- Use the platform's own create operations, such as `gads_create_campaign`. To copy Google Ads campaigns into Microsoft Ads, use `microsoft_ads_create_import_job`; the user first allows imports once in the Microsoft Ads interface, then reads its inputs for the ID it asks for.
- New campaigns start paused unless the user asks otherwise. Say so when you create one.

## Reports and audits

- Each platform has a report operation and a field list: `gads_get_report` and `gads_list_report_fields`, `microsoft_ads_get_report` and `microsoft_ads_list_report_fields`, `apple_ads_get_report` and `apple_ads_list_report_fields`, `amazon_ads_get_report` and `amazon_ads_list_report_fields`. Check field names in the field list first; they differ between platforms.
- For a cross-engine view, run one report per platform over the same date range, then put the results in one table with a row per platform and a total. Each platform counts conversions with its own tracking; say so, and never add amounts in different currencies without telling the user.
- A search audit covers search terms with cost and no conversions (candidate negatives), keywords with high cost per conversion, campaigns limited by budget, and keywords that run on one engine but not the other.
- Recent changes come from `gads_get_account_history` and `microsoft_ads_get_account_history`.

## Changes

- Prefer the dedicated operation: `gads_add_negative_keywords_to_campaigns`, `gads_update_keyword_bid`, `gads_update_campaign_budget`, `microsoft_ads_add_negative_keywords_to_campaigns`, `microsoft_ads_update_keyword_bid`, `microsoft_ads_update_campaign_budget`, `amazon_ads_update_campaign_budget`.
- Shared negative lists keep engines in step: `gads_create_negative_keyword_list` with `gads_attach_negative_list_to_campaigns`, and `microsoft_ads_create_negative_keyword_list` with `microsoft_ads_apply_negative_keyword_list_to_campaigns`.
- Every change runs through `run_write_operation`. Before it, tell the user the platform, the account, the entity, the current value and the new value, and wait for their confirmation. When one request covers several platforms, list every change first, grouped by platform, and confirm them together.
- After a change, read the entity back to confirm the new state.
