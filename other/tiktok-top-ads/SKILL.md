---
name: tiktok-top-ads
description: "Scrape TikTok's top-performing ads from the Creative Center by country, industry, objective, period and keyword: CTR, likes, budget level, video and cover URLs. Add-on: comments, shares, landing page, countries, creative tool. Runs the Apify Actor carabain-digital/tiktok-top-ads. Use for tasks like: Top 100 US TikTok ads of the last 30 days; Most liked beauty and app ads in the UK, 180 days."
---

# TikTok Top Ads Scraper

Scrape TikTok's top-performing ads from the Creative Center by country, industry, objective, period and keyword: CTR, likes, budget level, video and cover URLs. Add-on: comments, shares, landing page, countries, creative tool.

Runs on Apify as the Actor [`carabain-digital/tiktok-top-ads`](https://apify.com/carabain-digital/tiktok-top-ads?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 5,555 top ads with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~tiktok-top-ads/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~tiktok-top-ads/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"country": "US", "period": "30", "order_by": "for_you", "limit": 100}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/tiktok-top-ads").call(run_input={'country': 'US', 'period': '30', 'order_by': 'for_you', 'limit': 100})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/tiktok-top-ads`.

## Input

| Field | Type | Description |
|---|---|---|
| `country` | string | Region whose top ads you want. Example: `US`. Values: `AR`, `AU`, `BR`, `CA`, `CO`, `FR`, `DE`, `ID`, `IT`, `JP`, `MY`, `MX`, `NL`, `PK`, `PH`, `RO`, `SA`, `SG`, `ZA`, `KR`, `ES`, `SE`, `TH`, `TR`, `AE`, `GB`, `US`, `VN`. Default: `"US"`. |
| `period` | string | Look-back window of TikTok's ranking. Example: `30`. Values: `7`, `30`, `180`. Default: `"30"`. |
| `order_by` | string | How the ads are ranked. Example: `like` for the most liked ads. Values: `for_you`, `impression`, `like`, `ctr`. Default: `"for_you"`. |
| `keyword` | string | Only ads whose title or hashtags match. Comma-separated keywords are searched one by one and merged. Example: `shoes, skincare`. Empty = all ads. |
| `industries` | array | Industry names as on the Creative Center, main or sub industry. Each one is its own search and they share the limit. Example: `Apps`, `Beauty & Personal Care`, `Wig & Hair Styling`. Main industries: Apps, Games, Education, Financial Services, E-Commerce (Non-app), Business Services, Life Services, News & Entertainment, Tech & Electronics, Food & Beverage, Household Products, Beauty & Personal Care, Vehicle & Transportation, Appliances, Health, Sports & Outdoor, Home Improvement, Pets, Travel, Apparel & Accessories, Baby, Kids & Maternity. Empty = all industries. |
| `objectives` | array | Only ads that ran with one of these objectives. Empty = all objectives. |
| `ad_language` | string | Language of the ad. Example: `en`. Empty = any language. Values: ``, `en`, `es`, `ar`, `vi`, `th`, `de`, `id`, `pt`, `fr`, `ms`, `nl`, `ja`, `it`, `ro`, `zh-Hant`, `ko`. Default: `""`. |
| `like_tier` | integer | 1 to 5: how liked the ad is among the top ads, 1 = the most liked fifth, 5 = the least liked fifth. Example: `2`. Empty = all. |
| `limit` | integer | Stop after this many ads. Example: `100`. TikTok serves at most about 480 ads per country, period, industry, objective and keyword combination: add industries or keywords for more. Default: `100`. |
| `includeDetails` | boolean | Also fetch each ad's detail: comments, shares, countries it ran in, landing page, creative tool, voice-over, keywords and pattern labels. Adds $1.00 per 1,000 ads on top of the base price. One extra request per ad (about 1 s each). Default: `false`. |

## Examples

**Top 100 US TikTok ads of the last 30 days**: The 100 best-ranked TikTok ads in the United States over the last 30 days with CTR, likes, budget level, industry, objective, video and cover URLs. Export to JSON, CSV or Excel.

```json
{
  "country": "US",
  "period": "30",
  "order_by": "for_you",
  "limit": 100
}
```

**Most liked beauty and app ads in the UK, 180 days**: The most liked TikTok ads of the last 180 days in the United Kingdom for Beauty & Personal Care and Apps, 200 ads, with landing pages, shares, comments and the countries each ad ran in.

```json
{
  "country": "GB",
  "period": "180",
  "order_by": "like",
  "industries": [
    "Beauty & Personal Care",
    "Apps"
  ],
  "limit": 200,
  "includeDetails": true
}
```

## Output

One dataset item per result. Main fields: `title`, `industry`, `objective`, `ctr`, `likes`, `budget_level`, `duration_s`, `cover_url`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ad ID, `tiktok:<Creative Center ad id>` |
| `source` | string | Always tiktok |
| `ad_id` | string | TikTok Creative Center ad (material) id |
| `url` | string | Ad page on the Creative Center |
| `title` | string | Ad caption, with its hashtags |
| `brand_name` | string | Advertiser or brand name when TikTok shows one (empty for most ads) |
| `industry` | string | Industry, e.g. Wig & Hair Styling |
| `industry_group` | string | Main industry, e.g. Beauty & Personal Care |
| `industry_id` | integer | Creative Center industry id |
| `objective` | string | Campaign objective: traffic, app_install, conversion, video_view, reach, lead_generation, product_sales, app_promotion |
| `ctr` | number | Click-through rate in percent, as TikTok shows it |
| `likes` | integer | Likes on the ad |
| `budget_level` | integer | Budget level 0-5 (the dollar signs on the Creative Center) |
| `duration_s` | number | Video length in seconds |
| `width` | integer | Video width in pixels |
| `height` | integer | Video height in pixels |
| `video_url` | string | Video file in the best quality (expires after a few hours) |
| `video_urls` | object | Video files by quality, e.g. 720p (expire after a few hours) |
| `cover_url` | string | Cover image (expires after a few hours) |
| `video_id` | string | TikTok video id |
| `country` | string | Country the ranking is for |
| `period_days` | integer | Ranking period in days: 7, 30 or 180 |
| `scraped_at` | string | When this item was scraped, UTC ISO 8601 |
| `comments` | integer | Details add-on: comments |
| `shares` | integer | Details add-on: shares |
| `countries` | array | Details add-on: countries the ad ran in |
| `landing_page` | string | Details add-on: landing page URL |
| `creative_source` | string | Details add-on: tool the video was made with, e.g. TikTok Video Editor |
| `voice_over` | boolean | Details add-on: the ad has a voice-over |
| `keywords` | array | Details add-on: keywords TikTok found in the ad |
| `highlight_text` | string | Details add-on: highlighted text of the ad |
| `pattern_labels` | array | Details add-on: creative pattern labels |
| `details_fetched` | boolean | True when the Full details add-on enriched this item |

## Price

Pay per result: $0.90 per 1,000 top ads on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.
- Full details: $1.00 per 1,000. One ad enriched with its detail: comments, shares, countries it ran in, landing page, creative tool, voice-over flag, keywords, pattern labels and highlight text.

Store page, reviews and full documentation: [TikTok Top Ads Scraper](https://apify.com/carabain-digital/tiktok-top-ads?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [TikTok Top Ads Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/tiktok-top-ads/)
