---
name: conversion-tracking
description: Audit and set up conversion tracking through Markifact. Use for checking pixels, tags, conversion actions and key events across Google Ads, GA4, Google Tag Manager, Meta, TikTok, LinkedIn, Microsoft Ads, Snapchat, Pinterest, Reddit and X, for Conversions API health, for creating conversion actions, tags and triggers, and for uploading offline conversions.
---

# Conversion Tracking

Use the Markifact tools for every conversion tracking task. Follow the find, inspect, run flow from the `getting-started` skill: find the operation with `find_operations`, read its inputs with `get_operation_inputs`, then run it. Never guess an operation ID, field name or event name.

If the user did not say which platforms they use, call `list_connections` and audit the ones they have connected.

## Where tracking lives

| Platform | Read | Set up |
|---|---|---|
| Google Ads | `gads_run_gaql_query` (`FROM conversion_action`: name, status, category, primary_for_goal, counting type) | `gads_create_conversion_action`, `gads_update_conversion_action`, `gads_update_conversion_goals` |
| GA4 | `ga4_get_property_settings` (key events, data streams) | `ga4_manage_key_events`, `ga4_manage_event_rules` |
| Google Tag Manager | `gtm_list_tags`, `gtm_list_triggers`, `gtm_list_variables`, `gtm_get_live_version` | `gtm_create_tag`, `gtm_create_trigger`, `gtm_create_variable`, `gtm_quick_preview_workspace`, `gtm_publish_version` |
| Meta | `meta_list_account_pixels`, `meta_get_pixel_details`, `meta_get_pixel_stats`, `meta_list_custom_conversions`, `meta_check_capi_health` | `meta_create_custom_conversion` |
| TikTok | `tiktok_ads_list_pixels`, `tiktok_ads_get_pixel_stats` | |
| LinkedIn | `linkedin_ads_get_insight_tag`, `linkedin_ads_list_conversions` | `linkedin_ads_create_conversion`, `linkedin_ads_update_conversion`, `linkedin_ads_assign_conversions_to_adset` |
| Microsoft Ads | `microsoft_ads_list_uet_tags`, `microsoft_ads_list_conversion_goals` | `microsoft_ads_create_conversion_goal`, `microsoft_ads_update_conversion_goal`, `microsoft_ads_manage_campaign_conversion_goals` |
| Snapchat | `snapchat_ads_list_pixels`, `snapchat_ads_get_pixel_stats` | |
| Pinterest | `pinterest_ads_list_conversion_tags`, `pinterest_ads_list_conversion_events` | `pinterest_ads_manage_conversion_events` |
| Reddit | `reddit_ads_list_pixels`, `reddit_ads_get_pixel_last_fired_at` | |
| X | `x_ads_list_tracking_tags` | `x_ads_create_tracking_tag`, `x_ads_update_tracking_tag` |

## Tracking audit

Check each connected platform for:

- **Firing:** each pixel or tag received events recently. A pixel with no events in the last days is broken or removed from the site.
- **The events that matter:** purchase or lead is tracked, not only page views, and the same business event has the same meaning on every platform.
- **What bidding optimises for:** in Google Ads, which conversion actions are primary and which goals the campaigns bid on; in GA4, which events are key events; on Meta, which events the ad sets optimise for.
- **Double counting:** the same conversion counted twice, such as a Google Ads tag and a GA4 import both primary, or a Meta browser and server event without deduplication.
- **Server-side coverage:** Meta Conversions API health (event match quality, deduplication, coverage) with `meta_check_capi_health`.
- **Values:** purchases carry a value and currency.
- **Tag manager:** GTM tags with no trigger, paused tags, and changes in the workspace that were never published.

Present findings as a table with the platform, the event, its status and the evidence (the numbers or dates), ranked by impact on bidding, then propose fixes. Do not make changes during an audit unless the user asks.

## Setting up

- Agree the event list first: name, which platforms, value and currency, and whether it counts once or every time.
- In GTM, build in a workspace, check it with `gtm_quick_preview_workspace`, then publish only after the user confirms. Publishing makes the container live on the site.
- Google Ads conversion actions bid only when they are primary or in the goals the campaigns use; set that with `gads_update_conversion_goals`, not on the action alone.
- Some platforms cannot delete what is created (Microsoft UET tags and conversion goals, LinkedIn Insight Tags and conversion rules). Say so before creating one.

## Offline and server events

| Job | Operations |
|---|---|
| Google Ads offline conversions (click ID or hashed email and phone) | `data_manager_upload_offline_conversions` |
| GA4 server events (Measurement Protocol) | `ga4_send_events` |
| Microsoft Ads offline conversions | `microsoft_ads_upload_offline_conversions`, `microsoft_ads_get_offline_conversion_diagnostics` |
| Reddit conversion events | `reddit_ads_post_conversion_events` |

Rows can come from a Google Sheet or another connected source. Each upload needs the matching conversion action or event on the platform first.

## Changes

- Every change runs through `run_write_operation`. Before it, tell the user the platform, the account, what will be created or changed and the new value, and wait for their confirmation.
- After a change, read it back to confirm the new state.
