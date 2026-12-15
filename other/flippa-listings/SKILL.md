---
name: flippa-listings
description: "Scrape Flippa (flippa.com) listings of online businesses, websites, SaaS, apps, domains and YouTube channels for sale: asking price, monthly revenue and profit, multiple, age, category, seller, auction bids. Filter by category, price, profit. Add-on: full details. Runs the Apify Actor carabain-digital/flippa-listings. Use for tasks like: SaaS businesses for sale on Flippa under $100K; Sold ecommerce stores on Flippa: price benchmarks."
---

# Flippa Scraper: Businesses & Websites for Sale

Scrape Flippa (flippa.com) listings of online businesses, websites, SaaS, apps, domains and YouTube channels for sale: asking price, monthly revenue and profit, multiple, age, category, seller, auction bids. Filter by category, price, profit. Add-on: full details.

Runs on Apify as the Actor [`carabain-digital/flippa-listings`](https://apify.com/carabain-digital/flippa-listings?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 10,000 flippa listings with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~flippa-listings/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~flippa-listings/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"category": ["saas"], "max_price": 100000, "min_monthly_profit": 1000, "sort": "newest", "limit": 100}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/flippa-listings").call(run_input={'category': ['saas'], 'max_price': 100000, 'min_monthly_profit': 1000, 'sort': 'newest', 'limit': 100})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/flippa-listings`.

## Input

| Field | Type | Description |
|---|---|---|
| `keyword` | string | Search words, like the site's search box. Example: `shopify`, `newsletter`, `fitness app`. |
| `category` | array | Only these business types (leave empty for all). Example: `saas`, `ecommerce`, `content`. |
| `industry` | array | Only these industries (leave empty for all). Example: `health-and-beauty`, `internet`. |
| `sale_method` | string | Auctions have bids and a deadline; classified listings have an asking price. Values: `any`, `auction`, `classified`. Default: `"any"`. |
| `managed_by` | string | Who runs the sale. Values: `any`, `flippa_broker`, `partner_broker`, `owner`. Default: `"any"`. |
| `status` | string | `open` = for sale now, `sold` = recently sold listings (a price benchmark). Values: `open`, `sold`. Default: `"open"`. |
| `min_price` | integer | Example: `5000`. |
| `max_price` | integer | Example: `100000`. |
| `min_monthly_revenue` | integer | Example: `2000`. |
| `max_monthly_revenue` | integer | Example: `50000`. |
| `min_monthly_profit` | integer | Example: `1000`. |
| `max_monthly_profit` | integer | Example: `20000`. |
| `sort` | string | Order of the results. Values: `relevance`, `newest`, `most_active`, `ending_soonest`, `highest_price`, `lowest_price`. Default: `"newest"`. |
| `start_urls` | array | Search pages copied from flippa.com/search; their filters replace the ones above. Example: `https://flippa.com/search?filter[listing_category][]=saas`. Format: `[{"url": "https://..."}]`. |
| `limit` | integer | Stop after this many listings. Example: `100`. The site has about 5,400 open listings. Default: `100`. |
| `includeDetails` | boolean | Also open each listing: exact price and monthly profit, profit margin, revenue multiple, page views, churn, watchers, the seller's description and connected integrations. Charged per listing enriched. Example: `true`. Default: `false`. |

## Examples

**SaaS businesses for sale on Flippa under $100K**: Scrape the newest SaaS businesses for sale on Flippa with an asking price up to $100,000 and at least $1,000 profit per month: price, revenue, profit, multiple, age and seller. Export to JSON, CSV or Excel.

```json
{
  "category": [
    "saas"
  ],
  "max_price": 100000,
  "min_monthly_profit": 1000,
  "sort": "newest",
  "limit": 100
}
```

**Sold ecommerce stores on Flippa: price benchmarks**: Scrape recently sold ecommerce businesses from Flippa: price, monthly revenue and profit, profit multiple, age. Use it to value your own store or see what buyers pay per dollar of profit.

```json
{
  "category": [
    "ecommerce"
  ],
  "status": "sold",
  "limit": 200
}
```

## Output

One dataset item per result. Main fields: `title`, `category`, `sale_method`, `price`, `monthly_revenue`, `monthly_profit`, `profit_multiple`, `age_months`, `location`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable listing ID, `flippa:<id>` |
| `source` | string | Short site name (flippa) |
| `listing_id` | integer | Flippa's numeric listing ID |
| `url` | string | Public listing page on flippa.com |
| `title` | string | Type and industry (for example `Ecommerce \| Health and Beauty`), or the site/domain name |
| `headline` | string | The seller's headline for the listing |
| `category` | string | Business type: Ecommerce, SaaS, Content, YouTube Channel, iOS App, Domain, Service, ... |
| `industry` | string | Industry, e.g. Health and Beauty, Internet, Education (null for domains) |
| `status` | string | `open` (for sale) or `sold` (status filter) |
| `sale_method` | string | `auction` or `classified` (fixed asking price) |
| `price` | number | Asking price (classified) or current bid / starting price (auction), USD. Null when the seller shows none |
| `price_currency` | string | USD |
| `original_price` | number | Price before the seller reduced it, USD (null if not reduced) |
| `price_reduced_pct` | integer | Percent the price was reduced |
| `bids` | integer | Auction bids so far (null for classified listings) |
| `time_left` | string | Auction time left, e.g. `16 days left` |
| `monthly_revenue` | number | Monthly revenue in USD (rounded to 3 digits on the search card; null if not reported) |
| `monthly_profit` | number | Monthly profit in USD (exact with the Full details add-on; null if not reported) |
| `profit_multiple` | number | Asking price divided by yearly profit, e.g. 2.8 |
| `age` | string | Business age as shown, e.g. `10 years` |
| `age_months` | integer | Business age in months |
| `location` | string | Seller's business location |
| `seller_type` | string | `flippa_broker`, `partner_broker` or `owner` |
| `badges` | array | Badges on the card, e.g. `Data Verified`, `100+ Buyers Reviewing` |
| `details_fetched` | boolean | True when the Full details add-on enriched this item |
| `scraped_at` | string | When this item was scraped, UTC ISO 8601 |
| `business_name` | string | Details add-on: the name the seller gave the business |
| `image_url` | string | Details add-on: listing image (blurred for logged-out visitors) |
| `available` | boolean | Details add-on: false when Flippa marks the listing out of stock (sold or closed) |
| `profit_margin_pct` | integer | Details add-on: profit margin in percent |
| `revenue_multiple` | number | Details add-on: asking price divided by yearly revenue |
| `page_views_per_month` | integer | Details add-on: monthly page views (websites) |
| `churn_pct` | number | Details add-on: overall churn in percent (SaaS) |
| `business_location` | string | Details add-on: business location |
| `site_age` | string | Details add-on: site age as shown |
| `confidential` | boolean | Details add-on: true when the seller requires an NDA for details |
| `editors_choice` | boolean | Details add-on: marked Editor's Choice by Flippa |
| `verified_data` | boolean | Details add-on: the seller connected data integrations (Google Analytics, Stripe, ...) |
| `comments` | integer | Details add-on: number of public comments |
| `page_hits` | integer | Details add-on: views of the listing page |
| `watchers` | integer | Details add-on: number of buyers watching the listing |
| `description` | string | Details add-on: the seller's 'About the Business' text |
| `integrations` | array | Details add-on: connected data integrations, e.g. `Google Analytics`, `Stripe` |

## Price

Pay per result: $0.50 per 1,000 flippa listings on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.
- Full details: $1.00 per 1,000. One listing enriched with its Flippa page: exact price and monthly profit, profit margin, revenue multiple, page views, churn, watchers, the seller's full description and connected data integrations.

Store page, reviews and full documentation: [Flippa Scraper: Businesses & Websites for Sale](https://apify.com/carabain-digital/flippa-listings?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Flippa Scraper: Businesses & Websites for Sale on data.carabaindigital.com](https://data.carabaindigital.com/actors/flippa-listings/)
