---
name: amazon-products
description: "Scrape Amazon search results on 21 marketplaces (.com, .co.uk, .de, .fr, .nl, .co.jp, ...): ASIN, title, price, list price, rating, reviews, badges, Prime and sales hints. Search terms, search/category URLs or product URLs; optional full product details. Runs the Apify Actor carabain-digital/amazon-products. Use for tasks like: Amazon US search: wireless earbuds with prices and ratings; Amazon.de search: kettles, cheapest first, with product details; Amazon product details from product URLs."
---

# Amazon Product Search Scraper

Scrape Amazon search results on 21 marketplaces (.com, .co.uk, .de, .fr, .nl, .co.jp, ...): ASIN, title, price, list price, rating, reviews, badges, Prime and sales hints. Search terms, search/category URLs or product URLs; optional full product details.

Runs on Apify as the Actor [`carabain-digital/amazon-products`](https://apify.com/carabain-digital/amazon-products?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 20,000 search results with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~amazon-products/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~amazon-products/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"searchTerms": ["wireless earbuds", "noise cancelling headphones"], "marketplace": "amazon.com", "maxItems": 100}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/amazon-products").call(run_input={'searchTerms': ['wireless earbuds', 'noise cancelling headphones'], 'marketplace': 'amazon.com', 'maxItems': 100})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/amazon-products`.

## Input

| Field | Type | Description |
|---|---|---|
| `searchTerms` | array | Keywords to search on the marketplace, one per line. Each term is its own search. Example: `wireless earbuds`, `stainless steel kettle`. Leave empty when you only give URLs. |
| `urls` | array | Search or category result pages and product pages, one per line. Search: `https://www.amazon.com/s?k=kettle&rh=p_36%3A2000-5000` (your filters are kept), category: `https://www.amazon.com/b?node=12097479011`, product: `https://www.amazon.com/dp/B0CRTR3PMF` (one row with full details). A URL carries its own marketplace. |
| `marketplace` | string | Amazon site for the search terms. The Actor looks like a local visitor, so prices come in that marketplace's currency. Example: `amazon.de`. Values: `amazon.com`, `amazon.ca`, `amazon.com.mx`, `amazon.com.br`, `amazon.co.uk`, `amazon.de`, `amazon.fr`, `amazon.it`, `amazon.es`, `amazon.nl`, `amazon.pl`, `amazon.se`, `amazon.com.be`, `amazon.com.tr`, `amazon.ae`, `amazon.sa`, `amazon.eg`, `amazon.co.jp`, `amazon.in`, `amazon.com.au`, `amazon.sg`. Default: `"amazon.com"`. |
| `maxItems` | integer | Stop each search term and each search URL after this many products. Amazon ends a search after about 20 pages (300 to 1,000 products, depending on the page layout). Example: `100`. Default: `30`. |
| `sort` | string | Order of the search results for search terms and for URLs that do not set their own `s=` sort. Values: `relevance`, `price-asc`, `price-desc`, `reviews`, `newest`. Default: `"relevance"`. |
| `includeDetails` | boolean | Opens every product's page and adds brand, availability, all images, bullet points, category path and seller to the search rows. Charged per product on top of the row price. Product URLs always get these fields (and the same charge). Default: `false`. |

## Examples

**Amazon US search: wireless earbuds with prices and ratings**: The first 100 results for "wireless earbuds" and "noise cancelling headphones" on amazon.com with price, list price, rating, review count, badges and Prime. Change the keywords or the marketplace. Export to JSON, CSV or Excel.

```json
{
  "searchTerms": [
    "wireless earbuds",
    "noise cancelling headphones"
  ],
  "marketplace": "amazon.com",
  "maxItems": 100
}
```

**Amazon.de search: kettles, cheapest first, with product details**: Wasserkocher on amazon.de sorted by price (low to high) with brand, availability, images, bullet points and seller from each product page, in euros. Switch the marketplace to compare countries. Export to JSON, CSV or Excel.

```json
{
  "searchTerms": [
    "wasserkocher"
  ],
  "marketplace": "amazon.de",
  "maxItems": 50,
  "sort": "price-asc",
  "includeDetails": true
}
```

**Amazon product details from product URLs**: Full details of single Amazon products from their /dp/ URLs (any marketplace): title, brand, price, list price, rating, reviews, availability, images, bullet points, category path and seller. Export to JSON, CSV or Excel.

```json
{
  "urls": [
    "https://www.amazon.com/dp/B0CRTR3PMF",
    "https://www.amazon.de/dp/B0C3HCD34R"
  ]
}
```

## Output

One dataset item per result. Main fields: `position`, `title`, `price`, `currency`, `rating`, `reviews_count`, `badges`, `asin`, `search_term`, `marketplace`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `amazon:<marketplace>:<ASIN>` for product URLs, `amazon:<marketplace>:<search term>:<ASIN>` for search rows (search URLs have no term: the ASIN only) |
| `source` | string | Always `amazon` |
| `type` | string | `search` (a search result) or `product` (a product URL you gave) |
| `marketplace` | string | Amazon marketplace the row comes from |
| `asin` | string | Amazon Standard Identification Number |
| `url` | string | Product page on that marketplace |
| `title` | string | Product title in the marketplace's language |
| `brand` | string | Brand; only with the Full details add-on and on product rows |
| `price` | number | Current price in the marketplace's currency; null when Amazon shows none (unavailable, or only offers from other sellers) |
| `list_price` | number | Crossed-out list price when Amazon shows one |
| `currency` | string | ISO currency of `price` (the marketplace's; the code Amazon prints when it shows another one) |
| `price_text` | string | Price as Amazon shows it |
| `rating` | number | Average star rating, 1-5; null without reviews |
| `reviews_count` | integer | Number of ratings (exact in search rows and product pages) |
| `availability` | string | Availability text of the product page; add-on / product rows only |
| `image_url` | string | Main product image |
| `images` | array | All full-size images of the product page; add-on / product rows only |
| `features` | array | Bullet points ("About this item"); add-on / product rows only |
| `categories` | array | Breadcrumb path of the product page; add-on / product rows only |
| `seller` | string | Seller of the buy box; add-on / product rows only |
| `sponsored` | boolean | Search rows: the result is a sponsored placement (Amazon serves ads on some sessions only, so false can mean a page without ads); null on product rows |
| `badges` | array | Badges on the result, in the marketplace's language: `Best Seller`, `Amazon's Choice`, ... |
| `prime` | boolean | Search rows: true when the card shows a Prime marker; false means none shown (logged-out pages mark only some Prime items), not "no Prime"; null on product rows |
| `bought_past_month` | string | Amazon's "bought in past month" text when shown |
| `search_term` | string | The search term that found the row; null for URLs |
| `search_url` | string | Page 1 of the search on Amazon |
| `page` | integer | Result page the product was on |
| `position` | integer | Position in this search, 1 = first result, counted over the pages |
| `scraped_at` | string | When the run collected the row, UTC ISO 8601 |

## Price

Pay per result: $0.25 per 1,000 search results on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.
- Full details: $0.65 per 1,000. One product enriched from its product page: brand, availability, all images, bullet points, category path and seller. Product URLs always get it. A row with details costs $0.90 per 1,000 in total.

Store page, reviews and full documentation: [Amazon Product Search Scraper](https://apify.com/carabain-digital/amazon-products?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Amazon Product Search Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/amazon-products/)
