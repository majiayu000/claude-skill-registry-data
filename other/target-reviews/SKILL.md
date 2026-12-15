---
name: target-reviews
description: "Scrape Target.com product reviews by product URL or TCIN: stars, title, text, author, verified purchase, helpful votes, photos, date, plus the product's average rating and star distribution. Filter by stars, verified only, sort by newest or most helpful. Runs the Apify Actor carabain-digital/target-reviews. Use for tasks like: Monitor the newest Target reviews of a product; Target 1 and 2 star reviews from verified buyers."
---

# Target Reviews Scraper

Scrape Target.com product reviews by product URL or TCIN: stars, title, text, author, verified purchase, helpful votes, photos, date, plus the product's average rating and star distribution. Filter by stars, verified only, sort by newest or most helpful.

Runs on Apify as the Actor [`carabain-digital/target-reviews`](https://apify.com/carabain-digital/target-reviews?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 10,000 reviews with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~target-reviews/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~target-reviews/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"start_urls": [{"url": "https://www.target.com/p/apple-airpods-pro-2nd-generation/-/A-85978612"}], "limit": 100, "sort": "most_recent"}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/target-reviews").call(run_input={'start_urls': [{'url': 'https://www.target.com/p/apple-airpods-pro-2nd-generation/-/A-85978612'}], 'limit': 100, 'sort': 'most_recent'})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/target-reviews`.

## Input

| Field | Type | Description |
|---|---|---|
| `start_urls` | array | Target product pages. The item number `A-85978612` in the URL is what counts. Example: `https://www.target.com/p/apple-airpods-pro-2nd-generation/-/A-85978612`. Format: `[{"url": "https://..."}]`. |
| `tcins` | array | Target item numbers (TCIN), one per line, instead of or next to URLs. Example: `85978612`. |
| `limit` | integer | Stop after this many reviews of each product (after the star and verified filters). Example: `500`. Default: `100`. |
| `stars` | array | Keep only reviews with these stars. Example: `1` and `2` for the complaints. Empty = all. Target has no star filter, so a rare rating makes the run read more pages. |
| `sort` | string | Order of the reviews. Example: `most_recent` for monitoring new reviews. Values: `most_recent`, `most_helpful`. Default: `"most_recent"`. |
| `verified_only` | boolean | Only reviews from people who bought the product at Target. Default: `false`. |

## Examples

**Monitor the newest Target reviews of a product**: The 100 newest reviews of a Target product (here Apple AirPods Pro 2) with stars, text, author, verified purchase and helpful votes, plus its average rating and star distribution. Schedule it daily to catch new reviews. Export to JSON, CSV or Excel.

```json
{
  "start_urls": [
    {
      "url": "https://www.target.com/p/apple-airpods-pro-2nd-generation/-/A-85978612"
    }
  ],
  "limit": 100,
  "sort": "most_recent"
}
```

**Target 1 and 2 star reviews from verified buyers**: The most helpful 1 and 2 star reviews from verified buyers of a Target product: what goes wrong and what other shoppers found useful. Swap the URL for any product to find its weak spots. Export to JSON, CSV or Excel.

```json
{
  "start_urls": [
    {
      "url": "https://www.target.com/p/apple-airpods-pro-2nd-generation/-/A-85978612"
    }
  ],
  "limit": 100,
  "stars": [
    "1",
    "2"
  ],
  "verified_only": true,
  "sort": "most_helpful"
}
```

## Output

One dataset item per result. Main fields: `rating`, `title`, `text`, `author`, `verified_purchase`, `helpful_count`, `date`, `tcin`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable review ID, `target:<review uuid>` |
| `source` | string | Always `target` |
| `url` | string | Product page URL |
| `tcin` | string | Target item number (TCIN) of the reviewed product |
| `rating` | integer | Star rating, 1 to 5 |
| `title` | string | Review headline |
| `text` | string | Review text |
| `author` | string | Reviewer's nickname |
| `author_id` | string | Reviewer's Target ID |
| `verified_purchase` | boolean | Reviewer bought the product at Target |
| `recommended` | boolean | Reviewer recommends the product |
| `incentivized` | boolean | Review was written in exchange for a free product or discount |
| `syndicated` | boolean | Review was collected on another retailer's site |
| `helpful_count` | integer | Votes: helpful |
| `unhelpful_count` | integer | Votes: not helpful |
| `photos` | array | Photo URLs the reviewer added |
| `videos` | array | Videos the reviewer added |
| `features` | array | Product aspects the review mentions (battery life, comfort, ...) |
| `seller_responses` | array | Replies from the brand: text, date, name |
| `secondary_ratings` | object | Ratings per aspect, when the product has them |
| `date` | string | When the review was submitted, ISO 8601 |
| `modified_at` | string | When the review was last changed, ISO 8601 |
| `product_statistics` | object | Product rating statistics: average_rating, rating_count, review_count, distribution (stars 1-5), recommended_percentage, recommended_count, not_recommended_count, question_count, reviews_with_images_count, secondary_averages |
| `scraped_at` | string | Scrape time, ISO 8601 UTC |

## Price

Pay per result: $0.50 per 1,000 reviews on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [Target Reviews Scraper](https://apify.com/carabain-digital/target-reviews?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Target Reviews Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/target-reviews/)
